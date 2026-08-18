from . import views
from django.urls import path
urlpatterns = [
    path('students/',views.student_info , name = "student_info")
]
