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
    photo = models.ImageField(upload_to='leadership/', blank=True, null=True)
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


class StaffMember(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100, help_text="e.g., Assistant Principal, Teacher In-Charge, TGT Science, PRT")
    qualification = models.CharField(max_length=100, blank=True, help_text="e.g., B.A., D.El.Ed., M.Sc., B.Ed.")
    subject = models.CharField(max_length=100, blank=True, help_text="e.g., Mathematics, English, All Subjects")
    experience = models.CharField(max_length=50, blank=True, help_text="e.g., 8 Years")
    photo = models.ImageField(upload_to='staff/', blank=True, null=True)
    display_order = models.PositiveIntegerField(default=10, help_text="Lower numbers appear first (e.g., 1, 2, 3)")

    class Meta:
        ordering = ['display_order', 'name']

    def __str__(self):
        return f"{self.name} ({self.designation})"


class SchoolRoutine(models.Model):
    assembly_steps = models.TextField(
        default="1. English School Prayer & National Pledge\n2. Group Song & Daily News (English / Hindi)\n3. General Knowledge Quiz & Principal Address\n4. National Anthem",
        help_text="Enter each assembly activity on a new line"
    )
    weekly_focus = models.TextField(
        default="English Thought, Hindi/Urdu Thought, GK Quiz, Current Affairs, English Speaking, and Saturday Drawing.",
        help_text="Mon–Sat daily focus activities"
    )
    school_timings = models.CharField(
        max_length=150,
        default="8:00 AM – 1:30 PM (Monday to Saturday)",
        help_text="e.g., Summer: 7:30 AM – 12:30 PM | Winter: 8:30 AM – 2:00 PM"
    )

    def __str__(self):
        return "Campus Assembly & Daily Routine"


class AdmissionInquiry(models.Model):
    STATUS_CHOICES = [
        ('new', 'New Inquiry'),
        ('contacted', 'Called / Contacted'),
        ('admitted', 'Admitted'),
    ]
    student_name = models.CharField(max_length=100)
    parent_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    applying_for_class = models.CharField(max_length=50, help_text="e.g., Nursery, LKG, Class 1, Class 5")
    village_or_address = models.CharField(max_length=200, blank=True)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.student_name} ({self.applying_for_class}) - {self.phone}"


class Student(models.Model):
    CLASS_CHOICES = [
        ('Nursery', 'Nursery'), ('LKG', 'LKG'), ('UKG', 'UKG'),
        ('Class 1', 'Class 1'), ('Class 2', 'Class 2'), ('Class 3', 'Class 3'),
        ('Class 4', 'Class 4'), ('Class 5', 'Class 5'), ('Class 6', 'Class 6'),
        ('Class 7', 'Class 7'), ('Class 8', 'Class 8'),
    ]
    admission_no = models.CharField(max_length=30, unique=True, help_text="e.g., DPS-2026-01")
    name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100, blank=True)
    student_class = models.CharField(max_length=30, choices=CLASS_CHOICES)
    roll_no = models.CharField(max_length=20)
    dob = models.DateField(help_text="Used as Student Login Password (YYYY-MM-DD)")
    phone = models.CharField(max_length=20, help_text="Parent WhatsApp number (e.g., 919876543210)")
    address = models.CharField(max_length=200, blank=True)
    photo = models.ImageField(upload_to='students/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.admission_no} - {self.student_class})"


class StudentFeeRecord(models.Model):
    STATUS_CHOICES = [
        ('paid', 'Paid'),
        ('partial', 'Partially Paid'),
        ('due', 'Payment Due'),
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='fee_records')
    title = models.CharField(max_length=100, help_text="e.g., April–June Tuition & Transport")
    total_amount = models.DecimalField(max_digits=8, decimal_places=2)
    paid_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    due_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='due')
    reminder_note = models.CharField(max_length=200, blank=True, help_text="e.g., Please clear before Half-Yearly Exams")
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def balance_due(self):
        return max(self.total_amount - self.paid_amount, 0)

    def __str__(self):
        return f"{self.student.name} - {self.title} (Due: ₹{self.balance_due})"


class ExamResult(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='results')
    exam_name = models.CharField(max_length=100, help_text="e.g., Half-Yearly Exam 2026, Annual Exam 2026")
    session = models.CharField(max_length=30, default="2026-27")
    discipline_grade = models.CharField(max_length=10, default="A", help_text="A+, A, B, C")
    drawing_grade = models.CharField(max_length=10, default="A")
    gk_oral_grade = models.CharField(max_length=10, default="A")
    attendance_days = models.CharField(max_length=30, blank=True, help_text="e.g., 105 / 112 Days")
    teacher_remarks = models.CharField(max_length=200, default="Keep up the good work!")
    published_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_max_marks(self):
        return sum(s.max_marks for s in self.subjects.all())

    @property
    def total_obtained_marks(self):
        return sum(s.marks_obtained for s in self.subjects.all())

    @property
    def percentage(self):
        if self.total_max_marks == 0:
            return 0
        return round((self.total_obtained_marks / self.total_max_marks) * 100, 2)

    @property
    def grade(self):
        pct = self.percentage
        if pct >= 90: return "A+"
        elif pct >= 80: return "A"
        elif pct >= 70: return "B+"
        elif pct >= 60: return "B"
        elif pct >= 50: return "C"
        elif pct >= 33: return "D"
        return "Needs Improvement"

    def __str__(self):
        return f"{self.student.name} - {self.exam_name} ({self.percentage}%)"


class SubjectMark(models.Model):
    result = models.ForeignKey(ExamResult, on_delete=models.CASCADE, related_name='subjects')
    subject_name = models.CharField(max_length=80)
    max_marks = models.PositiveIntegerField(default=100)
    marks_obtained = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.subject_name}: {self.marks_obtained}/{self.max_marks}"
