from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)

class Project(models.Model):
    name = models.CharField(max_length=100)
    employees = models.ManyToManyField(Employee, related_name='projects')

class Task(models.Model):
    title = models.CharField(max_length=100)
    assigned_to = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='tasks')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    due_date = models.DateField()
    priority = models.CharField(max_length=10, choices=[('low','Low'), ('medium','Medium'), ('high','High')])
    status = models.CharField(max_length=15, choices=[('pending','Pending'), ('in-progress','In Progress'), ('completed','Completed')])
    assigned_date = models.DateTimeField(auto_now_add=True)
