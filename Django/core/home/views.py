from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home_view(request):
    text = "its my home page"
    name = ["avi", "sumit", "mradul", "harish"]
    return render(request, "index.html", context={
        "abcd": text,
        "names": name
    })
    # return HttpResponse("welcome to the home page")


def project(request):
    student = {
        "name": "Avi Khandelwal",
        "rollno": 123,
        "per": 78
    }
    name = ["avi", "sumit", "mradul", "harish"]

    return render(request, "project.html", context={
        "student": student,
        "names": name
    })

def about(request):
    return render(request,"about.html")