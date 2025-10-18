from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import StudentModel

# ✅ Page render
def student_list(request):
    return render(request, "kidschool/student_list.html")

# ✅ JSON list
def student_list_json(request):
    students = StudentModel.objects.all().values("id", "name", "age", "grade", "email")
    return JsonResponse({"students": list(students)})

# ✅ Add student
@require_http_methods(["POST"])
def student_add_ajax(request):
    name = request.POST.get("name")
    age = request.POST.get("age")
    grade = request.POST.get("grade")
    email = request.POST.get("email")

    student = StudentModel.objects.create(name=name, age=age, grade=grade, email=email)
    return JsonResponse({"success": True, "id": student.id})

# ✅ Get single student
def student_get_ajax(request, id):
    student = get_object_or_404(StudentModel, id=id)
    return JsonResponse({
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "grade": student.grade,
        "email": student.email,
    })

# ✅ Update student
@require_http_methods(["POST"])
def student_update_ajax(request, id):
    student = get_object_or_404(StudentModel, id=id)
    student.name = request.POST.get("name")
    student.age = request.POST.get("age")
    student.grade = request.POST.get("grade")
    student.email = request.POST.get("email")
    student.save()
    return JsonResponse({"success": True})

# ✅ Delete student
@require_http_methods(["POST"])
def student_delete_ajax(request, id):
    student = get_object_or_404(StudentModel, id=id)
    student.delete()
    return JsonResponse({"success": True})
