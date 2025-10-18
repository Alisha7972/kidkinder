from django import forms
from .models import Student, BookingRequest, Teacher, BlogPost, Comment, Blog

class StudentForm(forms.ModelForm):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    GRADE_CHOICES = [
        ('Drawing Class', 'Drawing Class'),
        ('Language Learning', 'Language Learning'),
        ('Basic Science', 'Basic Science'),
    ]

    gender = forms.ChoiceField(choices=GENDER_CHOICES)
    grade = forms.ChoiceField(choices=GRADE_CHOICES)

    class Meta:
        model = Student
        exclude = ['addmission_date']   # hide admission_date from form


class BookingRequestForm(forms.ModelForm):
    class Meta:
        model = BookingRequest
        fields = ['name', 'email', 'class_name']

class TeacherForm(forms.ModelForm):
    # GENDER_CHOICES = [
    #     ('Male', 'Male'),
    #     ('Female', 'Female'),
    # ]        
    # gender = forms.ChoiceField(choices=GENDER_CHOICES)
    class Meta:
        model = Teacher
        fields = '__all__'

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name', 'email', 'website', 'message']

class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = '__all__'                

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        exclude = ['content']        