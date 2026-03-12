from django.shortcuts import render
from django.http import JsonResponse

def student(request):
    students = [
        {'id':37, 
         'name':'Tharun', 
         'Designation':'btech cse', 
         'college':'GGU', 
         'age':22}
    ]
    return JsonResponse(students,safe=False)
