from django.urls import path
from.import views

urlpatterns = [
    path('employee-list', views.employeeList, name='employee-list'),
    path('department-list', views.departmentList, name='department-list'),
    path('department-details/<str:pk>/', views.departmentDetails, name='department-details'),

    path('salary-list', views.salary_list, name='salary-list'),
    path('salary-detail/<int:pk>/', views.salary_details, name='salary-detail'),

    path('employee-record', views.EmployeeListAPIView.as_view(), name='employee-record'),
    path('employee-detail/<str:pk>', views.EmplyeeDetailsView.as_view(), name='employee-detail'),


]
