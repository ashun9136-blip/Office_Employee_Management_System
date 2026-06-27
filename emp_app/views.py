from selectors import SelectSelector

from django.http import HttpResponse
from django.shortcuts import render
from django.template import context
from django.views.decorators import http
from django.db.models import Q
from .models import Employee, Role, Department
from datetime import datetime


def index(request):
    return render(request,'index.html')

# Create your views here.
def all_emp(request):
    emps = Employee.objects.all()
    context = {'emps':emps}

    print(context)
    return render(request,'view_all_emp.html', context)


def add_emp(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        salary = int(request.POST['salary'])
        bonus = int(request.POST['bonus'])
        phone = int(request.POST['phone'])
        dept = request.POST['dept']
        role = int(request.POST['role'])
        new_emp=Employee(first_name=first_name, last_name=last_name, salary=salary, bonus=bonus, phone=phone, dept_id=dept, role_id=role, hire_date=datetime.now())
        new_emp.save()
        return HttpResponse("Employee added successfully")

    elif request.method == 'GET':
        return render(request,'add_emp.html')
    else:
        return HttpResponse("Invalid Request!")

    return render(request,'add_emp.html')


def remove_emp(request, emp_id = 0):
    if emp_id:
        try:
            emp_to_be_removed = Employee.objects.get(id=emp_id)
            emp_to_be_removed.delete()
            return HttpResponse("Employee removed successfully")

        except:
            return HttpResponse("Employee with id " + str(emp_id) + " does not exist")

    emps = Employee.objects.all()
    context = {'emps':emps}
    return render(request,'remove_emp.html', context)


def filter_emp(request):
    if request.method == 'POST':
        # Use .get() to prevent MultiValueDictKeyError if fields are empty
        name = request.POST['name']
        dept = request.POST['dept']
        role = request.POST['role']

        emps = Employee.objects.all()

        if name:
            # Fixed the Q object syntax to evaluate both fields
            emps = emps.filter(Q(first_name__icontains=name) | Q(last_name__icontains=name))
        if dept:
            emps = emps.filter(dept__name__icontains=dept)
        if role:
            emps = emps.filter(role__name__icontains=role)

        context = {
            'emps': emps,
            # It's usually helpful to pass the submitted values back to the template
            # so the user can see what they filtered by.

        }
        return render(request, 'view_all_emp.html', context)

    elif request.method == 'GET':
        # Render the initial filtering page
        return render(request, 'filter_emp.html')

    else:
        return HttpResponse("Invalid Request!")
