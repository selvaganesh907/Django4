from django.shortcuts import render

from .models import *


def home(request):

    return render(request,'home.html')



def employer(request):

    data=Employer.objects.all()

    return render(
        request,
        'employer.html',
        {'employers':data}
    )



def candidate(request):

    data=Candidate.objects.all()

    return render(
        request,
        'candidate.html',
        {'candidates':data}
    )



def application(request):

    data=JobApplication.objects.all()

    return render(
        request,
        'application.html',
        {'applications':data}
    )