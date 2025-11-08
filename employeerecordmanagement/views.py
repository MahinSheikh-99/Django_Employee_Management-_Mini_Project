from django.shortcuts import render
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.contrib.auth import login,authenticate

# import employee model 
from employee.models import EmployeeDetail

### EMPLOYEE PAGES START ###

# EMPLOYEE INDEX PAGE
def index (request):
    return render (request, 'index.html')  

# EMPLOYEE SIGNUP PAGE
def sign_up(request):
    return render (request, 'signup.html')

def sign_up_submit(request):
    error = ""
    if request.method == "POST":
        fname = request.POST["empfname"]
        lname = request.POST["emplname"]
        ecode = request.POST["empecode"]
        email = request.POST["empemail"]
        pwd = request.POST["emppwd"]

        try:
            response=EmployeeDetail.objects.create(empfname=fname,emplname=lname,empcode=ecode,empemail=email,emppwd=pwd)
            # response.save()
            error = "no"
        except EmployeeDetail.DoesNotExist:
            error = "yes"
    
    return render (request, 'emp_login.html',locals())   

# EMPLOYEE LOGIN PAGE
def login (request):
    return render (request, 'emp_login.html') 

def home(request):
    e=request.POST["email"]
    p=request.POST["pwd"]
    empdata = EmployeeDetail.objects.get(empemail=e,emppwd=p)
    data = {
        'empdata':empdata
    }
    
    return render(request,'emp_home.html',data)

def emp_profile(request,email):
    response=EmployeeDetail.objects.get(empemail=email)
    data = {
        'empdata':response
    }
    return render(request,'profile.html',data)

def showall(request):
	empdata=EmployeeDetail.objects.all()
	data={
		'empdata':empdata
	}
	return render(request,'showall.html',data)

def update_profile(request):
	empemail=request.POST["empemail"]
	empdata=EmployeeDetail.objects.get(empemail=empemail)

	empdata.empfname=request.POST["empfname"]
	empdata.emplname=request.POST["emplname"]
	empdata.empdept=request.POST["empdept"]
	empdata.designation=request.POST["empdesig"]
    # empdata.empdept=request.POST["empdept"]

	empdata.save()

	return HttpResponseRedirect ('/showall/')
### EMPLOYEE PAGES END ###
    
### ADMIN PAGES START ###

# ADMIN LOGIN PAGE
def admin_login (request):
    return render (request, 'admin_login.html') 

### ADMIN PAGES END ###