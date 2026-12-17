from django.test import TestCase
from django.urls import reverse

from students.models import Student


class StudentManagementTests(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            student_name='Taylor Reed',
            roll_number='CS-2026-001',
            email='taylor@example.com',
            phone='555-0123',
            department='Computer Science',
            year_of_study=2,
            gender='Other',
            address='12 Campus Way',
        )

    def test_dashboard_and_student_detail_render(self):
        dashboard = self.client.get(reverse('home'))
        detail = self.client.get(
            reverse('student_detail', args=[self.student.pk])
        )

        self.assertContains(dashboard, '1')
        self.assertContains(detail, 'Taylor Reed')
        self.assertContains(detail, 'Computer Science')

    def test_search_matches_department(self):
        response = self.client.get(
            reverse('student_list'),
            {'q': 'computer science'},
        )

        self.assertContains(response, 'Taylor Reed')
        self.assertEqual(len(response.context['students']), 1)

    def test_student_can_be_created_and_updated(self):
        create_response = self.client.post(
            reverse('add_student'),
            {
                'student_name': 'Jordan Lee',
                'roll_number': 'BIO-2026-002',
                'email': 'jordan@example.com',
                'phone': '555-0199',
                'department': 'Biology',
                'year_of_study': 1,
                'gender': 'Female',
                'address': '4 North Street',
                'date_of_birth': '2005-04-15',
            },
        )
        created = Student.objects.get(roll_number='BIO-2026-002')
        update_response = self.client.post(
            reverse('edit_student', args=[created.pk]),
            {
                'student_name': 'Jordan Lee',
                'roll_number': 'BIO-2026-002',
                'email': 'jordan@example.com',
                'phone': '555-0199',
                'department': 'Biology',
                'year_of_study': 2,
                'gender': 'Female',
                'address': '4 North Street',
                'date_of_birth': '2005-04-15',
            },
        )
        created.refresh_from_db()

        self.assertRedirects(create_response, reverse('student_list'))
        self.assertRedirects(
            update_response,
            reverse('student_detail', args=[created.pk]),
        )
        self.assertEqual(created.year_of_study, 2)

    def test_delete_requires_confirmation_then_post(self):
        confirmation = self.client.get(
            reverse('delete_student', args=[self.student.pk])
        )

        self.assertEqual(confirmation.status_code, 200)
        self.assertTrue(Student.objects.filter(pk=self.student.pk).exists())

        response = self.client.post(
            reverse('delete_student', args=[self.student.pk])
        )

        self.assertRedirects(response, reverse('student_list'))
        self.assertFalse(Student.objects.filter(pk=self.student.pk).exists())
