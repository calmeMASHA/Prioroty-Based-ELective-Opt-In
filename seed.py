import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elective_optin.settings')
django.setup()

from electives.models import Department, Student, Course, StudentCourseHistory

# Clear existing
Department.objects.all().delete()
Student.objects.all().delete()

dept = Department.objects.create(name='Computer Science', code='CSE')
student = Student.objects.create(name='Alice', usn='1XX20CS001', department=dept, semester=6, cgpa=8.5, branch='CSE')

c1 = Course.objects.create(
    title='Machine Learning', code='CS601', department=dept, category='professional', 
    capacity=2, is_open_elective=False, job_perspective='High AI demand', 
    salient_features='Neural Networks, Deep Learning'
)
c2 = Course.objects.create(
    title='Cloud Computing', code='CS602', department=dept, category='professional', 
    capacity=1, is_open_elective=False, job_perspective='Cloud architectures'
)
c3 = Course.objects.create(
    title='Digital Photography', code='OE001', department=dept, category='open', 
    capacity=5, is_open_elective=True, job_perspective='Freelance'
)

# Test constraints: Alice took Machine Learning already
StudentCourseHistory.objects.create(student=student, course=c1, status='past')

print("Database seeded with sample Student, Department, Courses, and History!")
