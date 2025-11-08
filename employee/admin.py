from django.contrib import admin
from .models import * #import all models
# import employee model 
from employee.models import EmployeeDetail

# Register your models here.
admin.site.register(EmployeeDetail)	