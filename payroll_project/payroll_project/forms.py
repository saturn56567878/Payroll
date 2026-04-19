from django import forms
from payroll.models import Employee,Payroll

class EmployeeForm(forms.ModelForm):
    name = forms.CharField()
    email = forms.EmailField()
    designation = forms.CharField()
    basic_salary = forms.FloatField()
    class Meta:
        model = Employee
        fields = '__all__'

class PayrollForm(forms.ModelForm):
    employee = forms.ModelChoiceField(queryset=Employee.objects.all())
    month = forms.CharField()
    bonus = forms.FloatField()
    deductions = forms.FloatField()

    class Meta:
        model = Payroll
        fields = '__all__'