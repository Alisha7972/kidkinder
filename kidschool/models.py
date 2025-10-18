from django.db import models
from django.contrib.auth.models import User
# from autoslug import AutoSlugField

class Student(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    gender = models.CharField(max_length=20)
    grade = models.CharField(max_length=50)
    ID_number = models.CharField(max_length=20, unique=True)
    addmission_date = models.DateField(auto_now_add=True)
    # student_slug = AutoSlugField(populate_name='name', unique=True, null=True, default=None)
    def __str__(self):
        return f"{self.name} - {self.ID_number}"

# BookingRequest
class BookingRequest(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    class_name = models.CharField(max_length=100)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.class_name}"


# for Teachers
class Teacher(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    # subject = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)
    # image = models.ImageField(upload_to='teachers/', blank=True, null=True, default='teachers/default.jpg')
    facebook = models.URLField(blank=True, null=True)
    twitter = models.URLField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

# for BlogPost
class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='blogs/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.CharField(max_length=100, default='Admin')

    def __str__(self):
        return self.title

# for Comments
class Comment(models.Model):
    blog = models.ForeignKey(BlogPost, related_name="comments", on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    website = models.URLField(blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.name}"

class Blog(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image_name = models.CharField(max_length=100)  

    def __str__(self):
        return self.title


class Team2(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="Media/team2/", blank=True, null=True)

    class Meta:
        db_table = "Team2"

    def __str__(self):
        return self.name
    


class StudentModel(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    grade = models.CharField(max_length=10)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name  
# Create your models here.
