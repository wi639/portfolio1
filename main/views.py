from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Project, Skill, Contact

def home(request):
    featured_projects = Project.objects.filter(featured=True)[:3]
    skills = Skill.objects.all()
    context = {
        'featured_projects': featured_projects,
        'skills': skills,
    }
    return render(request, 'home.html', context)

def projects(request):
    all_projects = Project.objects.all()
    context = {
        'projects': all_projects,
    }
    return render(request, 'projects.html', context)

def skills(request):
    all_skills = Skill.objects.all()
    # Group skills by category
    frontend_skills = all_skills.filter(category='frontend')
    backend_skills = all_skills.filter(category='backend')
    database_skills = all_skills.filter(category='database')
    tools_skills = all_skills.filter(category='tools')
    
    context = {
        'all_skills': all_skills,
        'frontend_skills': frontend_skills,
        'backend_skills': backend_skills,
        'database_skills': database_skills,
        'tools_skills': tools_skills,
    }
    return render(request, 'skills.html', context)

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        messages.success(request, 'Thank you for your message! I will get back to you soon.')
        return redirect('contact')
    
    return render(request, 'contact.html')