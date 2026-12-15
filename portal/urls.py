from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("accounts/login/", views.login_view, name="login"),
    path("accounts/register/", views.register_view, name="register"),
    path("accounts/logout/", views.logout_view, name="logout"),
    path("go-to-dashboard/", views.role_redirect, name="role_redirect"),
    path("demo-action/", views.demo_action, name="demo_action"),

    # Student workspace
    path("student/dashboard/", views.role_page, {"role": "student", "page": "dashboard"}, name="student_dashboard"),
    path("student/profile/", views.role_page, {"role": "student", "page": "profile"}, name="student_profile"),
    path("student/room/", views.role_page, {"role": "student", "page": "room"}, name="student_room"),
    path("student/leave/", views.role_page, {"role": "student", "page": "leave"}, name="student_leave"),
    path("student/leave/apply/", views.leave_apply, name="student_leave_apply"),
    path("student/complaints/", views.role_page, {"role": "student", "page": "complaints"}, name="student_complaints"),
    path("student/complaints/new/", views.complaint_new, name="student_complaint_new"),
    path("student/attendance/", views.role_page, {"role": "student", "page": "attendance"}, name="student_attendance"),
    path("student/fees/", views.role_page, {"role": "student", "page": "fees"}, name="student_fees"),
    path("student/notices/", views.role_page, {"role": "student", "page": "notices"}, name="student_notices"),

    # Rector workspace
    path("rector/dashboard/", views.role_page, {"role": "rector", "page": "dashboard"}, name="rector_dashboard"),
    path("rector/registrations/", views.role_page, {"role": "rector", "page": "registrations"}, name="rector_registrations"),
    path("rector/rooms/", views.role_page, {"role": "rector", "page": "rooms"}, name="rector_rooms"),
    path("rector/allocations/", views.role_page, {"role": "rector", "page": "allocations"}, name="rector_allocations"),
    path("rector/leaves/", views.role_page, {"role": "rector", "page": "leaves"}, name="rector_leaves"),
    path("rector/complaints/", views.role_page, {"role": "rector", "page": "complaints"}, name="rector_complaints"),
    path("rector/attendance/", views.role_page, {"role": "rector", "page": "attendance"}, name="rector_attendance"),
    path("rector/fees/", views.role_page, {"role": "rector", "page": "fees"}, name="rector_fees"),
    path("rector/notices/", views.role_page, {"role": "rector", "page": "notices"}, name="rector_notices"),

    # Assistant Rector workspace
    path("assistant/dashboard/", views.role_page, {"role": "assistant", "page": "dashboard"}, name="assistant_dashboard"),
    path("assistant/students/", views.role_page, {"role": "assistant", "page": "students"}, name="assistant_students"),
    path("assistant/allocations/", views.role_page, {"role": "assistant", "page": "allocations"}, name="assistant_allocations"),
    path("assistant/complaints/", views.role_page, {"role": "assistant", "page": "complaints"}, name="assistant_complaints"),
    path("assistant/mess/", views.role_page, {"role": "assistant", "page": "mess"}, name="assistant_mess"),
    path("assistant/fees/", views.role_page, {"role": "assistant", "page": "fees"}, name="assistant_fees"),
    path("assistant/notices/", views.role_page, {"role": "assistant", "page": "notices"}, name="assistant_notices"),

    # Administrator workspace
    path("administrator/dashboard/", views.role_page, {"role": "admin", "page": "dashboard"}, name="admin_dashboard"),
    path("administrator/users/", views.role_page, {"role": "admin", "page": "users"}, name="admin_users"),
    path("administrator/roles/", views.role_page, {"role": "admin", "page": "roles"}, name="admin_roles"),
    path("administrator/accounts/", views.role_page, {"role": "admin", "page": "accounts"}, name="admin_accounts"),
]
