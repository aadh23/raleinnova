from django.contrib import admin
from django.urls import path
from blue import views  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_view, name='home'),
    path('success/', views.success_view, name='success'),
    path('cars/', views.car_form_view, name='car_form'),
]


