"""
URL configuration for Blog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from Blog import views

urlpatterns = [
    # static Urls
    path('admin/', admin.site.urls),
    path('profile/', views.profile),
    path('hobbies/', views.hobbies),
    path('education/', views.education),
    path('goals/', views.goals),

    # Dynamic URL
    path('Blogpage/<blogid>/', views.BlogData),
    path('Profilepage/<Std_Name>/', views.profile),

    path('intro/',views.my_intro),
    path('mypage/',views.Myone),

    # Home Page
    path('home/', views.std_data, name='home'),

    # Contact Page
    path('Contact/', views.contact, name='contact'),
    # Contact success page
    path('contact/success/', views.contact_success, name='contact_success'),

    # Registration Page
    path('register/', views.register, name='register'),
    # Registration success page
    path('register/success/', views.register_success, name='register_success'),

    # About Page
    path('about/', views.about, name='about'),

    # Services Page
    path('services/', views.services, name='services'),

    # Student list page
    path("students/", views.students_list, name="students_list"),

    # Student showing page
    path("students/<int:student_id>/",views.student_detail,name="student_detail"),

    # your existing paths
    path('dashboard/', views.dashboard, name='dashboard'),
]


