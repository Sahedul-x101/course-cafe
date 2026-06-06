from django.urls import path
from home.views import home,course,teacher,about,contact

urlpatterns = [
    path("", home, name='home'),
    path("course/", course, name='course'),
    path("teacher/", teacher, name="teacher"),
    path("")
]
