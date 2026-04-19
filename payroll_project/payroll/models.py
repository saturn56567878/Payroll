from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    designation = models.CharField(max_length=50)
    basic_salary = models.FloatField()

    def __str__(self):
        return f"{self.name} ({self.designation})"

class Payroll(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    month = models.CharField(max_length=20)
    bonus = models.FloatField(default=0)
    deductions = models.FloatField(default=0)

    def net_salary(self):
        tax = self.employee.basic_salary * 0.1
        return self.employee.basic_salary + self.bonus - self.deductions - tax