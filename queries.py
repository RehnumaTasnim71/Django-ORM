# queries.py
import os
import django
from datetime import timedelta
from django.utils import timezone
from django.db.models import Count

# Django settings configure
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings') 
django.setup()

from myapp.models import Employee, Project, Task 

# 1. Tasks for a specific employee
employee = Employee.objects.first()  # id=1ও ব্যবহার করতে পারো
tasks = Task.objects.filter(assigned_to=employee)
print("Tasks for employee:", employee.name)
for t in tasks:
    print("-", t.title)

# 2. Employees for a specific project
project = Project.objects.first()
employees = project.employees.all()
print("\nEmployees for project:", project.name)
for e in employees:
    print("-", e.name)

# 3. Tasks due today
today = timezone.now().date()
tasks_today = Task.objects.filter(due_date=today)
print("\nTasks due today:")
for t in tasks_today:
    print("-", t.title)

# 4. Tasks with priority higher than low
tasks_high = Task.objects.filter(priority__in=['medium','high'])
print("\nHigh priority tasks:")
for t in tasks_high:
    print("-", t.title)

# 5. Number of tasks completed by specific employee
completed_count = Task.objects.filter(assigned_to=employee, status='completed').count()
print(f"\nTasks completed by {employee.name}:", completed_count)

# 6. Most recently assigned task
latest_task = Task.objects.latest('assigned_date')
print("\nMost recently assigned task:", latest_task.title)

# 7. Projects with no tasks
projects_no_tasks = Project.objects.filter(tasks__isnull=True)
print("\nProjects with no tasks:")
for p in projects_no_tasks:
    print("-", p.name)

# 8. Tasks overdue more than a week
week_ago = timezone.now().date() - timedelta(days=7)
overdue_tasks = Task.objects.filter(due_date__lt=week_ago, status__in=['pending','in-progress'])
print("\nOverdue tasks (>1 week):")
for t in overdue_tasks:
    print("-", t.title)

# 9. Total count of tasks per employee
task_count_per_employee = Employee.objects.annotate(task_count=Count('tasks'))
print("\nTotal tasks per employee:")
for e in task_count_per_employee:
    print(f"{e.name}: {e.task_count}")

# 10. Tasks either completed or in-progress
tasks_status = Task.objects.filter(status__in=['completed','in-progress'])
print("\nTasks completed or in-progress:")
for t in tasks_status:
    print("-", t.title)
