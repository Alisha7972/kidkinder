from django.urls import path
from . import admin_views

urlpatterns = [
    path("students/", admin_views.student_list, name="student_list"),                  # Page
    path("students/json/", admin_views.student_list_json, name="student_list_json"),   # JSON
    path("students/add/", admin_views.student_add_ajax, name="student_add_ajax"),      # Add
    path("students/<int:id>/", admin_views.student_get_ajax, name="student_get_ajax"), # Get 1
    path("students/update/<int:id>/", admin_views.student_update_ajax, name="student_update_ajax"), # Update
    path("students/delete/<int:id>/", admin_views.student_delete_ajax, name="student_delete_ajax"), # Delete
]
