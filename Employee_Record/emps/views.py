from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Employee,Department
from .forms import EmployeeForm,DepartmentForm



@login_required
def dashboard(request):
    return render(request, "dashboard.html")




# Employee List
def employee_list(request):
    employees = Employee.objects.all()

    search = request.GET.get('search')

    if search:
        employees = Employee.objects.filter(
            name__icontains=search
        ) | Employee.objects.filter(
            employee_id__icontains=search
        ) | Employee.objects.filter(
            department__icontains=search
        )

    context = {
        'employees': employees
    }

    return render(request, 'employee_list.html', context)


# Add Employee
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('employee_list')

    else:
        form = EmployeeForm()

    return render(request, 'employee_form.html', {
        'form': form,
        'title': 'Add Employee'
    })


# Employee Detail / View
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    return render(request, 'employee_detail.html', {
        'employee': employee
    })


# Edit Employee
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('employee_detail', pk=employee.pk)

    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employee_form.html', {
        'form': form,
        'title': 'Edit Employee'
    })


# Delete Employee
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')

    return render(request, 'employee_confirm_delete.html', {
        'employee': employee
    })
def department(request):
    departments = Department.objects.all()
    return render( request,"departments.html",{"departments": departments} )



# Department List
def department_list(request):
    departments = Department.objects.all().order_by('name')

    return render(request, 'departments.html', {
        'departments': departments
    })


# Department Detail/View
def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)

    return render(request, 'department_detail.html', {
        'department': department
    })


# Add Department
def department_create(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('department_list')
    else:
        form = DepartmentForm()

    return render(request, 'department_form.html', {
        'form': form,
        'title': 'Add Department'
    })


# Edit Department
def department_update(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()
            return redirect('department_list')
    else:
        form = DepartmentForm(instance=department)

    return render(request, 'department_form.html', {
        'form': form,
        'title': 'Edit Department'
    })


# Delete Department
def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        department.delete()
        return redirect('department_list')

    return render(request, 'department_confirm_delete.html', {
        'department': department
    })


# Department List
def department_list(request):
    departments = Department.objects.all().order_by('name')

    return render(request, 'departments.html', {
        'departments': departments
    })


# Department Detail/View
def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)

    return render(request, 'department_detail.html', {
        'department': department
    })


# Add Department
def department_create(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('department_list')
    else:
        form = DepartmentForm()

    return render(request, 'department_form.html', {
        'form': form,
        'title': 'Add Department'
    })


# Edit Department
def department_update(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()
            return redirect('department_list')
    else:
        form = DepartmentForm(instance=department)

    return render(request, 'department_form.html', {
        'form': form,
        'title': 'Edit Department'
    })


# Delete Department
def department_delete(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == 'POST':
        department.delete()
        return redirect('department_list')

    return render(request, 'department_confirm_delete.html', {
        'department': department
    })    

