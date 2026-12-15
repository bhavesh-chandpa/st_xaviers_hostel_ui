from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .context_processors import get_role_name
from .forms import StudentRegistrationForm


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
        "hostel_fee": 10200,
        "mess_fee": 2820,
    }
    return render(request, "portal/home.html", context)


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    error_message = ""

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "You have signed in successfully.")

            next_url = request.POST.get("next") or request.GET.get("next")
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
            ):
                return redirect(next_url)

            return redirect("dashboard")

        error_message = "The username or password is incorrect."

    return render(
        request,
        "portal/login.html",
        {
            "error_message": error_message,
            "next": request.GET.get("next", ""),
        },
    )


def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            student_group, _ = Group.objects.get_or_create(name="Student")
            user.groups.add(student_group)
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("dashboard")
    else:
        form = StudentRegistrationForm()

    return render(request, "portal/register.html", {"form": form})


@login_required
@require_POST
def logout_view(request):
    logout(request)
    messages.info(request, "You have signed out.")
    return redirect("home")


@login_required
def dashboard(request):
    context = {
        "role_name": get_role_name(request.user),
        "hostel_fee": 10200,
        "mess_fee": 2820,
    }
    return render(request, "portal/dashboard.html", context)
