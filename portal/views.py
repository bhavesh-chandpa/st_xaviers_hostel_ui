from django.shortcuts import render


HOSTEL_RULES = [
    "Residents should be inside their own rooms by 8:45 PM. On Sundays, the permitted time is 10:00 PM.",
    "Study hours from 9:00 PM to 10:30 PM must be followed strictly.",
    "Written permission from the Hostel Rector is required before leaving the hostel.",
    "Students returning from leave must report to the hostel office and make the required register entry.",
    "Taking meals in the hostel mess is compulsory. Mess food should not be taken to rooms.",
    "Residents must keep their rooms and hostel premises clean. Damage to hostel property may result in a penalty.",
    "Respect towards staff and fellow residents is expected. Ragging and harassment are strictly prohibited.",
]


def home(request):
    context = {
        "hostel_rules": HOSTEL_RULES,
    }
    return render(request, "portal/home.html", context)


def login_view(request):
    return render(request, "portal/login.html")


def register_view(request):
    return render(request, "portal/register.html")


def forgot_password(request):
    return render(request, "portal/password_reset.html")


def dashboard(request):
    return render(
        request,
        "portal/dashboard.html",
        {"role_name": "Student"},
    )
