from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from payroll_project.forms import EmployeeForm,PayrollForm
from payroll.models import Employee,Payroll

# Create your views here.
def signIn_view(request):
    return render(request, 'payroll/signIn.html')

@login_required
def home_view(request):
    return render(request, 'payroll/base.html')

@login_required
def add_view(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
    form = EmployeeForm()
    return render(request, 'payroll/addEmp.html',{'form':form})

@login_required
def view_emp(request):
    emp_list = Employee.objects.all()
    return render(request, 'payroll/viewEmp.html',{'emp_list':emp_list})

@login_required
def add_payroll_view(request):
    employees = Employee.objects.all()
    if request.method == 'POST':
        form = PayrollForm(request.POST)
        if form.is_valid():
            form.save()
    form = PayrollForm()
    return render(request, 'payroll/addPay.html', {'form': form,'employees': employees})

@login_required
def payroll_list_view(request):
    payrolls = Payroll.objects.select_related('employee').all()
    return render(request, 'payroll/payroll_list.html', {'payrolls': payrolls})