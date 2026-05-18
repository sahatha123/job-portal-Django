from django.urls import path
from . import views

urlpatterns = [

    path('', views.home),

    path('apply/', views.apply_job),

    path('job/<int:id>/', views.job_detail),

]