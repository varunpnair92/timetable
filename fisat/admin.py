from django.contrib import admin
from .models import SubjectEntry,Staff,TimetableEntry, Batch, BatchSubject

@admin.register(SubjectEntry)
class SubjectEntryAdmin(admin.ModelAdmin):
    list_display = (
        "subject_name",
        "class_name",
        "day",
        "allotted_hours",
        "LAB",
        "period",
        "allow_split_allotment",
    )
    list_editable = ("allow_split_allotment",)
    list_filter = ("period", "day", "allow_split_allotment", "class_name")
    search_fields = ("subject_name", "class_name")


@admin.register(TimetableEntry)
class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = ("staff", "subject", "allotted_hours")
    search_fields = ("staff__name", "subject__subject_name", "subject__class_name")


admin.site.register(Staff)
admin.site.register(Batch)
admin.site.register(BatchSubject)



