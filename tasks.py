from django.db import models
from projects.models import Project
from django.contrib.auth.models import User

class Task(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=100)

    description = models.TextField()

    assigned_to = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    status = models.CharField(
        max_length=20,
        default="Pending"
    )