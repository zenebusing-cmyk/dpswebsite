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
    subject = models.CharField(max_length=100, blank=True, help_text="e.g., Mathematics, English, Science")
    student_class = models.CharField(max_length=50, blank=True, help_text="e.g., Class 5, All Classes")
    description = models.TextField(blank=True)
    attachment = models.FileField(upload_to='attachments/', blank=True, null=True, help_text="Upload PNG, JPG, or PDF")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_category_display()} - {self.title}"

class Leadership(models.Model):
    ROLE_CHOICES = [
        ('Director', 'Director'),
        ('Principal', 'Principal'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, unique=True)
    name = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100, blank=True)
    photo = models.ImageField(upload_to='leadership/')
    message = models.TextField(blank=True)

    def __str__(self):
        return f"{self.role}: {self.name}"

class TourPhoto(models.Model):
    album = models.CharField(max_length=150, default="Campus & Events", help_text="e.g., Patna Tour, Annual Function")
    title = models.CharField(max_length=150)
    image = models.ImageField(upload_to='gallery/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class FeeStructure(models.Model):
    class_group = models.CharField(max_length=100, help_text="e.g., Nursery, LKG, UKG, Class 1, Class 5")
    tuition_fee = models.CharField(max_length=50, help_text="e.g., ₹500 / month")
    is_free_admission = models.BooleanField(default=False)
    admission_fee = models.CharField(max_length=50, blank=True, help_text="e.g., ₹1,000 (leave blank if Free)")
    registration_fee = models.CharField(max_length=50, blank=True, help_text="e.g., ₹200")
    transport_fee = models.CharField(max_length=100, blank=True, help_text="e.g., ₹400 / month (Distance-wise)")
    extra_charge_name = models.CharField(max_length=100, blank=True, help_text="e.g., Exam Fee, ID Card & Diary, Computer Fee")
    extra_charge_amount = models.CharField(max_length=50, blank=True, help_text="e.g., ₹300")
    notes = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"{self.class_group} - {self.tuition_fee}"
