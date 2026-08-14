from django.urls import path

from . import views

urlpatterns = [
path('', views.home, name='home'),
path('def/', views.about, name='about'),
path('square/[int:num](int:num)/', views.square, name='square'),
path('sum/[int:a](int:a)/[int:b](int:b)/', views.sum, name='sum'),
path('dk/<int:number>/', views.evenodd, name='evenodd'),
path('student/', views.student, name='student'),
path('names/<str:name>/', views.names, name='names'),
path('current_time', views.current_time, name='current_time'),
path('check_age/<int:age>/', views.check_age, name='check_age'),
]
