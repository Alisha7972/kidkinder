from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from django.shortcuts import redirect
from .models import Student, BookingRequest, Teacher, Comment, BlogPost, Blog, Team2

@admin.register(Team2)
class Team2Admin(admin.ModelAdmin):
    list_display = ("name", "open_crud_page")

    # ✅ Redirect the main admin page for Team2 to your custom list
    def changelist_view(self, request, extra_context=None):
        return redirect(reverse("team2_list"))

    # ✅ Hide Django's default add/edit/delete pages
    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    # ✅ Add clickable link per row (optional, just for convenience)
    def open_crud_page(self, obj):
        url = reverse("team2_list")  # Your custom URL name
        return format_html(f'<a href="{url}">🔗 Open Team2 CRUD</a>')

    open_crud_page.short_description = "Custom CRUD"

# Register other models normally
admin.site.register(Student)
admin.site.register(BookingRequest)
admin.site.register(Teacher)
admin.site.register(Comment)
admin.site.register(BlogPost)
admin.site.register(Blog)
