from django import forms
from .models import Project
class CreateNewProject(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name']

class CreateNewTask(forms.Form):
    name = forms.CharField(label='Name:', max_length=200)
    description = forms.CharField(label='Description', widget=forms.Textarea, required=False)
    project = forms.ModelChoiceField(queryset=Project.objects.none())