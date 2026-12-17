from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Student(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
        ('Prefer not to say', 'Prefer not to say'),
    ]
    YEAR_CHOICES = [(year, f'Year {year}') for year in range(1, 7)]

    roll_number = models.CharField(max_length=20, unique=True)
    student_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    phone = models.CharField(max_length=20)
    department = models.CharField(max_length=100)
    year_of_study = models.PositiveSmallIntegerField(
        choices=YEAR_CHOICES,
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(6)],
    )
    gender = models.CharField(max_length=20, choices=GENDER_CHOICES)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(blank=True, null=True)

    # Keep the original columns so existing student data is not discarded.
    age = models.PositiveIntegerField(blank=True, null=True, editable=False)
    marks = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True,
        editable=False,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )

    class Meta:
        ordering = ['student_name', 'roll_number']

    def __str__(self):
        return f'{self.roll_number} - {self.student_name}'
