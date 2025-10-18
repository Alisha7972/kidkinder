from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('team2/list/', views.team2_list, name='team2_list'),
    path('team2/add/', views.team2_add, name='team2_add'),
    path('team2/edit/<int:member_id>/', views.team2_edit, name='team2_edit'),
    path('team2/delete/<int:member_id>/', views.team2_delete, name='team2_delete'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)