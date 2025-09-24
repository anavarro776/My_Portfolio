from django.shortcuts import render

# Create your views here.
def home_view (request):
    return render(request,'pages/home.html')

def projects_view(request):
    return render(request, 'pages/projects.html')

def contact_view(request):
    return render(request, 'pages/contact.html')