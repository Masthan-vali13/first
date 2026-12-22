from django.urls import path
from students.views import *
app_name = 'something'
urlpatterns = [
    path('stud_info/' ,stud_info, name='stud_info'),
    path('stud_home/' ,stud_home, name='stud_home'),
]