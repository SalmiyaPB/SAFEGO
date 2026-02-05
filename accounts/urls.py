from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
     path('add-driver/', views.add_driver, name='add_driver'),
     path('edit-driver/<int:id>/', views.edit_driver, name='edit_driver'),
     path('delete-driver/<int:id>/', views.delete_driver, name='delete_driver'),

]
