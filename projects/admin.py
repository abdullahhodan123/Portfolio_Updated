from django.contrib import admin
from .models import (
    Profile,
    Hero,
    Skill,
    Experience,
    Education,
    Technology,
    Project,
    ProjectImage,
    Service,
    Certificate,
    Contact,
)


# ==========================
# Profile
# ==========================
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "title", "email", "phone")
    search_fields = ("name", "email")


# ==========================
# Hero
# ==========================
@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
    list_display = ("heading", "button_text")


# ==========================
# Skill
# ==========================
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "percentage")
    list_filter = ("category",)
    search_fields = ("name",)


# ==========================
# Experience
# ==========================
@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = (
        "company",
        "position",
        "location",
        "start_date",
        "end_date",
        "currently_working",
    )
    list_filter = ("currently_working",)
    search_fields = ("company", "position")


# ==========================
# Education
# ==========================
@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = (
        "institution",
        "degree",
        "field",
        "start_year",
        "end_year",
        "cgpa",
    )
    search_fields = ("institution", "degree")


# ==========================
# Technology
# ==========================
@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


# ==========================
# Project Image Inline
# ==========================
class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1


# ==========================
# Project
# ==========================
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "featured",
        "created_at",
    )

    list_filter = ("featured",)

    search_fields = ("title",)

    filter_horizontal = ("technologies",)

    inlines = [ProjectImageInline]


# ==========================
# Service
# ==========================
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title",)
    search_fields = ("title",)


# ==========================
# Certificate
# ==========================
@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "organization",
        "issue_date",
    )

    search_fields = (
        "title",
        "organization",
    )


# ==========================
# Contact
# ==========================
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "email",
        "subject",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "subject",
    )

    readonly_fields = ("created_at",)

    ordering = ("-created_at",)