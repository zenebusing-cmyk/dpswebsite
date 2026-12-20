from django.contrib import admin
from .models import Notice, Leadership, TourPhoto, FeeStructure, StaffMember, SchoolRoutine, AdmissionInquiry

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

from .models import Notice, Leadership, TourPhoto, FeeStructure, StaffMember, SchoolRoutine, AdmissionInquiry

@admin.register(AdmissionInquiry)
class AdmissionInquiryAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'applying_for_class', 'parent_name', 'phone', 'status', 'submitted_at')
    list_filter = ('status', 'applying_for_class')
    list_editable = ('status',)
    search_fields = ('student_name', 'parent_name', 'phone', 'village_or_address')

admin.site.register(Leadership)
admin.site.register(TourPhoto)
admin.site.register(FeeStructure)
admin.site.register(SchoolRoutine)

