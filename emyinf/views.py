from django.shortcuts import render,redirect,get_object_or_404 # type: ignore
from .models import *
from .forms import *
# from django.http import HttpResponse # type: ignore

# Create your views here.
# def compy(request):
#     return HttpResponse("welcome to company")
# -------------------------------------------------------------
# add_employee
def emply_add(request):

    form = EmployeeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("emp_list")
    
    return render(request,"add_empy.html",{'form':form})

# view_list
def emply_list(request):
    emps = employee.objects.all()
    return render(request,"empy_list.html",{'emps':emps})

# delete
def delete_emply(request,id):
    epy = get_object_or_404(employee,id=id)
    epy.delete()
    return redirect("emp_list")

#editing
def edit_emply(request,id):
    epy = get_object_or_404(employee,id=id)
    form = EmployeeForm(request.POST or None,instance = epy)
    if form.is_valid():
        form.save()
        return redirect("emp_list")
    
    return render(request,"add_empy.html",{'form':form,'epy':epy})

