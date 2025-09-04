from django.db import models

class Student(models.Model):
    student_id = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    first_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    date_of_birth = models.DateField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Course(models.Model):
    course_id = models.CharField(max_length=30)
    course_name = models.CharField(max_length=100)
    description = models.TextField()
    units = models.IntegerField()
    department = models.CharField(max_length=50)

class Enrollment(models.Model):
    enrollment_id = models.CharField(max_length=30)
    student_id = models.CharField(max_length=30)
    course_id = models.CharField(max_length=30)
    enrollment_date = models.DateField()
    status = models.CharField(max_length=20)

class Instructor(models.Model):
    instructor_id = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    first_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=50)

class Payment(models.Model):
    payment_id = models.CharField(max_length=30)
    student_id = models.CharField(max_length=30)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=20)


    def __str__(self):
        return f"{self.first_name} {self.last_name}"
# Create your models here.
