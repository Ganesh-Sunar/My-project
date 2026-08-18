from django.shortcuts import render

# Create your views here.
def student_info(request):
    return render(request,'myapp/home.html')