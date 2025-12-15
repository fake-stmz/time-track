from django.db import models

class TimeEntries(models.Model):
    description = models.TextField()
    duration = models.IntegerField()