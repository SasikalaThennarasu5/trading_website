import random
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import PartnerLeadForm
from .models import PartnerLead

# 🔹 Global blogs data
blogs = [
    {
        "id": 1,
        "title": "Top Performing EV Stocks",
        "read_time": "5 Mins Read",
        "date": "20 May 2025",
        "image": "trading_app/images/blog-ev.jfif",
        "content": """
            <p>Electric Vehicle (EV) stocks are gaining momentum in India due to
            government incentives, consumer adoption, and increased investment
            in green energy.</p>
            <p>Here are the top 5 EV sector stocks to watch out for in 2025...</p>
        """
    },
    {
        "id": 2,
        "title": "Top Rare Earth Stock",
        "read_time": "4 Mins Read",
        "date": "05 May 2025",
        "image": "trading_app/images/blog-rareearth.jpg",
        "content": """
            <p>Rare Earth elements are critical for renewable energy and
            electronics manufacturing. Indian markets are seeing strong growth
            in this sector.</p>
            <p>Here are some companies leading the charge...</p>
        """
    },
    {
        "id": 3,
        "title": "Blue Chip Stock in May 2025",
        "read_time": "5 Mins Read",
        "date": "20 May 2025",
        "image": "trading_app/images/blog-bluechip.jpg",
        "content": """
            <p>Blue Chip stocks are considered safe long-term investments.
            This month, the following 10 companies have been identified as top
            performers for July 2025...</p>
        """
    }
]

blogs_data = {
    "Stocks": [
        {"id": 1, "title": "Top Performing EV Stocks", "image": "trading_app/images/stock1.png", "read_time": "5 Mins Read", "date": "20 May 2025"},
        {"id": 2, "title": "Top Rare Earth Stock", "image": "trading_app/images/stock2.png", "read_time": "4 Mins Read", "date": "05 May 2025"},
        {"id": 3, "title": "Blue Chip Stock in May 2025", "image": "trading_app/images/stock3.png", "read_time": "5 Mins Read", "date": "20 May 2025"},
    ],
    "Mutual Funds": [
        {"id": 4, "title": "5 Years SIP Trend", "image": "trading_app/images/mutual1.png", "read_time": "5 Mins Read", "date": "20 May 2025"},
        {"id": 5, "title": "Nifty Beens V/S Nifty Index", "image": "trading_app/images/mutual2.png", "read_time": "4 Mins Read", "date": "05 Apr 2025"},
        {"id": 6, "title": "Benefits of Investing TREPS", "image": "trading_app/images/mutual3.png", "read_time": "2 Mins Read", "date": "20 Jun 2025"},
    ],
    "Personal Finance": [
        {"id": 7, "title": "Best Tax Saving Tips", "image": "trading_app/images/finance1.png", "read_time": "6 Mins Read", "date": "10 Apr 2025"},
        {"id": 8, "title": "Managing Debt Smartly", "image": "trading_app/images/finance2.png", "read_time": "4 Mins Read", "date": "15 Apr 2025"},
        {"id": 9, "title": "Managing Debt Smartly", "image": "trading_app/images/finance3.png", "read_time": "4 Mins Read", "date": "15 Apr 2025"}
    ],
    "Futures & Options": [
        {"id": 10, "title": "Understanding Options Trading", "image": "trading_app/images/stock1.png", "read_time": "7 Mins Read", "date": "01 May 2025"},
        {"id": 11, "title": "Futures Market Trends 2025", "image": "trading_app/images/stock2.png", "read_time": "5 Mins Read", "date": "18 May 2025"},
        {"id": 12, "title": "Managing Debt Smartly", "image": "trading_app/images/stock3.png", "read_time": "4 Mins Read", "date": "15 Apr 2025"}
    ],
}

# 🔹 Views
def home(request):
    return render(request, "trading_app/home.html")

def about(request):
    return render(request, "trading_app/about.html")

def category_view(request, category_name):
    blogs = blogs_data.get(category_name, [])
    return render(request, "trading_app/blog_category.html", {
        "blogs": blogs,
        "category_name": category_name
    })

def blog_detail(request, blog_id):
    blog = None
    for category, items in blogs_data.items():
        for b in items:
            if b["id"] == blog_id:
                blog = b
                break
    return render(request, "trading_app/blog_detail.html", {"blog": blog})

# Auth Pages
def login_view(request):
    return render(request, "trading_app/login.html")

def register_view(request):
    return render(request, "trading_app/register.html")

def forgot_password_view(request):
    return render(request, "trading_app/forgot_password.html")

# Partner Pages
def partner(request):
    return render(request, "trading_app/partner.html")

def partner_register(request):
    if request.method == "POST":
        form = PartnerLeadForm(request.POST)
        if form.is_valid():
            lead = form.save(commit=False)

            # Generate OTP
            otp = str(random.randint(100000, 999999))
            lead.otp = otp
            lead.save()

            # (Here you can integrate SMS/Email API to send OTP)
            print("Generated OTP:", otp)  # For testing in console

            request.session['lead_id'] = lead.id
            messages.success(request, "OTP sent successfully!")
            return redirect("verify_otp")

    else:
        form = PartnerLeadForm()

    return render(request, "trading_app/partner_register.html", {"form": form})

def verify_otp(request):
    if request.method == "POST":
        otp_entered = request.POST.get("otp")  
        lead_id = request.session.get("lead_id")

        if lead_id:
            lead = PartnerLead.objects.get(id=lead_id)
            if lead.otp == otp_entered:
                lead.is_verified = True
                lead.save()
                messages.success(request, "OTP Verified Successfully!")
                return redirect("partner_success")
            else:
                messages.error(request, "Invalid OTP. Try again.")

    return render(request, "trading_app/verify_otp.html")

def partner_success(request):
    return render(request, "trading_app/partner_success.html")
