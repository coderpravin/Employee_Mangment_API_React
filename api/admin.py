from django.contrib import admin
from .models import Employee, Department, Salary, Vehicle, ModelType

# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ["e_id", "e_name", "e_lname", "e_age", "e_email", "e_mobile", "e_salary", "e_department"]
admin.site.register(Employee, EmployeeAdmin)


class DepartmentAdmin(admin.ModelAdmin):
    list_display = ["department_id", "department_name"]
admin.site.register(Department, DepartmentAdmin)


class SalaryAdmin(admin.ModelAdmin):
    list_display = ["s_amount"]
admin.site.register(Salary, SalaryAdmin)


class VehicleAdmin(admin.ModelAdmin):
    list_display = ["vehicle_name_plate", "model_name", "choice", "is_availbale", "assigned_to"]
admin.site.register(Vehicle, VehicleAdmin)


class ModelTypeAdmin(admin.ModelAdmin):
    list_display = ["model_name", "model_type", "model_part"]
admin.site.register(ModelType, ModelTypeAdmin)

