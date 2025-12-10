from django.shortcuts import render, redirect, get_object_or_404
from .models import Project, Task
from .forms import CreateNewProject, CreateNewTask
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate

# Create your views here.
def index(request):
    return render(request, 'index.html')

def projects(request):
    projects = Project.objects.filter(user=request.user)
    return render(request, 'projects.html', {'projects': projects})

def project_details(request, id):
    project = get_object_or_404(Project, id=id)
    tasks = Task.objects.filter(project_id=id)
    return render(request, 'project_details.html', {'project': project, 'tasks':
        tasks})

def create_project(request):
    if request.method == "GET":
        return render(request, 'create_new_project.html', {'form': CreateNewProject})
    else:
        form = CreateNewProject(request.POST)
        new_project = form.save(commit=False)
        new_project.user = request.user
        print(new_project)
        new_project.save()
        return redirect('/projects/')
def create_task(request):
    if request.method == "GET":
        form = CreateNewTask(request.POST)
        form.fields['project'].queryset = Project.objects.filter(user=request.user)
        return render(request, 'create_new_task.html', {'form': form})
    else:
        form = CreateNewTask(request.POST)
        form.fields['project'].queryset = Project.objects.filter(user=request.user)
        if form.is_valid():
            
            Task.objects.create(name=form.cleaned_data['name'], description=form.cleaned_data['description'], project=form.cleaned_data['project'])
            return redirect(f"/projects/")
    
def signup(request):
    if request.method == "GET":
        return render(request, 'signup.html', {'template':UserCreationForm})
    else:
        if request.POST['password1'] == request.POST['password2']:
            try:
                user = User.objects.create_user(username=request.POST['username'], password=request.POST['password1'])
                user.save()
                login(request, user)
                return redirect('/projects/')
            except :
                return render(request, 'signup.html', {'template':UserCreationForm, 'error': 'The user already exists'})
        else:
            return render(request, 'signup.html', {'template':UserCreationForm, 'error': 'The passwords do not match'})
        
def signout(request):
    logout(request)
    return redirect('/home/')

def signin(request):
    if request.method=="GET":
        return render(request, 'login.html', {'form': AuthenticationForm})
    else:
        user = authenticate(username=request.POST['username'], password=request.POST['password'])
        if user is None:
            return render(request, 'login.html', {'form': AuthenticationForm, 'error':'User or password incorrect'})
        else:
            login(request, user)
            return redirect('/projects/')