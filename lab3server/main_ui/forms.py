from django import forms
from main.models import Student  # імпорт твоєї моделі

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'