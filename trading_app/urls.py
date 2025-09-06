from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),

    # Blog Categories
    path("blog/", views.category_view, {"category_name": "Stocks"}, name="stocks"),  
    path("blog/mutual-funds/", views.category_view, {"category_name": "Mutual Funds"}, name="mutual"),
    path("blog/personal-finance/", views.category_view, {"category_name": "Personal Finance"}, name="personal_finance"),
    path("blog/futures-options/", views.category_view, {"category_name": "Futures & Options"}, name="futures_options"),

    # Blog detail page
    path("blog/<int:blog_id>/", views.blog_detail, name="blog_detail"),

    # Auth pages
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("forgot-password/", views.forgot_password_view, name="forgot_password"),

    # Partner Program (OTP flow)
    path("partner/", views.partner, name="partner"),  
    path("verify-otp/", views.verify_otp, name="verify_otp"),           
    path("partner_success/", views.partner_success, name="partner_success"), 
]
