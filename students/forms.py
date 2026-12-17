from django import forms

from students.models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'student_name',
            'roll_number',
            'email',
            'phone',
            'department',
            'year_of_study',
            'gender',
            'address',
            'date_of_birth',
        ]
        labels = {
            'student_name': 'Student Name',
            'roll_number': 'Roll Number',
            'email': 'Email Address',
            'phone': 'Phone Number',
            'department': 'Department',
            'year_of_study': 'Year of Study',
            'gender': 'Gender',
            'address': 'Address',
            'date_of_birth': 'Date of Birth',
        }
        widgets = {
            'student_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Alex Morgan',
                'autocomplete': 'name',
            }),
            'roll_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. CS-2026-014',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'student@example.com',
                'autocomplete': 'email',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number',
                'autocomplete': 'tel',
            }),
            'department': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Computer Science',
            }),
            'year_of_study': forms.Select(attrs={'class': 'form-select'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter home or mailing address',
                'rows': 3,
                'autocomplete': 'street-address',
            }),
            'date_of_birth': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
        }
