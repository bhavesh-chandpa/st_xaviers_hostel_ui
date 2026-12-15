from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand

User = get_user_model()

DEMO_ACCOUNTS = [
    ("student", "Student", "Aarav", "Patel", "student@example.com", False),
    ("rector", "Rector", "Hostel", "Rector", "rector@example.com", False),
    ("assistant", "Assistant Rector", "Assistant", "Rector", "assistant@example.com", False),
    ("administrator", "Administrator", "System", "Administrator", "admin@example.com", True),
]


class Command(BaseCommand):
    help = "Create sample role groups and demo accounts for the hostel UI."

    def handle(self, *args, **options):
        password = "Demo@12345"

        for username, group_name, first_name, last_name, email, is_superuser in DEMO_ACCOUNTS:
            group, _ = Group.objects.get_or_create(name=group_name)
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    "first_name": first_name,
                    "last_name": last_name,
                    "email": email,
                    "is_staff": is_superuser,
                    "is_superuser": is_superuser,
                    "is_active": True,
                },
            )

            if created:
                user.set_password(password)
                user.save()
            elif is_superuser and not user.is_superuser:
                user.is_staff = True
                user.is_superuser = True
                user.save(update_fields=["is_staff", "is_superuser"])

            if not is_superuser:
                user.groups.add(group)

            self.stdout.write(self.style.SUCCESS(f"Ready: {username} ({group_name})"))

        self.stdout.write("")
        self.stdout.write(self.style.WARNING("Demo password for all accounts: Demo@12345"))
