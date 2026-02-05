from django.urls import path
from . import views

urlpatterns = [
    path('buses/', views.bus_list, name='bus_list'),
    path('buses/delete/<int:id>/', views.delete_bus, name='delete_bus'),
    path('bus/add/', views.add_bus, name='add_bus'),
    path('bus/edit/<int:id>/', views.edit_bus, name='edit_bus'),
    path('attendance/', views.mark_attendance, name='mark_attendance'),
    path('route/add/', views.add_route, name='add_route'),
    path('route/edit/<int:id>/', views.edit_route, name='edit_route'),
    path('route/delete/<int:id>/', views.delete_route, name='delete_route'),
    path('bus-stop/add/', views.add_bus_stop, name='add_bus_stop'),
    path('bus-stop/edit/<int:id>/', views.edit_bus_stop, name='edit_bus_stop'),
    path('bus-stop/delete/<int:id>/', views.delete_bus_stop, name='delete_bus_stop'),
    path('student/add/', views.add_student, name='add_student'),
    path('student/edit/<int:id>/', views.edit_student, name='edit_student'),
    path('student/delete/<int:id>/', views.delete_student, name='delete_student'),
    path('parent/add/', views.add_parent, name='add_parent'),
    path('parent/edit/<int:id>/', views.edit_parent, name='edit_parent'),
    path('parent/delete/<int:id>/', views.delete_parent, name='delete_parent'),
]
