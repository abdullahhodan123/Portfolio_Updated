from django.urls import path
from . import views

app_name = "projects"

urlpatterns = [
    # Home Page
    path("", views.home, name="home"),

    # All Projects
    path("projects/", views.all_projects, name="all_projects"),

    # Project Details
    path("project/<int:pk>/", views.project_detail, name="project_detail"),
]