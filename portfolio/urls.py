from django.urls import path
from .views import about, projects, project_detail, plans

urlpatterns = [
    path('', about, name='about'),
    path('projects/', projects, name='projects'),
    path('projects/<slug:slug>/', project_detail, name='project_detail'),
    path('plans/', plans, name='plans'),
]
