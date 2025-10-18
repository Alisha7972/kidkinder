from django.urls import path 
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('blog/', views.blog, name='blog'),
    path('blogs/', views.blog_page, name='blog_page'),
    path('gallery/', views.gallery, name='gallery'),
    path('single/', views.single, name='single'),
    path('team/', views.teacher_list, name='team'),
    path('team/', views.team, name='team'),
    path('class/', views.class1, name='class1'),
    path('students_add/', views.students_add, name='students_add'),
    path('students_list/', views.students_list, name='students_list'),
    path('book_now', views.book_now, name='book_now'),
    path('booking_success', views.booking_success, name='booking_success'), 
    path('learnmore/', views.learnmore, name='learnmore'),
    path("get-time/", views.get_time, name="get_time"),
    # path("", views.home, name="home")
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
