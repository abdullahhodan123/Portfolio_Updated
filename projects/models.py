from django.db import models


# ==========================
# Profile
# ==========================
class Profile(models.Model):
    name = models.CharField(max_length=150)
    title = models.CharField(max_length=200)
    short_bio = models.TextField()
    about = models.TextField()

    email = models.EmailField()
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=100)

    profile_image = models.ImageField(upload_to="profile/")
    resume = models.FileField(upload_to="resume/")

    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)

    def __str__(self):
        return self.name


# ==========================
# Hero Section
# ==========================
class Hero(models.Model):
    heading = models.CharField(max_length=200)
    sub_heading = models.CharField(max_length=300)
    button_text = models.CharField(max_length=100)
    button_url = models.URLField()
    background_image = models.ImageField(upload_to="hero/")

    def __str__(self):
        return self.heading


# ==========================
# Skill
# ==========================
class Skill(models.Model):

    CATEGORY = (
        ("Frontend", "Frontend"),
        ("Backend", "Backend"),
        ("Database", "Database"),
        ("DevOps", "DevOps"),
        ("Tools", "Tools"),
    )

    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to="skills/")
    percentage = models.PositiveIntegerField(default=80)
    category = models.CharField(max_length=20, choices=CATEGORY)

    def __str__(self):
        return self.name


# ==========================
# Experience
# ==========================
class Experience(models.Model):
    company = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    location = models.CharField(max_length=100)

    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    currently_working = models.BooleanField(default=False)

    description = models.TextField()

    company_logo = models.ImageField(upload_to="company/")

    def __str__(self):
        return self.company


# ==========================
# Education
# ==========================
class Education(models.Model):
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field = models.CharField(max_length=200)

    start_year = models.PositiveIntegerField()
    end_year = models.PositiveIntegerField()

    cgpa = models.CharField(max_length=20)

    description = models.TextField(blank=True)

    logo = models.ImageField(upload_to="education/")

    def __str__(self):
        return self.institution


# ==========================
# Technology
# ==========================
class Technology(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to="technology/", blank=True)

    def __str__(self):
        return self.name


# ==========================
# Project
# ==========================
class Project(models.Model):
    title = models.CharField(max_length=200)

    short_description = models.CharField(max_length=300)

    description = models.TextField()

    thumbnail = models.ImageField(upload_to="projects/thumbnail/")

    github_link = models.URLField(blank=True)

    live_link = models.URLField(blank=True)

    technologies = models.ManyToManyField(Technology)

    featured = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# ==========================
# Project Images
# ==========================
class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.ImageField(upload_to="projects/gallery/")

    def __str__(self):
        return self.project.title


# ==========================
# Service
# ==========================
class Service(models.Model):
    title = models.CharField(max_length=100)

    icon = models.ImageField(upload_to="services/")

    description = models.TextField()

    def __str__(self):
        return self.title


# ==========================
# Certificate
# ==========================
class Certificate(models.Model):
    title = models.CharField(max_length=200)

    organization = models.CharField(max_length=200)

    issue_date = models.DateField()

    image = models.ImageField(upload_to="certificate/")

    credential_url = models.URLField(blank=True)

    def __str__(self):
        return self.title


# ==========================
# Contact Message
# ==========================
class Contact(models.Model):
    name = models.CharField(max_length=100)

    email = models.EmailField()

    subject = models.CharField(max_length=200)

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name