from django.contrib import admin
from .models import Course, StudentReview, Application, Teacher

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'group_name', 'experience')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'teacher_name')

@admin.register(StudentReview)
class StudentReviewAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'success_story')

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'course', 'created_at')