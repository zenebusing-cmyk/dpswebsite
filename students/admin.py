from django.contrib import admin
from .models import Notice

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'student_class', 'created_at')
    list_filter = ('category', 'student_class')
    search_fields = ('title', 'description')
