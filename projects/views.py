from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import (
    Profile,
    Hero,
    Skill,
    Experience,
    Education,
    Project,
    Service,
    Certificate,
    Contact,
)


# ==========================
# Home
# ==========================
def home(request):

    # Contact Form
    if request.method == "POST":
        Contact.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            subject=request.POST.get("subject"),
            message=request.POST.get("message"),
        )

        messages.success(
            request,
            "Your message has been sent successfully!"
        )

        return redirect("projects:home")

    profile = Profile.objects.first()
    hero = Hero.objects.first()

    skills = Skill.objects.all().order_by("category", "name")

    experiences = Experience.objects.all().order_by("-start_date")

    educations = Education.objects.all().order_by("-end_year")

    services = Service.objects.all()

    certificates = Certificate.objects.all().order_by("-issue_date")

    featured_projects = (
        Project.objects.filter(featured=True)
        .prefetch_related("technologies", "images")
        .order_by("-created_at")
    )

    projects = (
        Project.objects.all()
        .prefetch_related("technologies", "images")
        .order_by("-created_at")
    )

    context = {
        "profile": profile,
        "hero": hero,
        "skills": skills,
        "experiences": experiences,
        "educations": educations,
        "services": services,
        "certificates": certificates,
        "featured_projects": featured_projects,
        "projects": projects,
    }

    return render(request, "index.html", context)


# ==========================
# All Projects
# ==========================
def all_projects(request):

    profile = Profile.objects.first()

    projects = (
        Project.objects.all()
        .prefetch_related("technologies", "images")
        .order_by("-created_at")
    )

    context = {
        "profile": profile,
        "projects": projects,
    }

    return render(request, "project_detail.html", context)


# ==========================
# Project Details
# ==========================
def project_detail(request, pk):

    profile = Profile.objects.first()

    project = get_object_or_404(
        Project.objects.prefetch_related(
            "technologies",
            "images"
        ),
        pk=pk
    )

    related_projects = (
        Project.objects.exclude(pk=pk)
        .prefetch_related("technologies")
        .order_by("-created_at")[:3]
    )

    context = {
        "profile": profile,
        "project": project,
        "related_projects": related_projects,
    }

    return render(
        request,
        "project_detail.html",
        context,
    )