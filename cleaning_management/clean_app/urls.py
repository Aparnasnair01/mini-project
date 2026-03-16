"""
URL configuration for cleaning_management project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from .import views

urlpatterns = [
    path('',views.index,name="index"),
    path('index/',views.index,name="index"),
    path('about/',views.about,name="about"),
    path('services/',views.services,name="services"),
    path("user_login/",views.user_login,name="user_login"),
    path("user_registration/",views.user_registration,name="user_registration"),
    path("login_action/",views.login_action,name="login_action"),
    path("user_action/",views.user_action,name="user_action"),

    #admin
    path('admin_home/', views.admin_home, name='admin_home'),
    path('worker_reg/', views.worker_reg, name='worker_reg'),
    path('worker_action/', views.worker_action, name='worker_action'),
    path('worker_list/', views.worker_list, name='worker_list'),
    path('delete_worker/', views.delete_worker, name='delete_worker'),
    path('package/', views.package, name='package'),
    path('add_package/', views.add_package, name='add_package'),
    path('list_package/', views.list_package, name='list_package'),
    path('delete_package/', views.delete_package, name='delete_package'),
    path('edit_package/', views.edit_package, name='edit_package'),
    path('update_package/', views.update_package, name='update_package'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),
    path('reply/', views.reply, name='reply'),
    path('bookings/', views.bookings, name='bookings'),
    path('assign_worker/', views.assign_worker, name='assign_worker'),
    path('completed_work/', views.completed_work, name='completed_work'),

   
    # worker 
    path('worker_home/',views.worker_home,name="worker_home"),
    path('worker_profile/',views.worker_profile,name="worker_profile"),
    path('w_profile/', views.w_profile, name='w_profile'),
    path('work_list/', views.work_list, name='work_list'),
    path('status/', views.status, name='status'),
    path('completed/', views.completed, name='completed'),



    #user
    path('user_logout',views.user_logout,name="user_logout"),
    path('user_home/',views.user_home,name="user_home"),
    path('user_list',views.user_list,name="user_list"),
    path('user_profile/',views.user_profile,name="user_profile"),
    path('profile/', views.profile, name='profile'),
    path('package_list/', views.package_list, name='package_list'),
    path('book_package/', views.book_package, name='book_package'),
    path('bookpackage_show/', views.bookpackage_show, name='bookpackage_show'),
    path('feedback_view/', views.feedback_view, name='feedback_view'),
    path('my_bookings/', views.my_bookings,name="my_bookings"),

  

   

    

]
