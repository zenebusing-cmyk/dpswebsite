from django.db import models

class Notice(models.Model):
    CATEGORY_CHOICES = [
        ('update', 'School Update'),
        ('homework', 'Daily Homework'),
        ('exam', 'Exam Schedule'),
        ('vacation', 'Vacation Notice'),
    ]
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='update')
    student_class = models.CharField(max_length=50, blank=True, help_text="Optional (e.g., Class 5, All Classes)")
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_category_display()} - {self.title}"
