from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from .models import Student
def studentView(req):
    students= Student.objects.all()
    print(students)
    return JsonResponse(students)
