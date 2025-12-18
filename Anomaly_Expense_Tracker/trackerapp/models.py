from django.db import models

# Create your models here.
class expense(models.Model):
    date = models.DateTimeField(auto_now_add=True)
    amount = models.FloatField()
    category = models.CharField(max_length=100)
    description = models.TextField()