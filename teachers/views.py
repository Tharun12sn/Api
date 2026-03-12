from django.shortcuts import render
from django.http import JsonResponse

def teacher(request):
    teacher=[{
        'id':21,'name':'sasi','subject':'Cpp'
    }]
    return JsonResponse(teacher,safe=False)

