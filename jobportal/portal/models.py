from django.db import models


class Employer(models.Model):

    company_name=models.CharField(max_length=100)
    email=models.EmailField()
    location=models.CharField(max_length=100)

    def __str__(self):
        return self.company_name



class Candidate(models.Model):

    name=models.CharField(max_length=100)
    email=models.EmailField()
    skills=models.CharField(max_length=200)

    def __str__(self):
        return self.name



class JobApplication(models.Model):

    candidate=models.ForeignKey(
        Candidate,
        on_delete=models.CASCADE
    )

    employer=models.ForeignKey(
        Employer,
        on_delete=models.CASCADE
    )

    job_title=models.CharField(max_length=100)
    status=models.CharField(
        max_length=50,
        default="Pending"
    )


    def __str__(self):
        return self.job_title