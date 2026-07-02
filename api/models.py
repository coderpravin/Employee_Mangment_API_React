from django.db import models
from django.core.exceptions import ValidationError
# Create your models here.

class Department(models.Model):
    department_id = models.CharField(max_length=10, primary_key=True)
    department_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.department_name

def salary_validator(value):
    if len(value)>=8 and not value.isdigit():
        raise ValidationError("The salary range should be below 8 digit")

class Salary(models.Model):
    s_amount = models.CharField(max_length=8, validators=[salary_validator])

    def __str__(self):
        return self.s_amount 
    
class ModelType(models.Model):
    Type_Choices = [
        ('2_wheeler', '2 Wheeler'),
        ('3_wheeler', '3 Wheeler'),
        ('4_wheeler', '4 Wheeler'),
        ('8_wheeler', '8 Wheeler'),
    ]

    Part_Choices = [
        ('bike', 'Bike'),
        ('scooty', 'Scooty'),
        ('auto', 'Auto'),
        ('car', 'Car'),
        ('bus', 'Bus'),
        ('truck', 'Truck'),
    ]
    model_name = models.CharField(max_length=200, unique=True) 
    model_type = models.CharField(max_length=200, choices=Type_Choices)
    model_part = models.CharField(max_length=200, choices=Part_Choices)

    def __str__(self):
        return self.model_name

def age_validatior(age):
    if age < 21 or age > 61:
        raise ValidationError("The age should be between 22 to 60.")
    return age
    
def mobile_validator(value):
    if len(value) != 10 or not value.isdigit():
        raise ValidationError("The mobile number should be 10 digit")
    return value



class Employee(models.Model):
    e_id = models.CharField(max_length=20, primary_key=True)
    e_name = models.CharField(max_length=200)
    e_lname = models.CharField(max_length=200)
    e_age =  models.IntegerField(validators=[age_validatior])
    e_email = models.EmailField(unique=True)
    e_mobile =  models.CharField(max_length=10, validators=[mobile_validator])
    e_salary = models.ForeignKey(Salary, on_delete=models.CASCADE)
    e_department = models.ForeignKey(Department, on_delete=models.CASCADE)



class Vehicle(models.Model):
    vehicle_name_plate = models.CharField(max_length=20, unique=True)
    model_name = models.ForeignKey(ModelType, on_delete=models.SET_NULL, null=True)
    choice = models.CharField(max_length=100, choices=ModelType.Type_Choices)
    is_availbale = models.BooleanField(default=False)
    assigned_to = models.OneToOneField(Employee, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.model_name.model_name}"
    
    