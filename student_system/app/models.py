"""from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField(default=18)
    course = models.CharField(max_length=200)

    def __str__(self):
        return self.name"""



from django.db import models

class Student(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=200, default="Unknown")
    age = models.IntegerField(default=18)
    course = models.CharField(max_length=200, default="Not Assigned")

    def __str__(self):
        return self.name
