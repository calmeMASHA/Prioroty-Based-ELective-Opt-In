from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

CATEGORY_CHOICES = (
    ('professional', 'Professional Elective'),
    ('open', 'Open Elective'),
    ('ability', 'Ability Enhancement'),
)

PREFERENCE_STATUS = (
    ('pending', 'Pending'),
    ('allocated', 'Allocated'),
    ('waitlisted', 'Waitlisted'),
    ('rejected', 'Rejected'),
)

class Department(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.name

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    usn = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    semester = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(8)])
    cgpa = models.FloatField(validators=[MinValueValidator(0.0), MaxValueValidator(10.0)])
    branch = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} ({self.usn})"

class Course(models.Model):
    title = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    is_open_elective = models.BooleanField(default=False)
    
    # Details
    job_perspective = models.TextField(blank=True)
    salient_features = models.TextField(blank=True)
    prerequisites = models.TextField(blank=True)
    
    # Allocation Constraints
    capacity = models.IntegerField()
    branch_quota = models.JSONField(default=dict, blank=True, help_text="Format: {'CSE': 10, 'ECE': 10}")
    
    def __str__(self):
        return f"{self.title} ({self.code})"

class StudentCourseHistory(models.Model):
    HISTORY_TYPE = (
        ('past', 'Already Studied'),
        ('future', 'Scheduled for Future Semester'),
    )
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='course_history')
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=HISTORY_TYPE)

    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student.usn} - {self.course.code} ({self.status})"

class Preference(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='preferences')
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    rank = models.IntegerField(validators=[MinValueValidator(1)])
    status = models.CharField(max_length=15, choices=PREFERENCE_STATUS, default='pending')
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'course')
        ordering = ['student', 'rank']

    def __str__(self):
        return f"{self.student.usn} -> {self.course.code} (Rank: {self.rank})"
