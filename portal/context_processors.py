from django.urls import reverse


def get_role_name(user):
    if not user.is_authenticated:
        return "Guest"
    if user.is_superuser or user.is_staff:
        return "Administrator"
    group_names = set(user.groups.values_list("name", flat=True))
    if "Rector" in group_names:
        return "Hostel Rector"
    if "Assistant Rector" in group_names:
        return "Assistant Rector"
    return "Student"


def portal_context(request):
    user = request.user
    role_name = get_role_name(user)
    initials = "SX"
    if user.is_authenticated:
        source = (user.first_name or user.username).strip()
        initials = "".join(part[0] for part in source.split()[:2]).upper() or "U"

    return {
        "portal_role_name": role_name,
        "portal_user_initials": initials,
        "hostel_name": "St. Xavier's Men's Hostel",
        "hostel_location": "Navrangpura, Ahmedabad",
    }
