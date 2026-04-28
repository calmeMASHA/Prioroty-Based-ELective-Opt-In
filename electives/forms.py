from django import forms
from .models import Preference, Course, StudentCourseHistory

class PreferenceForm(forms.ModelForm):
    class Meta:
        model = Preference
        fields = ['course', 'rank']
        widgets = {
            'course': forms.Select(attrs={'class': 'form-select'}),
            'rank': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
        }

    def __init__(self, *args, **kwargs):
        self.student = kwargs.pop('student', None)
        super().__init__(*args, **kwargs)
        if self.student:
            # Optionally filter courses here to not show taken courses, 
            # but user requirement mentions "Try to opt for already-studied -> shows error".
            pass

    def clean_course(self):
        course = self.cleaned_data.get('course')
        if not self.student:
            return course

        # Constraints
        history = StudentCourseHistory.objects.filter(student=self.student, course=course).first()
        if history:
            if history.status == 'past':
                raise forms.ValidationError("You have already studied this course earlier.")
            elif history.status == 'future':
                raise forms.ValidationError("You are scheduled to take this course in a future semester.")
        
        return course
