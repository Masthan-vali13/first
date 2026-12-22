from django.urls import path
from course.views import *
app_name = 'somethingsomething'
urlpatterns = [
    path('course/' ,course, name='course'),
    path('course_home/' ,course_home, name='course_home'),
]