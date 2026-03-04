from django.db import models

# Create your models here.
class Tasks(models.Model):
    task_name = models.CharField(max_length = 120)
    task_time = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return self.task_name
        