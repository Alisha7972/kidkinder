from django.shortcuts import render, redirect
from django.shortcuts import get_object_or_404
from .models import Student, BookingRequest, Teacher, BlogPost, Comment
from .forms import StudentForm, BookingRequestForm, TeacherForm, CommentForm, BlogPostForm
import os
import sqlite3
from django.shortcuts import render, redirect
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from .models import Team2


# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# DB_PATH = os.path.join(BASE_DIR, "mydb.sqlite3")

def home(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def blog(request):
    return render(request, 'blog.html')
def contact(request):
    return render(request, 'contact.html')
def gallery(request):
    return render(request, 'gallery.html')
def single(request):
    return render(request, 'single.html')
def team(request):
    return render(request, 'team.html')
def class1(request):
    return render(request, 'class.html')
def learnmore(request):
    return render(request, 'learnmore.html')

def students_add(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("students_list")
    else:
        form = StudentForm()
    return render(request, 'student_add.html', {"form":form}) 

def students_list(request):
    grades = [
        'Drawing Class' ,
        'Language Learning',
        'Basic Science',
    ]
    students_by_grade = {}
    for grade in grades:
        students_by_grade[grade] = Student.objects.filter(grade=grade)
    return render(request, "students_list.html", {"students_by_grade": students_by_grade})           


def book_now(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        class_name = request.POST.get("class_name")
# save to DB
        BookingRequest.objects.create(
            name=name,
            email=email,
            class_name=class_name
        )

        return redirect("booking_success")  

    return render(request, "book_now.html")


def booking_success(request):
    return render(request, 'booking_success.html')        

# Teachers

def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'team.html', {'teachers': teachers})

#Comment


def blog_page(request):
    blogs = BlogPost.objects.all().order_by('-created_at')
    comment_form = CommentForm()

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            blog_id = request.POST.get('blog_id')
            blog = BlogPost.objects.get(id=blog_id)
            new_comment = form.save(commit=False)
            new_comment.blog = blog
            new_comment.save()
            return redirect('blog_page')

    return render(request, 'single.html', {'blogs': blogs, 'comment_form': comment_form})


DB_PATH = os.path.join(settings.BASE_DIR, "mydb.sqlite3")

def get_connection():
    return sqlite3.connect(DB_PATH)


def team2_list(request):
    raw_members = Team2.objects.all().values_list('id', 'name', 'bio', 'image')
    members = []
    for m in raw_members:
        full_image_url = f"{settings.MEDIA_URL}{m[3]}" if m[3] else None
        members.append((m[0], m[1], m[2], full_image_url))
    return render(request, "team2/team2_list.html", {"members": members})



def team2_add(request):
    if request.method == "POST":
        name = request.POST.get("name")
        bio = request.POST.get("bio")
        image_file = request.FILES.get("image")

        image_path = None
        if image_file:
            fs = FileSystemStorage(location=os.path.join(settings.MEDIA_ROOT, "team2"))
            filename = fs.save(image_file.name, image_file)
            image_path = f"team2/{filename}"

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Team2 (name, bio, image) VALUES (?, ?, ?)", (name, bio, image_path))
        conn.commit()
        conn.close()
        return redirect("team2_list")

    return render(request, "team2/team2_add.html")


def team2_edit(request, member_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, bio, image FROM Team2 WHERE id=?", (member_id,))
    member = cursor.fetchone()

    if request.method == "POST":
        name = request.POST.get("name")
        bio = request.POST.get("bio")
        image_file = request.FILES.get("image")

        image_path = member[3]  # keep old image if not replaced
        if image_file:
            fs = FileSystemStorage(location=os.path.join(settings.MEDIA_ROOT, "team2"))
            filename = fs.save(image_file.name, image_file)
            image_path = f"team2/{filename}"

        cursor.execute("UPDATE Team2 SET name=?, bio=?, image=? WHERE id=?", (name, bio, image_path, member_id))
        conn.commit()
        conn.close()
        return redirect("team2_list")

    conn.close()
    return render(request, "team2/team2_edit.html", {"member": member})


def team2_delete(request, member_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Team2 WHERE id=?", (member_id,))
    conn.commit()
    conn.close()
    return redirect("team2_list")


from django.http import JsonResponse
import datetime

def get_time(request):
    now = datetime.datetime.now().strftime("%H:%M:%S")
    return JsonResponse({"time": now})


def home(request):
    return render(request, "index1.html")

# def get_connection():
#     return sqlite3.connect(DB_PATH)

# def team2_list(request):
#     conn = get_connection()
#     cursor = conn.cursor()
#     cursor.execute("SELECT * FROM Team2")
#     members = cursor.fetchall()
#     conn.close()
#     return render(request, "team2/team2_list.html", {"members": members})

# def team2_add(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         bio = request.POST.get("bio")
#         image = request.POST.get("image")
#         conn = get_connection()
#         cursor = conn.cursor()
#         cursor.execute("INSERT INTO Team2 (name, bio, image) VALUES (?,?,?)", (name, bio, image))
#         conn.commit()
#         conn.close()
#         return redirect("team2_list")
#     return render(request, "team2/team2_add.html")

# def team2_edit(request, member_id):
#     conn = get_connection()
#     cursor = conn.cursor()
#     cursor.execute("SELECT * FROM Team2 WHERE id=?", (member_id,))
#     member = cursor.fetchone()
#     if request.method == "POST":
#         name = request.POST.get("name")
#         bio = request.POST.get("bio")
#         image = request.POST.get("image")
#         cursor.execute("UPDATE Team2 SET name=?, bio=?, image=? WHERE id=?", (name, bio, image, member_id))
#         conn.commit()
#         conn.close()
#         return redirect("team2_list")
#     conn.close()
#     return render(request, "team2/team2_edit.html", {"member": member})

# def team2_delete(request, member_id):
    member = get_object_or_404(Team2, id=member_id)

    if request.method == "POST":
        # User confirmed deletion
        member.delete()
        return redirect('team2_list')

    # GET request → show confirmation page
    return render(request, 'team2/delete_confirmation.html', {'member': member})

# def team2_delete(request, member_id):
#     conn = get_connection()
#     cursor = conn.cursor()
#     cursor.execute("DELETE FROM Team2 WHERE id=?", (member_id,))
#     conn.commit()
#     conn.close()
#     return redirect("team2_list")















# def blog_detail(request, id):
#     blog = get_object_or_404(BlogPost, id=id)
#     comments = blog.comments.all().order_by('-created_at')

#     if request.method == "POST":
#         form = CommentForm(request.POST)
#         if form.is_valid():
#             new_comment = form.save(commit=False)
#             new_comment.blog = blog
#             new_comment.save()
#             return redirect('blog_detail', id=blog.id)
#     else:
#         form = CommentForm()

#     recent_posts = BlogPost.objects.exclude(id=blog.id).order_by('-created_at')[:3]

#     return render(request, 'blog_detail.html', {
#         'blog': blog,
#         'comments': comments,
#         'form': form,
#         'recent_posts': recent_posts
#     })
    

# def blog(request):
#     blogs = BlogPost.objects.all()
#     return render(request, 'blog.html', {'blogs': blogs})



# Create your views here.
