from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.index, name='home'),

    path('parcels/', views.parcels, name='parcels'),
    path('add/', views.add_parcel, name='add'),
    path('tracking/', views.tracking, name='tracking'),

    path('edit/<int:pk>/', views.edit_parcel, name='edit'),
    path('delete/<int:pk>/', views.delete_parcel, name='delete'),

    path('analytics/', views.analytics, name='analytics'),
]