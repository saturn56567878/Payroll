from django.contrib import admin
from payroll.models import Employee

# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'designation','basic_salary']
admin.site.register(Employee, EmployeeAdmin)