
# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Employee
from .forms import EmployeeForm

# READ: Display all employees and search
def employee_list(request):
    query = request.GET.get('q', '')

    employees = Employee.objects.all().order_by('-id')

    if query:
        employees = employees.filter(name__icontains=query) | employees.filter(
            department__icontains=query
        ) | employees.filter(email__icontains=query)

    return render(request, 'employees/employee_list.html', {
        'employees': employees,
        'query': query
    })


# CREATE: Add a new employee
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Employee added successfully!')
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'employees/employee_form.html', {
        'form': form,
        'title': 'Add Employee'
    })


# READ: Display one employee
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    return render(request, 'employees/employee_detail.html', {
        'employee': employee
    })


# UPDATE: Edit employee
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            messages.success(request, 'Employee updated successfully!')
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employees/employee_form.html', {
        'form': form,
        'title': 'Update Employee'
    })


# DELETE: Delete employee
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        employee.delete()
        messages.success(request, 'Employee deleted successfully!')
        return redirect('employee_list')

    return render(request, 'employees/employee_confirm_delete.html', {
        'employee': employee
    })