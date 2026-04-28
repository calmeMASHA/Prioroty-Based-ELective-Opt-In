from django.contrib import admin
from .models import Department, Student, Course, StudentCourseHistory, Preference

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('code', 'name')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('usn', 'name', 'department', 'semester', 'cgpa')
    search_fields = ('usn', 'name')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'department', 'category', 'is_open_elective', 'capacity')
    list_filter = ('category', 'is_open_elective', 'department')
    search_fields = ('code', 'title')

@admin.register(StudentCourseHistory)
class StudentCourseHistoryAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'status')
    list_filter = ('status',)

@admin.register(Preference)
class PreferenceAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'rank', 'status', 'timestamp')
    list_filter = ('status',)
    search_fields = ('student__usn', 'course__code')
