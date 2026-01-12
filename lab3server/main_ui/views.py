from django.shortcuts import render, get_object_or_404, render,redirect
from main.models import *
from main_ui import NetworkHelper
from .forms import StudentForm
from .NetworkHelper import NetworkHelper

#api = NetworkHelper(base_url="http://127.0.0.1:8001/", username = "admin", password = "12345")

def student_list(request):
    students = Student.objects.all().select_related('class_id')
    return render(request, "main_ui/student_list.html", {"students": students})

def student_detail(request,id):
    student = Student.objects.select_related('class_id').get(pk = id)
    return render(request,"main_ui/student_detail.html",{"student": student})

def student_add(request):
        if request.method == "POST":
            form = StudentForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect(student_list)
        else:
            form = StudentForm()
        return render(request, "main_ui/student_form.html", {"form": form, "mode": "create"})

def student_update(request, id):
    try:
        student = Student.objects.get(pk=id)

        if request.method == "POST":
            form = StudentForm(request.POST, instance=student)
            if form.is_valid():
                form.save()
                return redirect("student_detail", id=id)
        else:
            form = StudentForm(instance=student)

        return render(request, "main_ui/student_form.html", {"form": form})
    except Student.DoesNotExist:
        return redirect("student_list")

def student_delete(request,id):
    try:
        student = Student.objects.get(pk=id)
        if request.method == "POST":
            student.delete()
            return redirect("student_list")
        return render(request,"main_ui/student_delete.html",{"student": student})


    except Student.DoesNotExist:
        return redirect("student_list")

"""
def external_courier_list(request):
    status, data = api.get("couriers")
    return render(request, "main_ui/external_courier_list.html", {"couriers": data})

def external_courier_delete(request, id):
    if request.method == "POST":
        api.delete("couriers", id)
        return redirect("external_courier_list")

def external_customer_list(request):
    status, data = api.get("customers")
    return render(request, "main_ui/external_customer_list.html", {"customers": data})

def external_customer_delete(request, id):
    if request.method == "POST":
        api.delete("customers", id)
        return redirect("external_customer_list")
"""