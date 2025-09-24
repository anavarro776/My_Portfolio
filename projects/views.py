from django.shortcuts import render
from . import models 

# Create your views here.
def projects_view(request):
    projects_list=models.Project.objects.all()
    skills_list=models.Project.objects.all()
    context={
        "projects":projects_list,
        "skills":skills_list
    }
    
    return render(request, 'projects/projects.html', context)

