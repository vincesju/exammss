from django.db import models

# Create your models here.

class StudentApx(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    year_level = models.CharField(max_length=10)
    date_registered = models.DateField(auto_now_add=True)