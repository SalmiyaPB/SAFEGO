from django.db import models
from django.contrib.auth.models import User
from datetime import date


# DRIVER MODEL
class Driver(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    license_number = models.CharField(max_length=50)

    def __str__(self):
        return self.user.username

# BUS MODEL
class Bus(models.Model):
    bus_number = models.CharField(max_length=20)
    capacity = models.PositiveIntegerField()
    driver = models.ForeignKey(Driver, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.bus_number

# ROUTE MODEL
class Route(models.Model):
    route_name = models.CharField(max_length=100)
    start_point = models.CharField(max_length=100)
    end_point = models.CharField(max_length=100)
    bus = models.OneToOneField(Bus, on_delete=models.CASCADE)

    def __str__(self):
        return self.route_name

# BUS STOP MODEL (New)
class BusStop(models.Model):
    name = models.CharField(max_length=100)
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='stops')
    arrival_time = models.TimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.route.route_name})"

# STUDENT MODEL
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    bus = models.ForeignKey(Bus, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name

# PARENT MODEL
class Parent(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} (Parent of {self.student.name})"

# ATTENDANCE MODEL
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField(default=date.today)
    pickup_time = models.TimeField(null=True, blank=True)
    drop_time = models.TimeField(null=True, blank=True)

    class Meta:
        unique_together = ('student', 'date')

    def __str__(self):
        return f"{self.student.name} - {self.date}"

# ANNOUNCEMENT MODEL
class Announcement(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
