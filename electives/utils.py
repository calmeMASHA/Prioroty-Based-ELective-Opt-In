from django.db import transaction
from .models import Course, Preference

def check_eligibility(student, course):
    return not student.course_history.filter(course=course).exists()

def get_real_time_seat_counts():
    """Returns a dict mapping course_id to available seats."""
    courses = Course.objects.all()
    # Count how many students have 'allocated' status for each course
    availability = {}
    for c in courses:
        allocated = c.preference_set.filter(status='allocated').count()
        availability[c.id] = c.capacity - allocated
    return availability

def allocate_seats():
    with transaction.atomic():
        # First-cum-first-serve ordering based on timestamp, then by rank
        pending_preferences = Preference.objects.filter(status='pending').order_by('timestamp', 'rank')
        
        capacity_map = get_real_time_seat_counts()
        allocated_students = set(Preference.objects.filter(status='allocated').values_list('student_id', flat=True))

        for pref in pending_preferences:
            if pref.student_id in allocated_students:
                # Student already got a higher preference course
                pref.status = 'rejected'
                pref.save()
                continue
            
            seats_left = capacity_map.get(pref.course_id, 0)
            if seats_left > 0:
                pref.status = 'allocated'
                capacity_map[pref.course_id] -= 1
                allocated_students.add(pref.student_id)
            else:
                pref.status = 'waitlisted'
            
            pref.save()
