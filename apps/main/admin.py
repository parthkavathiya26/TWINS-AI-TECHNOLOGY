from django.contrib import admin
from .models import (
    Service,
    AIAgent,
    Lead,
    ChatMessage,
    Career,
    CareerApplication,
    ChatbotReply,
    ChatbotSetting,
    ContactMessage,
    Industry,
    Blog,
    TeamMember,
    CaseStudy,
    AboutPage
)
from .models import WhyChooseUs, CompanyMetric
from .models import ClientLogo
from .models import Testimonial
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    search_fields = ('title',)

@admin.register(AIAgent)
class AIAgentAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    list_display = ("name",)
    
def ai_agent_demo(request, slug):
    agent = get_object_or_404(AIAgent, slug=slug)
    return render(request, "public/ai_agent_demo.html", {
        "agent": agent
    })


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'created_at')
    search_fields = ('name', 'email')
    list_filter = ('created_at',)

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('id',)

@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active")
    prepopulated_fields = {"slug": ("title",)}

@admin.register(CareerApplication)
class CareerApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'career', 'name', 'email',
        'contact_number', 'linkedin_profile',
        'applied_at', 'resume'
    )
    search_fields = ('name', 'email', 'career__title')
    list_filter = ('career', 'applied_at')

@admin.register(ChatbotReply)
class ChatbotReplyAdmin(admin.ModelAdmin):
    list_display = ("intent", "active", "is_default")
    list_filter = ("active", "is_default")
    search_fields = ("intent", "keywords")


@admin.register(ChatbotSetting)
class ChatbotSettingAdmin(admin.ModelAdmin):
    list_display = ("is_active",)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "message", "created_at")
    search_fields = ("name", "email")
    list_filter = ("created_at",)

@admin.register(Industry)
class IndustryAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active")
    list_filter = ("is_active",)
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title",)
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "created_at")
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ("is_published",)
    search_fields = ("title",)

@admin.register(WhyChooseUs)
class WhyChooseUsAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active")
    list_editable = ("order", "is_active")
    ordering = ("order",)

@admin.register(CompanyMetric)
class CompanyMetricAdmin(admin.ModelAdmin):
    list_display = ("number", "label", "order", "is_active")
    list_editable = ("order", "is_active")


@admin.register(ClientLogo)
class ClientLogoAdmin(admin.ModelAdmin):
    list_display = ("name", "order", "is_active")
    list_editable = ("order", "is_active")
    ordering = ("order",)

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "order", "is_active")
    list_editable = ("order", "is_active")

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "order", "is_active")
    list_editable = ("order", "is_active")

@admin.register(CaseStudy)
class CaseStudyAdmin(admin.ModelAdmin):
    list_display = ("title", "industry", "service")
    prepopulated_fields = {"slug": ("title",)}

 

@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    list_display = ("hero_title", "is_active")
