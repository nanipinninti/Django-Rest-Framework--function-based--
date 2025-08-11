from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=50)
    student_id = models.CharField(max_length=15)
    branch = models.CharField(max_length=20)

    def __str__(self):
        return self.name
