import csv
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from .models import Course, Preference, Student
from .forms import PreferenceForm
from .utils import allocate_seats, get_real_time_seat_counts

def catalog(request):
    category = request.GET.get('category')
    department = request.GET.get('department')
    is_open = request.GET.get('open_elective')

    courses = Course.objects.select_related('department').all()

    if category:
        courses = courses.filter(category=category)
    if department:
        courses = courses.filter(department__code=department)
    if is_open == 'true':
        courses = courses.filter(is_open_elective=True)

    # Let's attach available seats
    seats_map = get_real_time_seat_counts()
    for c in courses:
        c.available_seats = seats_map.get(c.id, 0)

    context = {'courses': courses}
    return render(request, 'electives/catalog.html', context)

def submit_preference(request):
    # Dummy login for MVP: get the first student
    student = Student.objects.first()
    if not student:
        return HttpResponse("No student registered in DB. Please use admin to add a student.")

    if request.method == 'POST':
        form = PreferenceForm(request.POST, student=student)
        if form.is_valid():
            pref = form.save(commit=False)
            pref.student = student
            pref.save()
            messages.success(request, "Preference submitted successfully!")
            return redirect('results')
        else:
            messages.error(request, "Error submitting preference. Please check constraints.")
    else:
        form = PreferenceForm(student=student)

    # Also show all submitted preferences
    preferences = Preference.objects.filter(student=student).order_by('rank')

    return render(request, 'electives/submit.html', {
        'form': form,
        'student': student,
        'preferences': preferences,
        'courses': Course.objects.all()
    })

def results(request):
    student = Student.objects.first()
    preferences = Preference.objects.filter(student=student).order_by('rank')
    return render(request, 'electives/results.html', {'preferences': preferences, 'student': student})

def trigger_allocation(request):
    allocate_seats()
    messages.success(request, "Allocation algorithm run successfully.")
    return redirect('catalog')

def export_csv(request):
    category = request.GET.get('category')
    department = request.GET.get('department')

    preferences = Preference.objects.select_related('student', 'course').order_by('student', 'rank')

    if category:
        preferences = preferences.filter(course__category=category)
    if department:
        preferences = preferences.filter(course__department__code=department)

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="allocation_report.csv"'

    writer = csv.writer(response)
    writer.writerow(['Student USN', 'Student Name', 'Course Code', 'Course Title', 'Rank', 'Status', 'Timestamp'])

    for pref in preferences:
        writer.writerow([
            pref.student.usn,
            pref.student.name,
            pref.course.code,
            pref.course.title,
            pref.rank,
            pref.status,
            pref.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        ])

    return response

def get_seats_ajax(request):
    seats = get_real_time_seat_counts()
    return JsonResponse(seats)
