from django.shortcuts import render, get_object_or_404
from .models import Skill, Project, Plan

DEFAULT_TECH_STACK = [
    {'name': 'Python',     'icon': 'fab fa-python'},
    {'name': 'Django',     'icon': 'fas fa-globe'},
    {'name': 'PostgreSQL', 'icon': 'fas fa-database'},
    {'name': 'Git',        'icon': 'fab fa-git-alt'},
    {'name': 'Linux',      'icon': 'fab fa-linux'},
    {'name': 'Docker',     'icon': 'fab fa-docker'},
    {'name': 'REST API',   'icon': 'fas fa-plug'},
    {'name': 'HTML/CSS',   'icon': 'fab fa-html5'},
    {'name': 'JavaScript', 'icon': 'fab fa-js'},
    {'name': 'Redis',      'icon': 'fas fa-server'},
    {'name': 'Celery',     'icon': 'fas fa-cogs'},
    {'name': 'Nginx',      'icon': 'fas fa-network-wired'},
]

DEFAULT_SKILLS = [
    {'name': 'Python',       'level': 85},
    {'name': 'Django / DRF', 'level': 80},
    {'name': 'PostgreSQL',   'level': 75},
    {'name': 'Git & GitHub', 'level': 80},
    {'name': 'Linux / Bash', 'level': 65},
    {'name': 'Docker',       'level': 55},
]


def about(request):
    skills = Skill.objects.all()
    context = {
        'skills': skills,
        'default_stack': DEFAULT_TECH_STACK,
        'default_skills': DEFAULT_SKILLS,
        'projects_count': Project.objects.count() or '10+',
    }
    return render(request, 'portfolio/about.html', context)


def projects(request):
    all_projects = Project.objects.all()
    context = {
        'projects': all_projects,
    }
    return render(request, 'portfolio/projects.html', context)


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    related = Project.objects.exclude(slug=slug)[:3]
    context = {
        'project': project,
        'related': related,
    }
    return render(request, 'portfolio/project_detail.html', context)


def plans(request):
    all_plans = Plan.objects.all()
    done = all_plans.filter(status='done')
    in_progress = all_plans.filter(status='in_progress')
    todo = all_plans.filter(status='todo')
    total = all_plans.count()
    done_count = done.count()
    progress_pct = int((done_count / total * 100) if total else 0)
    context = {
        'done': done,
        'in_progress': in_progress,
        'todo': todo,
        'total': total,
        'done_count': done_count,
        'progress_pct': progress_pct,
    }
    return render(request, 'portfolio/plans.html', context)
