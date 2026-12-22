from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def stud_info(request):
    return HttpResponse ('Welcome to student management page')

def stud_home(request):
    return render (request, 'student.html')