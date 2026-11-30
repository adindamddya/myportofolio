from django.urls import path

from main import api_views

app_name = "api"

urlpatterns = [
    path("projects/", api_views.project_list, name="project-list"),
    path("projects/<uuid:project_id>/", api_views.project_detail, name="project-detail"),
    path("projects/<uuid:project_id>/star/", api_views.project_star, name="project-star"),
    path("educations/", api_views.education_list, name="education-list"),
    path("educations/<str:project_id>/", api_views.education_detail, name="education-detail"),
    path("educations/<str:project_id>/star/", api_views.education_star, name="education-star"),
    path("auth/login/", api_views.api_login, name="auth-login"),
    path("auth/logout/", api_views.api_logout, name="auth-logout"),
    path("auth/register/", api_views.api_register, name="auth-register"),
]
