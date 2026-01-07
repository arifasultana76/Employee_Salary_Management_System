from django.contrib import admin
from django.urls import path
from myapp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('employeelist/', employeelist, name='employeelist'),
    path('addemployee/', addemployee, name='addemployee'),
    path('edit/<int:employee_id>/', editemployee, name='editemployee'),
    path('delete/<int:employee_id>/', deleteemployee, name='deleteemployee'),
]