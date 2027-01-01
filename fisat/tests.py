from io import BytesIO

from django.test import RequestFactory, TestCase
import openpyxl

from fisat.models import Semester, Staff, SubjectEntry, TimetableEntry
from fisat.views import export_final_workload


class WorkloadExportTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        Semester.objects.create(name="2026-DEC", is_active=True)
        self.varun = Staff.objects.create(name="VARUN P NAIR")
        self.other = Staff.objects.create(name="OTHER STAFF")

        # 2-slot session on Thursday S2 CSA with split allotment enabled
        self.split_slot = SubjectEntry.objects.create(
            subject_name="C",
            class_name="S2 CSA",
            day="Th",
            LAB="L1",
            allotted_hours="3,4",
            period="2026-DEC",
            allow_split_allotment=True,
        )
        # Varun attends only 4th hour (1 hr)
        TimetableEntry.objects.create(
            staff=self.varun,
            subject=self.split_slot,
            allotted_hours="4",
        )

        # Unallotted subject (e.g., COA with no staff assigned)
        SubjectEntry.objects.create(
            subject_name="COA",
            class_name="S4 CSA",
            day="T",
            LAB="L2",
            allotted_hours="3,4",
            period="2026-DEC",
        )

    def _read_workbook(self, query=""):
        request = self.factory.get(f"/export-workload/{query}")
        request.session = {}
        response = export_final_workload(request)
        self.assertEqual(response.status_code, 200)
        return openpyxl.load_workbook(BytesIO(response.content))

    def test_exclude_unallotted_uses_split_hours_and_matches_totals(self):
        wb = self._read_workbook("?include_unassigned=0")
        course_ws = wb["Course Workload"]
        staff_ws = wb["Staff Workload"]

        course_rows = list(course_ws.iter_rows(values_only=True))
        staff_rows = list(staff_ws.iter_rows(values_only=True))

        # COA should be excluded
        subjects_in_course = [r[1] for r in course_rows[1:-1]]
        self.assertEqual(subjects_in_course, ["C"])

        # Split slot should count 1 hr for Varun, not 2 hrs
        self.assertEqual(course_rows[1][3], 1)
        course_total = course_rows[-1][3]
        dept_total = staff_rows[-1][4]
        self.assertEqual(course_total, 1)
        self.assertEqual(dept_total, 1)
        self.assertEqual(course_total, dept_total)

    def test_include_unallotted_shows_unassigned_subject_and_remaining_split_hour(self):
        wb = self._read_workbook("?include_unassigned=1")
        course_ws = wb["Course Workload"]
        staff_ws = wb["Staff Workload"]

        course_rows = list(course_ws.iter_rows(values_only=True))
        staff_rows = list(staff_ws.iter_rows(values_only=True))

        by_subject = {r[1]: r[3] for r in course_rows[1:-1]}
        # C has 1 hr (Varun) + 1 hr (unassigned hour 3) = 2
        self.assertEqual(by_subject["C"], 2)
        # COA has 2 hrs (unassigned)
        self.assertEqual(by_subject["COA"], 2)

        course_total = course_rows[-1][3]
        dept_total = staff_rows[-1][4]
        self.assertEqual(course_total, 4)
        self.assertEqual(dept_total, 1)
