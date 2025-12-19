from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.student_list, name="student_list"),
    path('students/<int:id>', views.student_detail, name="student_detail"),
    path('students/create', views.student_add, name="student_add"),
    path('students/update/<int:id>',views.student_update,name = "student_update"),
    path('students/delete/<int:id>',views.student_delete,name = "student_delete"),
    
    #path("external/courier/", views.external_courier_list, name="external_courier_list"),
    #path("external/courier/delete/<int:id>/", views.external_courier_delete, name="external_courier_delete"),
    #path("external/customer/", views.external_customer_list, name="external_customer_list"),
    #path("external/customer/delete/<int:id>/", views.external_customer_delete, name="external_customer_delete"),
    
]