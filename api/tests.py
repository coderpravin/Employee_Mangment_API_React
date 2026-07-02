from django.test import TestCase
from djago.core.exceptions import ValidationError
from .models import Employee, Salary, Department

# Create your tests here.

class EmployeeModelTest(TestCase):
    def setUp(self):
        self.dept = Department.objects.create(department_id=1, department_name="Web Devlopment")
        self.salary = Salary.objects.create(s_amount=80000)

    def test_mobile_number_exact_10_digit(self):
        employee = Employee(
            e_id = "EMP01",
            e_name = "Pravin",
            e_lname = "Patil",
            e_age = 30,
            e_email = "pravin@gmail.com",
            e_mobile = "9769908370",
            e_salary = self.salary,
            e_department = self.dept
        )
        try:
            employee.full_clean()

        except ValidationError:
            self.fail("The mobile number not be 10 digit")

    def test_mobile_number_short_10_digit(self):
        employee = Employee(
            e_id = "EMP01",
            e_name = "Pravin",
            e_lname = "Patil",
            e_age = 30,
            e_email = "pravin@gmail.com",
            e_mobile = "9769908",
            e_salary = self.salary,
            e_department = self.dept
        )

        with self.assertRaises(ValidationError):
            employee.full_clean()

    def test_mobile_number_contain_alphabets(self):
        employee = Employee(
            e_id = "EMP01",
            e_name = "Pravin",
            e_lname = "Patil",
            e_age = 30,
            e_email = "pravin@gmail.com",
            e_mobile = "976990837A",
            e_salary = self.salary,
            e_department = self.dept
        )

        with self.assertRaises(ValidationError):
            employee.full_clean()


