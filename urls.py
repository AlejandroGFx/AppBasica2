from django.urls import path
from . import views
urlpatterns = [
    path('home/', views.index, name="index"),
    path('projects/', views.projects, name="projects"),
    path('create_project/', views.create_project, name="create project"),
    path('create_task/', views.create_task, name="create task"),
    path('projects/<int:id>', views.project_details, name="project details"),
    path('signup/', views.signup, name="signup"),
    path('logout/', views.signout, name="signout"),
    path('login/', views.signin, name="signin"),
]
