from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router =  DefaultRouter()
router.register('employees', views.EmployeeViewSet, basename='employee')



urlpatterns = [
    path('students/', views.StudentView, name='student_view'),
    path('students/<int:pk>/', views.StudentDetailView, name='student_detail_view'),

    # path('employees/', views.EmployeeView.as_view()),
    # path('employees/<int:pk>/', views.EmployeeDetailView.as_view()),

    path('', include(router.urls)),

    path('blogs/', views.BlogsView.as_view()),
    path('comments/', views.CommentsView.as_view()),

    path('blogs/<int:pk>/', views.BlogsDetailView.as_view()),
    path('comments/<int:pk>/', views.CommentsDetailView.as_view()),
]
