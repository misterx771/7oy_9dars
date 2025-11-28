from django.db import models
from django.contrib.auth.models import User 


class User(models.Model):
    fullname = models.CharField(max_length=200)
    phone = models.CharField(max_length=50)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    profession = models.CharField(max_length=200)
    image = models.CharField(max_length=200)
    status_choice = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)

    def str(self):
        return self.fullname


class Category(models.Model):
    name = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)

    def str(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=200)
    teacher = models.ForeignKey(User, on_delete=models.CASCADE)
    price = models.BigIntegerField()
    cource_type = models.BigIntegerField()
    is_active = models.BooleanField(default=True)

    def str(self):
        return self.name


class Group(models.Model):
    name = models.CharField(max_length=200)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='group_teacher')
    start_date = models.DateField()
    end_date = models.DateField()
    room = models.CharField(max_length=200)
    class_time = models.TimeField()
    is_active = models.BooleanField(default=True)

    def str(self):
        return self.name


class Student(models.Model):
    fullname = models.CharField(max_length=200)
    image = models.CharField(max_length=200)
    year = models.SmallIntegerField()
    phone = models.CharField(max_length=50)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    gender = models.CharField(max_length=20)
    xp = models.BigIntegerField()
    level = models.SmallIntegerField()
    coin = models.BigIntegerField()
    is_active = models.BooleanField(default=True)

    def str(self):
        return self.fullname


class StudentGroup(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    def str(self):
        return f"{self.student} - {self.group}"


class LessonDay(models.Model):
    name = models.CharField(max_length=200)
    def str(self):
        return self.name


class Lesson(models.Model):
    name = models.CharField(max_length=200)
    time = models.TimeField()
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    video = models.BinaryField(null=True, blank=True)
    task_text = models.TextField(null=True, blank=True)
    task_file = models.BinaryField(null=True, blank=True)
    task_deadline = models.DateField(null=True, blank=True)
    task_created = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=50)
    lesson_days = models.ForeignKey(LessonDay, on_delete=models.CASCADE)

    def str(self):
        return self.name


class Attendance(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    count = models.BigIntegerField()
    time = models.DateField()
    
    def str(self):
        return f"{self.student} - {self.lesson}"


class Homework(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    file = models.BinaryField(null=True, blank=True)
    message = models.TextField(null=True, blank=True)
    answer = models.TextField(null=True, blank=True)
    time = models.DateField()
    ball = models.BigIntegerField()
    status = models.CharField(max_length=50)

    def str(self):
        return self.lesson
