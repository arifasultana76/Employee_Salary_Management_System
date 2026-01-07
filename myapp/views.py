from django.shortcuts import render, redirect
from .models import EmployeeModel


# Salary Calculation Functions 

def house_rent_allowance(basic_salary, percent):
    return basic_salary * (percent / 100)


def dearness_allowance(basic_salary, percent):
    return basic_salary * (percent / 100)


def travel_allowance(basic_salary, percent):
    return basic_salary * (percent / 100)


def overtime_allowance(hours):
    return hours * 100   # per hour 100 taka


# Views 

def home(request):
    return render(request, 'base.html')


def employeelist(request):
    employees = EmployeeModel.objects.all()
    return render(request, 'employeelist.html', {'employees': employees})


def addemployee(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')

        basic_salary = float(request.POST.get('basic_salary'))
        hra_percent = float(request.POST.get('hra_percent'))
        da_percent = float(request.POST.get('da_percent'))
        ta_percent = float(request.POST.get('ta_percent'))
        overtime_hours = float(request.POST.get('overtime_hours'))

        hra = house_rent_allowance(basic_salary, hra_percent)
        da = dearness_allowance(basic_salary, da_percent)
        ta = travel_allowance(basic_salary, ta_percent)
        overtime = overtime_allowance(overtime_hours)

        gross_salary = basic_salary + hra + da + ta + overtime

        EmployeeModel.objects.create(
            name=name,
            address=address,
            basic_salary=basic_salary,
            hra_percent=hra_percent,
            da_percent=da_percent,
            ta_percent=ta_percent,
            overtime_hours=overtime_hours,
            gross_salary=gross_salary
        )

        return redirect('employeelist')

    return render(request, 'addemployee.html')


def editemployee(request, employee_id):
    employee = EmployeeModel.objects.get(id=employee_id)

    if request.method == 'POST':
        employee.name = request.POST.get('name')
        employee.address = request.POST.get('address')

        employee.basic_salary = float(request.POST.get('basic_salary'))
        employee.hra_percent = float(request.POST.get('hra_percent'))
        employee.da_percent = float(request.POST.get('da_percent'))
        employee.ta_percent = float(request.POST.get('ta_percent'))
        employee.overtime_hours = float(request.POST.get('overtime_hours'))

        hra = house_rent_allowance(employee.basic_salary, employee.hra_percent)
        da = dearness_allowance(employee.basic_salary, employee.da_percent)
        ta = travel_allowance(employee.basic_salary, employee.ta_percent)
        overtime = overtime_allowance(employee.overtime_hours)

        employee.gross_salary = (
            employee.basic_salary + hra + da + ta + overtime
        )

        employee.save()
        return redirect('employeelist')

    return render(request, 'editemployee.html', {'employee': employee})


def deleteemployee(request, employee_id):
    EmployeeModel.objects.get(id=employee_id).delete()
    return redirect('employeelist')
