from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from students.forms import StudentForm
from students.models import Student


def home(request):
    return render(
        request,
        'students/home.html',
        {
            'total_students': Student.objects.count(),
            'total_departments': (
                Student.objects.values('department').distinct().count()
            ),
            'recent_students': Student.objects.all()[:5],
        },
    )


def student_list(request):
    query = request.GET.get('q', '').strip()
    students = Student.objects.all()

    if query:
        students = students.filter(
            Q(student_name__icontains=query)
            | Q(roll_number__icontains=query)
            | Q(department__icontains=query)
        )

    return render(
        request,
        'students/student_list.html',
        {
            'students': students,
            'total_students': Student.objects.count(),
            'q': query,
        },
    )


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(
        request,
        'students/student_form.html',
        {'form': form, 'page_heading': 'Add a student'},
    )


def edit_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('student_detail', student_id=student.pk)
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/student_form.html',
        {
            'form': form,
            'student': student,
            'page_heading': 'Edit student',
        },
    )


def student_detail(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    return render(request, 'students/student_detail.html', {'student': student})


def delete_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('student_list')

    return render(
        request,
        'students/confirm_delete.html',
        {'student': student},
    )
