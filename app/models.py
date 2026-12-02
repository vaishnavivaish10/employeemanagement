from django.db import models

# Create your models here.

class Department(models.Model):

    name = models.CharField(max_length=30)

    def __str__(self):
    
            return self.name
    
    class Meta :
    
            verbose_name='Department'
    
            verbose_name_plural='Department'

class Designation(models.Model):

    name = models.CharField(max_length=30)

    department = models.ForeignKey('Department', on_delete=models.CASCADE)

    salary = models.IntegerField()

    employee_id = models.IntegerField()

    def __str__(self):
        
        return self.name

    class Meta:

          verbose_name='Designation'
          verbose_name_plural='Designation'
