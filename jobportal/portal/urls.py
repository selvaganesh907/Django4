from django.urls import path

from . import views


urlpatterns=[

path('',views.home,name='home'),

path(
'employer/',
views.employer,
name='employer'
),

path(
'candidate/',
views.candidate,
name='candidate'
),

path(
'application/',
views.application,
name='application'
),

]