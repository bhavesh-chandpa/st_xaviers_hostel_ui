from datetime import date, timedelta

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import (
    ComplaintForm,
    LeaveApplicationForm,
    StudentRegistrationForm,
)
from .context_processors import get_role_name


ROLE_GROUPS = {
    "student": "Student",
    "rector": "Rector",
    "assistant": "Assistant Rector",
    "admin": "Administrator",
}

NAVIGATION = {
    "student": [
        ("Overview", "student_dashboard", "grid"),
        ("My profile", "student_profile", "user"),
        ("Room details", "student_room", "bed"),
        ("Leave applications", "student_leave", "calendar"),
        ("Complaints", "student_complaints", "message"),
        ("Attendance", "student_attendance", "check"),
        ("Fee details", "student_fees", "wallet"),
        ("Hostel notices", "student_notices", "bell"),
    ],
    "rector": [
        ("Overview", "rector_dashboard", "grid"),
        ("Registration requests", "rector_registrations", "users"),
        ("Room management", "rector_rooms", "bed"),
        ("Room allocation", "rector_allocations", "key"),
        ("Leave requests", "rector_leaves", "calendar"),
        ("Complaints", "rector_complaints", "message"),
        ("Attendance", "rector_attendance", "check"),
        ("Fee management", "rector_fees", "wallet"),
        ("Hostel notices", "rector_notices", "bell"),
    ],
    "assistant": [
        ("Overview", "assistant_dashboard", "grid"),
        ("Student records", "assistant_students", "users"),
        ("Allocation assistance", "assistant_allocations", "bed"),
        ("Complaints", "assistant_complaints", "message"),
        ("Mess operations", "assistant_mess", "utensils"),
        ("Fee details", "assistant_fees", "wallet"),
        ("Hostel notices", "assistant_notices", "bell"),
    ],
    "admin": [
        ("Overview", "admin_dashboard", "grid"),
        ("User management", "admin_users", "users"),
        ("Roles & permissions", "admin_roles", "shield"),
        ("Account status", "admin_accounts", "user-check"),
    ],
}


def make_cells(*values):
    return [{"value": value} for value in values]


PAGE_DATA = {
    "student": {
        "dashboard": {
            "kind": "dashboard",
            "title": "Student dashboard",
            "subtitle": "Your hostel life, organised in one place.",
            "stats": [
                {"label": "Room", "value": "B-204", "note": "Block B · Second floor", "icon": "bed", "tone": "blue"},
                {"label": "Attendance", "value": "92%", "note": "This month", "icon": "check", "tone": "green"},
                {"label": "Fee status", "value": "Paid", "note": "Current term", "icon": "wallet", "tone": "purple"},
                {"label": "Open requests", "value": "02", "note": "Leave and maintenance", "icon": "inbox", "tone": "orange"},
            ],
            "activities": [
                {"title": "Leave application", "detail": "Weekend home visit · 21–22 Dec", "status": "Pending", "tone": "warning", "date": "Today"},
                {"title": "Room maintenance", "detail": "Study light replacement", "status": "In progress", "tone": "info", "date": "12 Dec"},
                {"title": "Hostel fee", "detail": "December instalment", "status": "Paid", "tone": "success", "date": "08 Dec"},
            ],
            "quick_links": [
                {"label": "Apply for leave", "url": "student_leave_apply", "icon": "calendar"},
                {"label": "Submit a complaint", "url": "student_complaints", "icon": "message"},
                {"label": "View fee details", "url": "student_fees", "icon": "wallet"},
            ],
        },
        "profile": {
            "kind": "profile", "title": "My profile",
            "subtitle": "Review your personal and student information.",
            "profile_data": [
                ("Full name", "Aarav Patel"), ("Student ID", "SXMH-2026-014"),
                ("Email", "aarav.patel@example.com"), ("Phone", "+91 98765 43210"),
                ("Programme", "BCA"), ("Academic year", "2026–27"),
                ("Guardian", "Rajesh Patel"), ("Emergency contact", "+91 98765 43211"),
            ],
        },
        "room": {
            "kind": "room", "title": "Room details",
            "subtitle": "Your current accommodation information.",
            "room_data": [
                ("Room number", "B-204"), ("Block", "Block B"),
                ("Floor", "Second floor"), ("Room capacity", "2 residents"),
                ("Bed allocation", "Bed 01"), ("Room status", "Active"),
                ("Roommate", "Dhruv Shah"), ("Warden", "Hostel Rector Office"),
            ],
        },
        "leave": {
            "kind": "table", "title": "Leave applications",
            "subtitle": "Apply for leave and track your application status.",
            "eyebrow": "MY REQUESTS", "action_label": "Apply for leave",
            "action_route": "student_leave_apply",
            "filters": ["All", "Pending", "Approved", "Rejected"],
            "columns": ["Application", "From – To", "Days", "Submitted", "Status"],
            "rows": [
                {"cells": make_cells("Weekend home visit", "21 Dec – 22 Dec", "2", "15 Dec 2026", "Pending"), "status": "Pending"},
                {"cells": make_cells("Family function", "02 Dec – 03 Dec", "2", "28 Nov 2026", "Approved"), "status": "Approved"},
                {"cells": make_cells("Personal work", "15 Nov – 15 Nov", "1", "12 Nov 2026", "Rejected"), "status": "Rejected"},
            ],
        },
        "complaints": {
            "kind": "table", "title": "My complaints",
            "subtitle": "Raise a concern and follow its resolution.",
            "eyebrow": "SERVICE REQUESTS", "action_label": "New complaint",
            "action_route": "student_complaint_new",
            "filters": ["All", "Open", "In progress", "Resolved"],
            "columns": ["Ticket", "Subject", "Category", "Created", "Status"],
            "rows": [
                {"cells": make_cells("CMP-0264", "Study light not working", "Electrical", "14 Dec 2026", "In progress"), "status": "In progress"},
                {"cells": make_cells("CMP-0241", "Bathroom tap leakage", "Maintenance", "05 Dec 2026", "Resolved"), "status": "Resolved"},
                {"cells": make_cells("CMP-0229", "Wi-Fi connectivity", "Internet", "28 Nov 2026", "Open"), "status": "Open"},
            ],
        },
        "attendance": {
            "kind": "attendance", "title": "Attendance",
            "subtitle": "A monthly overview of your hostel attendance.",
            "attendance_percent": "92%", "present_days": "23", "absent_days": "02", "total_days": "25",
            "attendance_days": [
                ("01", "Present"), ("02", "Present"), ("03", "Present"), ("04", "Present"),
                ("05", "Weekend"), ("06", "Weekend"), ("07", "Present"), ("08", "Present"),
                ("09", "Absent"), ("10", "Present"), ("11", "Present"), ("12", "Present"),
                ("13", "Weekend"), ("14", "Weekend"), ("15", "Present"), ("16", "Present"),
                ("17", "Present"), ("18", "Present"), ("19", "Present"), ("20", "Weekend"),
                ("21", "Weekend"), ("22", "Present"), ("23", "Present"), ("24", "Present"),
                ("25", "Absent"), ("26", "Present"), ("27", "Present"), ("28", "Weekend"),
                ("29", "Weekend"), ("30", "Present"), ("31", "Present"),
            ],
        },
        "fees": {
            "kind": "table", "title": "Fee details",
            "subtitle": "Review your hostel and mess fee payments.",
            "eyebrow": "PAYMENT HISTORY", "columns": ["Description", "Due date", "Amount", "Payment date", "Status"],
            "rows": [
                {"cells": make_cells("Hostel fee · December", "10 Dec 2026", "₹ 6,500", "08 Dec 2026", "Paid"), "status": "Paid"},
                {"cells": make_cells("Mess fee · December", "10 Dec 2026", "₹ 3,200", "08 Dec 2026", "Paid"), "status": "Paid"},
                {"cells": make_cells("Hostel fee · January", "10 Jan 2027", "₹ 6,500", "—", "Upcoming"), "status": "Upcoming"},
            ],
        },
        "notices": {
            "kind": "notices", "title": "Hostel notices",
            "subtitle": "Important announcements and updates from the hostel office.",
            "notices": [
                {"date": "14 DEC 2026", "category": "IMPORTANT", "title": "Winter vacation leave procedure", "body": "Submit leave applications through the portal. Make sure your guardian contact details are up to date.", "tone": "maroon"},
                {"date": "11 DEC 2026", "category": "MESS", "title": "Updated mess timings", "body": "Breakfast will be served from 7:30 AM to 9:00 AM from Monday onwards.", "tone": "blue"},
                {"date": "08 DEC 2026", "category": "GENERAL", "title": "Common room maintenance", "body": "The common room will remain unavailable during scheduled maintenance.", "tone": "green"},
            ],
        },
    },
    "rector": {
        "dashboard": {
            "kind": "dashboard", "title": "Rector dashboard",
            "subtitle": "A clear overview of hostel operations and pending decisions.",
            "stats": [
                {"label": "Registered students", "value": "248", "note": "Active residents", "icon": "users", "tone": "blue"},
                {"label": "Available rooms", "value": "18", "note": "Across all blocks", "icon": "bed", "tone": "green"},
                {"label": "Pending approvals", "value": "12", "note": "Registrations and leave", "icon": "clock", "tone": "orange"},
                {"label": "Open complaints", "value": "07", "note": "Need attention", "icon": "message", "tone": "purple"},
            ],
            "activities": [
                {"title": "Registration request", "detail": "Kabir Mehta · SXMH-2026-031", "status": "Pending", "tone": "warning", "date": "10:42 AM"},
                {"title": "Leave request", "detail": "Aarav Patel · 21–22 Dec", "status": "Pending", "tone": "warning", "date": "09:18 AM"},
                {"title": "Maintenance complaint", "detail": "Block B · Room 204", "status": "Open", "tone": "info", "date": "Yesterday"},
            ],
            "quick_links": [
                {"label": "Review registrations", "url": "rector_registrations", "icon": "users"},
                {"label": "Allocate a room", "url": "rector_allocations", "icon": "key"},
                {"label": "Review leave requests", "url": "rector_leaves", "icon": "calendar"},
            ],
        },
        "registrations": {
            "kind": "table", "title": "Registration requests",
            "subtitle": "Review applications submitted by prospective residents.",
            "eyebrow": "ADMISSION WORKFLOW",
            "filters": ["All", "Pending", "Approved", "Rejected"],
            "columns": ["Applicant", "Application ID", "Programme", "Submitted", "Status"],
            "rows": [
                {"cells": make_cells("Kabir Mehta", "SXMH-2026-031", "BCA", "15 Dec 2026", "Pending"), "status": "Pending"},
                {"cells": make_cells("Rohan Desai", "SXMH-2026-028", "B.Com", "14 Dec 2026", "Pending"), "status": "Pending"},
                {"cells": make_cells("Yash Shah", "SXMH-2026-019", "B.Sc.", "10 Dec 2026", "Approved"), "status": "Approved"},
            ],
        },
        "rooms": {
            "kind": "table", "title": "Room management",
            "subtitle": "Monitor room capacity, occupancy and room status.",
            "eyebrow": "ACCOMMODATION",
            "action_label": "Add room", "demo_modal": True,
            "filters": ["All", "Available", "Full", "Under maintenance"],
            "columns": ["Room", "Block", "Capacity", "Occupied", "Availability"],
            "rows": [
                {"cells": make_cells("A-101", "A", "2", "2", "Full"), "status": "Full"},
                {"cells": make_cells("A-102", "A", "2", "1", "Available"), "status": "Available"},
                {"cells": make_cells("B-204", "B", "2", "2", "Full"), "status": "Full"},
                {"cells": make_cells("C-012", "C", "3", "0", "Under maintenance"), "status": "Under maintenance"},
            ],
        },
        "allocations": {
            "kind": "table", "title": "Room allocation",
            "subtitle": "Match approved applicants with available accommodation.",
            "eyebrow": "ROOM ASSIGNMENTS",
            "action_label": "New allocation", "demo_modal": True,
            "filters": ["All", "Pending", "Allocated"],
            "columns": ["Student", "Student ID", "Requested block", "Room", "Status"],
            "rows": [
                {"cells": make_cells("Kabir Mehta", "SXMH-2026-031", "Block A", "—", "Pending"), "status": "Pending"},
                {"cells": make_cells("Yash Shah", "SXMH-2026-019", "Block B", "B-204", "Allocated"), "status": "Allocated"},
                {"cells": make_cells("Rohan Desai", "SXMH-2026-028", "Any", "—", "Pending"), "status": "Pending"},
            ],
        },
        "leaves": {
            "kind": "table", "title": "Leave requests",
            "subtitle": "Review student leave applications and record a decision.",
            "eyebrow": "STUDENT REQUESTS",
            "filters": ["All", "Pending", "Approved", "Rejected"],
            "columns": ["Student", "Leave period", "Days", "Reason", "Status"],
            "rows": [
                {"cells": make_cells("Aarav Patel", "21–22 Dec", "2", "Home visit", "Pending"), "status": "Pending"},
                {"cells": make_cells("Dhruv Shah", "18 Dec", "1", "Medical appointment", "Pending"), "status": "Pending"},
                {"cells": make_cells("Yash Shah", "12 Dec", "1", "Family function", "Approved"), "status": "Approved"},
            ],
        },
        "complaints": {
            "kind": "table", "title": "Complaint management",
            "subtitle": "Review reported issues and monitor resolution progress.",
            "eyebrow": "SERVICE DESK",
            "filters": ["All", "Open", "In progress", "Resolved"],
            "columns": ["Ticket", "Student", "Issue", "Location", "Status"],
            "rows": [
                {"cells": make_cells("CMP-0264", "Aarav Patel", "Study light not working", "B-204", "In progress"), "status": "In progress"},
                {"cells": make_cells("CMP-0258", "Dhruv Shah", "Bathroom tap leakage", "B-203", "Open"), "status": "Open"},
                {"cells": make_cells("CMP-0241", "Yash Shah", "Wi-Fi connectivity", "A-108", "Resolved"), "status": "Resolved"},
            ],
        },
        "attendance": {
            "kind": "table", "title": "Attendance management",
            "subtitle": "Review attendance records and identify exceptions.",
            "eyebrow": "RESIDENT ATTENDANCE",
            "filters": ["All", "Present", "Absent", "On leave"],
            "columns": ["Student", "Student ID", "Room", "Present days", "Attendance"],
            "rows": [
                {"cells": make_cells("Aarav Patel", "SXMH-2026-014", "B-204", "23 / 25", "92%"), "status": "Present"},
                {"cells": make_cells("Dhruv Shah", "SXMH-2026-015", "B-203", "21 / 25", "84%"), "status": "Present"},
                {"cells": make_cells("Kabir Mehta", "SXMH-2026-031", "—", "—", "Not assigned"), "status": "Pending"},
            ],
        },
        "fees": {
            "kind": "table", "title": "Fee management",
            "subtitle": "Track hostel and mess fee collections.",
            "eyebrow": "COLLECTION OVERVIEW",
            "stats": [
                {"label": "Collected this month", "value": "₹ 8.4L", "note": "Hostel and mess", "icon": "wallet", "tone": "green"},
                {"label": "Pending payments", "value": "₹ 1.2L", "note": "Across 26 residents", "icon": "clock", "tone": "orange"},
            ],
            "columns": ["Student", "Student ID", "Fee type", "Amount", "Due date", "Status"],
            "rows": [
                {"cells": make_cells("Aarav Patel", "SXMH-2026-014", "Hostel", "₹ 6,500", "10 Dec 2026", "Paid"), "status": "Paid"},
                {"cells": make_cells("Dhruv Shah", "SXMH-2026-015", "Mess", "₹ 3,200", "10 Dec 2026", "Pending"), "status": "Pending"},
                {"cells": make_cells("Yash Shah", "SXMH-2026-019", "Hostel", "₹ 6,500", "10 Dec 2026", "Paid"), "status": "Paid"},
            ],
        },
        "notices": {
            "kind": "notices", "title": "Hostel notices",
            "subtitle": "Publish announcements and keep residents informed.",
            "eyebrow": "COMMUNICATIONS", "action_label": "Create notice", "demo_modal": True,
            "notices": [
                {"date": "14 DEC 2026", "category": "IMPORTANT", "title": "Winter vacation leave procedure", "body": "All students must submit leave applications before leaving the hostel.", "tone": "maroon"},
                {"date": "11 DEC 2026", "category": "MESS", "title": "Updated mess timings", "body": "Revised breakfast and dinner timings are effective from Monday.", "tone": "blue"},
                {"date": "08 DEC 2026", "category": "GENERAL", "title": "Common room maintenance", "body": "The common room will be closed for scheduled maintenance.", "tone": "green"},
            ],
        },
    },
    "assistant": {
        "dashboard": {
            "kind": "dashboard", "title": "Assistant Rector dashboard",
            "subtitle": "Daily hostel tasks and resident support.",
            "stats": [
                {"label": "Student records", "value": "248", "note": "Active resident profiles", "icon": "users", "tone": "blue"},
                {"label": "Allocation support", "value": "04", "note": "Requests to coordinate", "icon": "bed", "tone": "green"},
                {"label": "Complaints", "value": "07", "note": "Open or in progress", "icon": "message", "tone": "orange"},
                {"label": "Mess updates", "value": "02", "note": "Items requiring attention", "icon": "utensils", "tone": "purple"},
            ],
            "activities": [
                {"title": "Student record update", "detail": "Guardian contact details · SXMH-2026-015", "status": "To review", "tone": "info", "date": "11:05 AM"},
                {"title": "Mess feedback", "detail": "Dinner menu feedback received", "status": "Open", "tone": "warning", "date": "Yesterday"},
                {"title": "Complaint follow-up", "detail": "Bathroom tap leakage · Block B", "status": "In progress", "tone": "info", "date": "Yesterday"},
            ],
            "quick_links": [
                {"label": "Student records", "url": "assistant_students", "icon": "users"},
                {"label": "Mess operations", "url": "assistant_mess", "icon": "utensils"},
                {"label": "Update fee details", "url": "assistant_fees", "icon": "wallet"},
            ],
        },
        "students": {
            "kind": "table", "title": "Student records",
            "subtitle": "Maintain resident information and contact details.",
            "eyebrow": "RESIDENT DIRECTORY",
            "filters": ["All", "Active", "Pending", "Inactive"],
            "columns": ["Student", "Student ID", "Room", "Phone", "Status"],
            "rows": [
                {"cells": make_cells("Aarav Patel", "SXMH-2026-014", "B-204", "+91 98765 43210", "Active"), "status": "Active"},
                {"cells": make_cells("Dhruv Shah", "SXMH-2026-015", "B-203", "+91 98765 43211", "Active"), "status": "Active"},
                {"cells": make_cells("Kabir Mehta", "SXMH-2026-031", "—", "+91 98765 43212", "Pending"), "status": "Pending"},
            ],
        },
        "allocations": {
            "kind": "table", "title": "Allocation assistance",
            "subtitle": "Coordinate room assignments with the Rector.",
            "eyebrow": "ALLOCATION SUPPORT",
            "filters": ["All", "Pending", "Allocated"],
            "columns": ["Student", "Student ID", "Preference", "Room", "Status"],
            "rows": [
                {"cells": make_cells("Kabir Mehta", "SXMH-2026-031", "Block A", "—", "Pending"), "status": "Pending"},
                {"cells": make_cells("Yash Shah", "SXMH-2026-019", "Block B", "B-204", "Allocated"), "status": "Allocated"},
            ],
        },
        "complaints": {
            "kind": "table", "title": "Complaint follow-up",
            "subtitle": "Assist the Rector in tracking and updating reported issues.",
            "eyebrow": "SERVICE SUPPORT",
            "filters": ["All", "Open", "In progress", "Resolved"],
            "columns": ["Ticket", "Student", "Issue", "Room", "Status"],
            "rows": [
                {"cells": make_cells("CMP-0264", "Aarav Patel", "Study light not working", "B-204", "In progress"), "status": "In progress"},
                {"cells": make_cells("CMP-0258", "Dhruv Shah", "Bathroom tap leakage", "B-203", "Open"), "status": "Open"},
            ],
        },
        "mess": {
            "kind": "mess", "title": "Mess operations",
            "subtitle": "Maintain menu information and record daily mess updates.",
            "mess_menu": [
                ("Breakfast", "Poha, tea, seasonal fruit", "7:30 AM – 9:00 AM"),
                ("Lunch", "Dal, rice, roti, seasonal sabzi", "12:30 PM – 2:00 PM"),
                ("Evening snacks", "Tea and light snacks", "5:00 PM – 6:00 PM"),
                ("Dinner", "Roti, dal, rice, salad", "7:30 PM – 9:00 PM"),
            ],
        },
        "fees": {
            "kind": "table", "title": "Fee details",
            "subtitle": "Assist with updating hostel and mess fee information.",
            "eyebrow": "FEE RECORDS",
            "filters": ["All", "Paid", "Pending", "Overdue"],
            "columns": ["Student", "Student ID", "Fee type", "Amount", "Due date", "Status"],
            "rows": [
                {"cells": make_cells("Aarav Patel", "SXMH-2026-014", "Hostel", "₹ 6,500", "10 Dec 2026", "Paid"), "status": "Paid"},
                {"cells": make_cells("Dhruv Shah", "SXMH-2026-015", "Mess", "₹ 3,200", "10 Dec 2026", "Pending"), "status": "Pending"},
            ],
        },
        "notices": {
            "kind": "notices", "title": "Hostel notices",
            "subtitle": "View and maintain hostel communication.",
            "eyebrow": "COMMUNICATIONS", "action_label": "Create notice", "demo_modal": True,
            "notices": [
                {"date": "14 DEC 2026", "category": "IMPORTANT", "title": "Winter vacation leave procedure", "body": "Students should submit their leave requests through the portal.", "tone": "maroon"},
                {"date": "11 DEC 2026", "category": "MESS", "title": "Updated mess timings", "body": "Breakfast is served from 7:30 AM to 9:00 AM.", "tone": "blue"},
            ],
        },
    },
    "admin": {
        "dashboard": {
            "kind": "dashboard", "title": "Administrator dashboard",
            "subtitle": "Manage system access, user records and permissions.",
            "stats": [
                {"label": "User accounts", "value": "263", "note": "Across all roles", "icon": "users", "tone": "blue"},
                {"label": "Active accounts", "value": "251", "note": "Currently enabled", "icon": "user-check", "tone": "green"},
                {"label": "Pending accounts", "value": "08", "note": "Awaiting action", "icon": "clock", "tone": "orange"},
                {"label": "Suspended", "value": "04", "note": "Access disabled", "icon": "shield", "tone": "purple"},
            ],
            "activities": [
                {"title": "New student registration", "detail": "Kabir Mehta · account created", "status": "Pending", "tone": "warning", "date": "Today"},
                {"title": "Role updated", "detail": "Assistant Rector permissions reviewed", "status": "Completed", "tone": "success", "date": "Yesterday"},
            ],
            "quick_links": [
                {"label": "Manage users", "url": "admin_users", "icon": "users"},
                {"label": "Roles & permissions", "url": "admin_roles", "icon": "shield"},
                {"label": "Account status", "url": "admin_accounts", "icon": "user-check"},
            ],
        },
        "users": {
            "kind": "table", "title": "User management",
            "subtitle": "Create, review and maintain system user accounts.",
            "eyebrow": "SYSTEM USERS", "action_label": "Add user", "demo_modal": True,
            "filters": ["All", "Student", "Rector", "Assistant Rector", "Administrator"],
            "columns": ["Name", "Username", "Email", "Role", "Account"],
            "rows": [
                {"cells": make_cells("Aarav Patel", "aarav.p", "aarav@example.com", "Student", "Active"), "status": "Active"},
                {"cells": make_cells("Rector Office", "rector", "rector@hostel.edu", "Rector", "Active"), "status": "Active"},
                {"cells": make_cells("Assistant Office", "assistant", "assistant@hostel.edu", "Assistant Rector", "Active"), "status": "Active"},
            ],
        },
        "roles": {
            "kind": "table", "title": "Roles & permissions",
            "subtitle": "Review the access responsibilities assigned to each role.",
            "eyebrow": "ACCESS CONTROL",
            "columns": ["Role", "User management", "Hostel operations", "Student services", "Access level"],
            "rows": [
                {"cells": make_cells("Administrator", "Full", "No", "No", "System-wide"), "status": "Active"},
                {"cells": make_cells("Hostel Rector", "Limited", "Full", "Full", "Hostel"), "status": "Active"},
                {"cells": make_cells("Assistant Rector", "No", "Assist", "Assist", "Hostel"), "status": "Active"},
                {"cells": make_cells("Student", "No", "No", "Own records", "Personal"), "status": "Active"},
            ],
        },
        "accounts": {
            "kind": "table", "title": "Account status",
            "subtitle": "Activate, deactivate or suspend accounts when required.",
            "eyebrow": "ACCOUNT SECURITY",
            "filters": ["All", "Active", "Pending", "Suspended"],
            "columns": ["User", "Username", "Role", "Last activity", "Status"],
            "rows": [
                {"cells": make_cells("Aarav Patel", "aarav.p", "Student", "15 Dec 2026", "Active"), "status": "Active"},
                {"cells": make_cells("Kabir Mehta", "kabir.m", "Student", "15 Dec 2026", "Pending"), "status": "Pending"},
                {"cells": make_cells("Former resident", "resident.old", "Student", "02 Nov 2026", "Suspended"), "status": "Suspended"},
            ],
        },
    },
}


def user_has_role(user, role):
    if role == "admin":
        return user.is_authenticated and (user.is_superuser or user.is_staff or user.groups.filter(name="Administrator").exists())
    group = ROLE_GROUPS[role]
    if role == "student":
        return user.is_authenticated and (
            user.groups.filter(name=group).exists()
            or not user.groups.filter(name__in=["Rector", "Assistant Rector", "Administrator"]).exists()
        )
    return user.is_authenticated and user.groups.filter(name=group).exists()


def home(request):
    return render(request, "portal/home.html")


def login_view(request):
    if request.user.is_authenticated:
        return redirect("role_redirect")

    error = None
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Welcome back. You are now signed in.")
            return redirect("role_redirect")
        error = "The username or password you entered is incorrect."

    return render(request, "portal/login.html", {"login_error": error})


def register_view(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            student_group, _ = Group.objects.get_or_create(name="Student")
            user.groups.add(student_group)
            login(request, user)
            messages.success(request, "Your student account has been created.")
            return redirect("student_dashboard")
    else:
        form = StudentRegistrationForm()

    return render(request, "portal/register.html", {"form": form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "You have been signed out.")
    return redirect("home")


@login_required
def role_redirect(request):
    if request.user.is_superuser or request.user.is_staff:
        return redirect("admin_dashboard")
    groups = set(request.user.groups.values_list("name", flat=True))
    if "Rector" in groups:
        return redirect("rector_dashboard")
    if "Assistant Rector" in groups:
        return redirect("assistant_dashboard")
    return redirect("student_dashboard")


@login_required
def role_page(request, role, page):
    if role not in PAGE_DATA or page not in PAGE_DATA[role]:
        return redirect("role_redirect")
    if not user_has_role(request.user, role):
        messages.error(request, "You do not have permission to view that workspace.")
        return redirect("role_redirect")

    page_data = PAGE_DATA[role][page].copy()
    context = {
        "role_key": role,
        "page": page_data,
        "navigation": NAVIGATION[role],
        "active_page": page,
        "workspace_title": {
            "student": "Student portal",
            "rector": "Hostel administration",
            "assistant": "Hostel administration",
            "admin": "System administration",
        }[role],
    }
    return render(request, f"portal/pages/{page_data['kind']}.html", context)


@login_required
def leave_apply(request):
    if not user_has_role(request.user, "student"):
        return redirect("role_redirect")

    if request.method == "POST":
        form = LeaveApplicationForm(request.POST)
        if form.is_valid():
            messages.success(
                request,
                "The form passed validation. Connect this view to your LeaveApplication model to save it.",
            )
            return redirect("student_leave")
    else:
        form = LeaveApplicationForm()

    return render(
        request,
        "portal/pages/leave_form.html",
        {
            "role_key": "student",
            "page": {"title": "Apply for leave", "subtitle": "Provide the leave period and reason for your request."},
            "workspace_title": "Student portal",
            "navigation": NAVIGATION["student"],
            "active_page": "leave",
            "form": form,
        },
    )


@login_required
def complaint_new(request):
    if not user_has_role(request.user, "student"):
        return redirect("role_redirect")

    if request.method == "POST":
        form = ComplaintForm(request.POST)
        if form.is_valid():
            messages.success(
                request,
                "The complaint passed validation. Connect this view to your Complaint model to save it.",
            )
            return redirect("student_complaints")
    else:
        form = ComplaintForm()

    return render(
        request,
        "portal/pages/complaint_form.html",
        {
            "role_key": "student",
            "page": {"title": "New complaint", "subtitle": "Tell the hostel office what needs attention."},
            "workspace_title": "Student portal",
            "navigation": NAVIGATION["student"],
            "active_page": "complaints",
            "form": form,
        },
    )


@login_required
@require_POST
def demo_action(request):
    messages.info(
        request,
        "This is a UI demo action. Connect it to the relevant Django model/view before using it for live records.",
    )
    referer = request.META.get("HTTP_REFERER", "")
    if referer and url_has_allowed_host_and_scheme(referer, allowed_hosts={request.get_host()}):
        return redirect(referer)
    return redirect("role_redirect")
