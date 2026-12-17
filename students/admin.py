from django.contrib import admin

from students.models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'student_name',
        'roll_number',
        'email',
        'department',
        'year_of_study',
    )
    list_filter = ('department', 'year_of_study')
    search_fields = (
        'student_name',
        'roll_number',
        'email',
        'department',
    )
    ordering = ('student_name',)
    fields = (
        'student_name',
        'roll_number',
        'email',
        'phone',
        'department',
        'year_of_study',
        'gender',
        'address',
        'date_of_birth',
    )
