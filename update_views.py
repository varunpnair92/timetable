import sys

with open('fisat/views.py', 'r') as f:
    content = f.read()

# 1. Update creation to include is_auto_assigned=True
content = content.replace(
    'SubjectEntry.objects.create(subject_name=s1, class_name=batch.name, day=d, allotted_hours=b, LAB=lab1, period=dp)',
    'SubjectEntry.objects.create(subject_name=s1, class_name=batch.name, day=d, allotted_hours=b, LAB=lab1, period=dp, is_auto_assigned=True)'
)
content = content.replace(
    'SubjectEntry.objects.create(subject_name=s2, class_name=batch.name, day=d, allotted_hours=b, LAB=lab2, period=dp)',
    'SubjectEntry.objects.create(subject_name=s2, class_name=batch.name, day=d, allotted_hours=b, LAB=lab2, period=dp, is_auto_assigned=True)'
)
content = content.replace(
    'SubjectEntry.objects.create(subject_name=sub, class_name=batch.name, day=d, allotted_hours=b, LAB=lab, period=dp)',
    'SubjectEntry.objects.create(subject_name=sub, class_name=batch.name, day=d, allotted_hours=b, LAB=lab, period=dp, is_auto_assigned=True)'
)

# 2. Update deletions to only delete auto-assigned
content = content.replace(
    'SubjectEntry.objects.filter(class_name=b.name, period=dp).delete()',
    'SubjectEntry.objects.filter(class_name=b.name, period=dp, is_auto_assigned=True).delete()'
)

# 3. Update clear all allotments
old_clear = '''        with transaction.atomic():
            SubjectEntry.objects.filter(period=dp).delete()
            LabPreference.objects.filter(period=dp).delete()
            ParallelSubjectGroup.objects.filter(period=dp).delete()'''
            
new_clear = '''        with transaction.atomic():
            SubjectEntry.objects.filter(period=dp, is_auto_assigned=True).delete()
            LabPreference.objects.filter(period=dp).delete()
            ParallelSubjectGroup.objects.filter(period=dp).delete()'''

content = content.replace(old_clear, new_clear)

with open('fisat/views.py', 'w') as f:
    f.write(content)
