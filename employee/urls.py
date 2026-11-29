from django.urls import path
from .views import EmployeeView, Authenticatedview, Adminview

urlpatterns = [
    path('employee/<int:pk>/', EmployeeView.as_view()),
    path('employee/',EmployeeView.as_view()),
    path('authenticated/', Authenticatedview.as_view()),
    path('admin-only/', Adminview.as_view()),
]