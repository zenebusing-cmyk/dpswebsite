from django.contrib import admin
from .models import Notice, Leadership, TourPhoto

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'subject', 'student_class', 'created_at')
    list_filter = ('category', 'student_class')
    search_fields = ('title', 'subject', 'description')

admin.site.register(Leadership)
admin.site.register(TourPhoto)
