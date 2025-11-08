from django.db import models 
# Create your models here.

# Create EmployeeDetail here.
class EmployeeDetail(models.Model):
	empfname=models.CharField(max_length=50, null=True)
	emplname=models.CharField(max_length=50, null=True)
	empemail=models.CharField(max_length=50, null=True)
	emppwd=models.CharField(max_length=50, null=True)
	empcode = models.CharField(max_length=50, null=True)
	empdept = models.CharField(max_length=100, null=True)
	designation = models.CharField(max_length=100, null=True)
	contact = models.CharField(max_length=15,  null=True)
	gender = models.CharField(max_length=50,  null=True)
	joiningdate = models.DateField(null=True)