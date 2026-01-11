from django.db import models

class Table1(models.Model):
    id = models.BigAutoField(primary_key=True, null=False)
    FirstName = models.CharField(max_length=200)
    LastName = models.CharField(max_length=200)
    Address = models.CharField(max_length=200,null=True)
    Phone = models.IntegerField(null=True)
    Date_Joined = models.DateField(null=True)

    def __str__(self):
        return f"{self.FirstName} {self.LastName}"
