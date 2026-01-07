from django.db import models

class EmployeeModel(models.Model):
    name = models.CharField(max_length=100, null=True)
    address = models.CharField(max_length=200, null=True)

    basic_salary = models.PositiveIntegerField(null=True)

    hra_percent = models.PositiveIntegerField(null=True)
    da_percent = models.PositiveIntegerField(null=True)
    ta_percent = models.PositiveIntegerField(null=True)

    overtime_hours = models.PositiveIntegerField(null=True)
    gross_salary = models.PositiveIntegerField(null=True)
