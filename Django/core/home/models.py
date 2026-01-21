from django.db import models

# Create your models here.
class Student(models.Model):
  roll=models.IntegerField()
  name=models.CharField(max_length=100)
  per=models.FloatField()
  dob=models.DateField(null=True,blank=True)

  def __str__(self):
    return f"{self.roll} {self.name} {self.per}"