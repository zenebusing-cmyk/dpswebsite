from django.contrib import admin
from .models import (
    Notice, Leadership, TourPhoto, FeeStructure, StaffMember,
    SchoolRoutine, AdmissionInquiry, Student, StudentFeeRecord, ExamResult, SubjectMark
)

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'subject', 'student_class', 'created_at')
    list_filter = ('category', 'student_class')
    search_fields = ('title', 'subject', 'description')

@admin.register(StaffMember)
class StaffMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'designation', 'qualification', 'subject', 'display_order')
    list_editable = ('display_order',)
    search_fields = ('name', 'designation', 'subject')

@admin.register(AdmissionInquiry)
class AdmissionInquiryAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'applying_for_class', 'parent_name', 'phone', 'status', 'submitted_at')
    list_filter = ('status', 'applying_for_class')
    list_editable = ('status',)
    search_fields = ('student_name', 'parent_name', 'phone', 'village_or_address')

class SubjectMarkInline(admin.TabularInline):
    model = SubjectMark
    extra = 6

@admin.register(ExamResult)
class ExamResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'exam_name', 'total_obtained_marks', 'total_max_marks', 'percentage', 'grade')
    list_filter = ('exam_name', 'student__student_class')
    inlines = [SubjectMarkInline]

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('admission_no', 'name', 'student_class', 'roll_no', 'dob', 'phone')
    list_filter = ('student_class',)
    search_fields = ('admission_no', 'name', 'father_name', 'phone')

@admin.register(StudentFeeRecord)
class StudentFeeRecordAdmin(admin.ModelAdmin):
    list_display = ('student', 'title', 'total_amount', 'paid_amount', 'balance_due', 'status', 'due_date')
    list_filter = ('status', 'student__student_class')
    list_editable = ('paid_amount', 'status')

admin.site.register(Leadership)
admin.site.register(TourPhoto)
admin.site.register(FeeStructure)
admin.site.register(SchoolRoutine)
