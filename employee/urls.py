from django.urls import path
from .views import (
    RegisterAPIView,
    LoginAPIView,
    ChangePasswordAPIView,
    ProfileAPIView,

    FormCreateAPIView,
    FormListAPIView,
    FormDetailAPIView,

    EmployeeCreateAPIView,
    EmployeeListAPIView,
    EmployeeDetailAPIView,
    EmployeeUpdateAPIView,
    EmployeeDeleteAPIView,
)

urlpatterns = [

    # 🔐 AUTH
    path('auth/register/', RegisterAPIView.as_view()),
    path('auth/login/', LoginAPIView.as_view()),
    path('auth/change-password/', ChangePasswordAPIView.as_view()),
    path('auth/profile/', ProfileAPIView.as_view()),

    # 🧱 DYNAMIC FORMS
    path('forms/', FormListAPIView.as_view()),
    path('forms/create/', FormCreateAPIView.as_view()),
    path('forms/<int:form_id>/', FormDetailAPIView.as_view()),

    # 👨‍💼 EMPLOYEES
    path('employees/', EmployeeListAPIView.as_view()),
    path('employees/create/', EmployeeCreateAPIView.as_view()),
    path('employees/<int:pk>/', EmployeeDetailAPIView.as_view()),
    path('employees/<int:pk>/update/', EmployeeUpdateAPIView.as_view()),
    path('employees/<int:pk>/delete/', EmployeeDeleteAPIView.as_view()),
]
