from django.contrib import admin
from .models import Instructor, Enrollment, Payment, Student, Course

admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Instructor)
admin.site.register(Payment)

