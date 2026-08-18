
from django.urls import path, include
from . import views

urlpatterns = [
  path('dashboard/', views.dashboard, name='dashboard'),
  


    # Employee List
  path('employee', views.employee_list, name='employee_list'),

    # Add Employee
  path('add/', views.employee_create, name='employee_create'),

    # View Employee
  path('view/<int:pk>/', views.employee_detail, name='employee_detail'),

    # Edit Employee
  path('edit/<int:pk>/', views.employee_update, name='employee_update'),

    # Delete Employee
  path('delete/<int:pk>/', views.employee_delete, name='employee_delete'),

  path('departments/',views.department,name='departments'),


    # Department
    path(
        'departments/',
        views.department_list,
        name='department_list'
    ),

    path(
        'departments/add/',
        views.department_create,
        name='department_create'
    ),

    path(
        'departments/<int:pk>/',
        views.department_detail,
        name='department_detail'
    ),

    path(
        'departments/<int:pk>/edit/',
        views.department_update,
        name='department_update'
    ),

    path(
        'departments/<int:pk>/delete/',
        views.department_delete,
        name='department_delete'
    ),


]
