from django.shortcuts import render, redirect, get_object_or_404
from django.core.files.uploadedfile import UploadedFile
from django.conf import settings
from django.core.mail import send_mail
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import ClientLogo, ServiceMetric
from .models import Testimonial
from .models import TeamMember

from .models import (
    Service,
    AIAgent,
    Lead,
    ChatMessage,
    Career,
    CareerApplication,
    ContactMessage,
    Industry,
    CaseStudy,
    Blog,
    WhyChooseUs,
    CompanyMetric,
    AboutPage
)

# ================= HOME & STATIC PAGES =================

# ================= HOME =================

def home(request):
    return render(request, "public/home.html", {
        "services": Service.objects.all()[:6],
        "industries": Industry.objects.filter(is_active=True)[:6],
        "case_studies": CaseStudy.objects.filter(is_active=True).select_related("industry").order_by("-id")[:3],
        "metrics": CompanyMetric.objects.filter(is_active=True),
        "client_logos": ClientLogo.objects.filter(is_active=True),
        "testimonials": Testimonial.objects.filter(is_active=True)[:3],
        "blog_posts": Blog.objects.filter(is_active=True).order_by("-created_at")[:3],
    })


def services(request):
    services = Service.objects.all()
    return render(request, "public/services.html", {"services": services})

def services_page(request):
    services = Service.objects.all()
    return render(request, "public/services.html", {
        "services": services
    })

def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug)

    # ✅ Dedicated Service Metrics
    metrics = ServiceMetric.objects.filter(
        service=service,
        is_active=True
    )

    # ✅ Related Case Studies
    related_cases = CaseStudy.objects.filter(
        is_active=True
    ).order_by("-id")[:3]

    # ✅ Testimonials Preview
    testimonials = Testimonial.objects.filter(is_active=True)[:3]

    # ✅ Client Logos
    client_logos = ClientLogo.objects.filter(is_active=True)

    # ✅ Industries CTA
    industries = Industry.objects.filter(is_active=True)[:3]

    return render(request, "public/service_detail.html", {
        "service": service,
        "metrics": metrics,
        "related_cases": related_cases,
        "testimonials": testimonials,
        "client_logos": client_logos,
        "industries": industries,
    })




def ai_agents_page(request):
    agents = AIAgent.objects.all()
    return render(request, "public/ai_agents.html", {
        "agents": agents
    })

def ai_agent_detail(request, slug):
    agent = get_object_or_404(AIAgent, slug=slug)
    return render(request, "public/ai_agent_detail.html", {
        "agent": agent
    })
# ================= AI AGENT DEMO =================

def ai_agent_demo(request, slug):
    agent = get_object_or_404(AIAgent, slug=slug)

    return render(request, "public/ai_agent_demo.html", {
        "agent": agent
    })


def about_page(request):
    about = AboutPage.objects.filter(is_active=True).first()
    metrics = CompanyMetric.objects.filter(is_active=True)
    team = TeamMember.objects.filter(is_active=True)
    testimonials = Testimonial.objects.filter(is_active=True)[:3]

    return render(request, "public/about.html", {
        "about": about,
        "metrics": metrics,
        "team": team,
        "testimonials": testimonials,
    })



import random


def contact_page(request):
    error = None

    if request.method == "POST":
        expected = request.session.pop("captcha_answer", None)
        answer = request.POST.get("captcha", "").strip()

        if request.POST.get("website") or expected is None or answer != str(expected):
            error = "Captcha answer is incorrect. Please try again."
        else:
            name = request.POST.get("name", "")
            email = request.POST.get("email", "")
            subject = request.POST.get("subject", "")
            message = request.POST.get("message", "")

            ContactMessage.objects.create(
                name=name, email=email, subject=subject, message=message
            )

            send_mail(
                f"New Contact Message from {name}",
                f"Name: {name}\nEmail: {email}\nSubject: {subject}\nMessage: {message}",
                settings.DEFAULT_FROM_EMAIL,
                ["info.twinsaitech@gmail.com"],
                fail_silently=True,
            )
            send_mail(
                "Thank You for Contacting TwinsAI Tech",
                f"Hi {name},\n\nThank you for contacting us.\nWe will get back to you shortly.\n\nRegards,\nTwinsAI Tech",
                settings.DEFAULT_FROM_EMAIL,
                [email],
                fail_silently=True,
            )

            messages.success(request, "Message sent successfully!")
            return redirect("contact_success")

    a, b = random.randint(2, 9), random.randint(2, 9)
    request.session["captcha_answer"] = a + b
    return render(request, "public/contact.html",
                  {"error": error, "a": a, "b": b, "old": request.POST})
# ================= CAREER =================

def career_page(request):
    careers = Career.objects.filter(is_active=True)
    return render(request, "public/career.html", {
        "careers": careers
    })

def career_detail(request, slug):
    career = get_object_or_404(Career, slug=slug)
    return render(request, "public/career_detail.html", {
        "career": career
    })

def career_apply(request, slug):
    career = get_object_or_404(Career, slug=slug)

    error = None

    if request.method == "POST":
        expected = request.session.pop("career_captcha", None)
        answer = request.POST.get("captcha", "").strip()

        if request.POST.get("website") or expected is None or answer != str(expected):
            error = "Captcha answer is incorrect. Please try again and select your resume again."

    if request.method == "POST" and not error:
        try:
            name = request.POST.get("name")
            email = request.POST.get("email")
            contact_number = request.POST.get("contact_number")
            linkedin_profile = request.POST.get("linkedin_profile")
            message = request.POST.get("message")
            resume = request.FILES.get("resume")

            CareerApplication.objects.create(
                career=career,
                name=name,
                email=email,
                contact_number=contact_number,
                linkedin_profile=linkedin_profile,
                resume=resume,
                message=message,
            )

            return redirect("career_apply_success", slug=career.slug)

        except Exception as e:
            print("Career Apply Error:", e)
            return HttpResponse("Something went wrong", status=500)

    a, b = random.randint(2, 9), random.randint(2, 9)
    request.session["career_captcha"] = a + b
    return render(request, "public/career_apply.html", {
        "career": career,
        "error": error,
        "a": a,
        "b": b,
        "old": request.POST,
    })
def career_apply_success(request, slug):
    career = get_object_or_404(Career, slug=slug)
    return render(request, "public/career_apply_success.html", {
        "career": career
    })
def career_list(request):
    careers = Career.objects.all()
    return render(request, "public/careers.html", {
        "careers": careers
    })


def contact_success(request):
    return render(request, "public/contact_success.html")

def industries_page(request):
    industries = Industry.objects.filter(is_active=True)

    return render(request, "public/industries.html", {
        "industries": industries
    })


def industry_detail(request, slug):
    industry = get_object_or_404(Industry, slug=slug, is_active=True)

    testimonials = Testimonial.objects.filter(is_active=True)[:3]
    client_logos = ClientLogo.objects.filter(is_active=True)

    return render(request, "public/industry_detail.html", {
        "industry": industry,
        "testimonials": testimonials,
        "client_logos": client_logos,
    })


def why_choose_us(request):
    features = WhyChooseUs.objects.filter(is_active=True)
    metrics = CompanyMetric.objects.filter(is_active=True)

    return render(request, "public/why_choose_us.html", {
        "features": features,
        "metrics": metrics,
    })
def case_studies(request):
    case_studies = CaseStudy.objects.all().order_by("-id")
    return render(request, "public/case_studies.html", {
        "case_studies": case_studies
    })
def case_study_detail(request, slug):
    case = get_object_or_404(CaseStudy, slug=slug)
    return render(request, "public/case_study_detail.html", {
        "case": case
    })

def privacy_policy(request):
    return render(request, "public/privacy_policy.html")

def terms(request):
    return render(request, "public/terms.html")

def cookie_policy(request):
    return render(request, "public/cookie_policy.html")

def security(request):
    return render(request, "public/security.html")

def blog_list(request):
    blogs = Blog.objects.filter(is_active=True).order_by("-created_at")
    return render(request, "public/blog_list.html", {
        "blogs": blogs
    })

def blog_detail(request, slug):
    blog = get_object_or_404(Blog, slug=slug)
    return render(request, "public/blog_detail.html", {
        "blog": blog
    })


# ================= SEO: SITEMAP & ROBOTS =================

def sitemap_xml(request):
    base = "https://www.twinsaitech.com"
    urls = [("/", "1.0"), ("/services/", "0.9"), ("/ai_agents/", "0.9"), ("/industries/", "0.8"),
            ("/case-studies/", "0.8"), ("/about/", "0.7"), ("/why-choose-us/", "0.7"),
            ("/careers/", "0.6"), ("/blog/", "0.7"), ("/contact/", "0.9")]
    urls += [(f"/services/{o.slug}/", "0.8") for o in Service.objects.exclude(slug__isnull=True).exclude(slug="")]
    urls += [(f"/ai_agents/{o.slug}/", "0.7") for o in AIAgent.objects.filter(is_active=True)]
    urls += [(f"/industries/{o.slug}/", "0.7") for o in Industry.objects.filter(is_active=True)]
    urls += [(f"/case-studies/{o.slug}/", "0.7") for o in CaseStudy.objects.filter(is_active=True)]
    urls += [(f"/blog/{o.slug}/", "0.6") for o in Blog.objects.filter(is_active=True)]
    body = "".join(f"<url><loc>{base}{p}</loc><priority>{pr}</priority></url>" for p, pr in urls)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + body + "</urlset>")
    return HttpResponse(xml, content_type="application/xml")


def robots_txt(request):
    lines = ["User-agent: *", "Allow: /", "Disallow: /admin/",
             "Disallow: /career/apply/", "", "Sitemap: https://www.twinsaitech.com/sitemap.xml"]
    return HttpResponse("\n".join(lines), content_type="text/plain")