from django.db import models
from django.utils.text import slugify 
from django.urls import reverse
from cloudinary.models import CloudinaryField


class Service(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    slug = models.SlugField(blank=True, null=True)
    

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('service_detail', args=[self.slug])


class AIAgent(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.TextField(blank=True)
    description = models.TextField()

    # 🔥 NEW FIELDS
    demo_video = models.FileField(upload_to="ai_agents/videos/", blank=True, null=True)
    dashboard_image = models.ImageField(upload_to="ai_agents/images/", blank=True, null=True)
    live_demo_url = models.URLField(blank=True, null=True)

    # Metrics
    accuracy = models.CharField(max_length=50, blank=True, null=True)
    response_time = models.CharField(max_length=50, blank=True, null=True)
    roi = models.CharField(max_length=50, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('ai_agent_detail', args=[self.slug])
    
class Career(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True) 
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title




class CareerApplication(models.Model):
    career = models.ForeignKey(Career, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()

    # 🔹 NEW FIELDS (NULL allowed for old data)
    contact_number = models.CharField(max_length=20, blank=True, null=True)
    linkedin_profile = models.URLField(blank=True, null=True)

    resume = models.FileField(upload_to='resumes/')
    message = models.TextField(blank=True, null=True)
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.career.title}"

class Lead(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class ChatMessage(models.Model):
    user_message = models.TextField()
    bot_reply = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_message
class ChatbotSetting(models.Model):
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return "Chatbot Settings"


class ChatbotReply(models.Model):
    intent = models.CharField(
        max_length=100,
        blank=True,
        default=""
    )

    keywords = models.TextField(
        blank=True,
        default="",
        help_text="Enter comma separated keywords (example: website price, cost, charges)"
    )

    reply = models.TextField()

    is_default = models.BooleanField(default=False)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.intent if self.intent else "No Intent"



class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True, null=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"
class Industry(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.TextField(blank=True)
    description = models.TextField()
    icon = models.CharField(max_length=50, blank=True, help_text="Emoji or icon class")
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('industry_detail', args=[self.slug])
    
class CaseStudy(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    industry = models.ForeignKey(Industry, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    problem = models.TextField()
    solution = models.TextField()
    results = models.TextField()
    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('case_study_detail', args=[self.slug])




class Blog(models.Model):
    title = models.CharField(max_length=250)
    slug = models.SlugField(unique=True, blank=True)
    short_description = models.TextField(blank=True)
    content = models.TextField()
    is_active = models.BooleanField(default=True)
    image = models.ImageField(upload_to="blog/", blank=True, null=True)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog_detail', args=[self.slug])
class WhyChooseUs(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, help_text="Example: 🏆 🤖 🔐")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title
class CompanyMetric(models.Model):
    number = models.CharField(max_length=50)
    label = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.number} - {self.label}"

class ClientLogo(models.Model):
    name = models.CharField(max_length=200)
    logo = CloudinaryField('image')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name

    
class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    company = models.CharField(max_length=150, blank=True)
    feedback = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.name} - {self.company}"
    

class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=150)
    bio = models.TextField(blank=True)
    image = models.ImageField(upload_to="team/")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name
    
class ServiceMetric(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name="metrics")
    number = models.CharField(max_length=50)
    label = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.service.title} - {self.label}"

class AboutPage(models.Model):
    hero_title = models.CharField(max_length=200)
    hero_subtitle = models.TextField(blank=True)

    company_description = models.TextField()

    mission = models.TextField(blank=True)
    vision = models.TextField(blank=True)

    founder_name = models.CharField(max_length=150, blank=True)
    founder_role = models.CharField(max_length=150, blank=True)
    founder_image = models.ImageField(upload_to="about/", blank=True, null=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return "About Page Content"