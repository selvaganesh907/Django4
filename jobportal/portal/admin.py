from django.contrib import admin

from .models import Employer,Candidate,JobApplication


admin.site.register(Employer)

admin.site.register(Candidate)

admin.site.register(JobApplication)
