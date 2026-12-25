from django.urls import path
from . import views

urlpatterns = [

    # ================= HOME =================
    path('', views.home, name='home'),

    # ================= SEO =================
    path('sitemap.xml', views.sitemap_xml, name='sitemap'),
    path('robots.txt', views.robots_txt, name='robots'),

    # ================= SERVICES =================
    path('services/', views.services_page, name='services'),
    path('services/<slug:slug>/', views.service_detail, name='service_detail'),

    # ================= AI AGENTS =================
    path('ai_agents/', views.ai_agents_page, name='ai_agents'),
    path('ai_agents/<slug:slug>/', views.ai_agent_detail, name='ai_agent_detail'),
    path('ai_agents/<slug:slug>/demo/', views.ai_agent_demo, name='ai_agent_demo'),

    # ================= ABOUT / COMPANY =================
    path('about/', views.about_page, name='about'),
    path('why-choose-us/', views.why_choose_us, name='why_choose_us'),

    # ================= CAREERS =================
    path('careers/', views.career_list, name='careers'),
    path('careers/<slug:slug>/', views.career_detail, name='career_detail'),
    path('career/apply/<slug:slug>/', views.career_apply, name='career_apply'),
    path('career/apply/<slug:slug>/success/',
     views.career_apply_success,
     name='career_apply_success'),

    # ================= CONTACT =================
    path('contact/', views.contact_page, name='contact'),
    path('contact/success/', views.contact_success, name='contact_success'),

    # ================= INDUSTRIES =================
    path('industries/', views.industries_page, name='industries'),
    path('industries/<slug:slug>/', views.industry_detail, name='industry_detail'),

    # ================= CASE STUDIES =================
    path('case-studies/', views.case_studies, name='case_studies'),
    path('case-studies/<slug:slug>/', views.case_study_detail, name='case_study_detail'),

    # ================= BLOG =================
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),

    # ================= LEGAL =================
    path('privacy-policy/', views.privacy_policy, name='privacy_policy'),
    path('terms/', views.terms, name='terms'),
    path('cookie-policy/', views.cookie_policy, name='cookie_policy'),
    path('security/', views.security, name='security'),
]