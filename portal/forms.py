from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class StudentRegistrationForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=80,
        label="Full name",
        widget=forms.TextInput(attrs={"placeholder": "Enter your full name"}),
    )
    email = forms.EmailField(
        label="Email address",
        widget=forms.EmailInput(attrs={"placeholder": "you@example.com"}),
    )

    class Meta:
        model = User
        fields = ("username", "first_name", "email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email


class LeaveApplicationForm(forms.Form):
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date"}),
        label="From date",
    )
    end_date = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date"}),
        label="To date",
    )
    reason = forms.CharField(
        min_length=12,
        max_length=500,
        widget=forms.Textarea(attrs={
            "rows": 4,
            "placeholder": "Explain the reason for your leave...",
        }),
    )
    emergency_contact = forms.CharField(
        max_length=15,
        label="Emergency contact",
        widget=forms.TextInput(attrs={"placeholder": "10-digit phone number"}),
    )

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get("start_date")
        end_date = cleaned_data.get("end_date")
        if start_date and end_date and end_date < start_date:
            self.add_error("end_date", "End date cannot be before the start date.")
        return cleaned_data

    def clean_emergency_contact(self):
        value = self.cleaned_data["emergency_contact"].strip()
        digits = "".join(character for character in value if character.isdigit())
        if len(digits) != 10:
            raise forms.ValidationError("Enter a valid 10-digit mobile number.")
        return digits


class ComplaintForm(forms.Form):
    category = forms.ChoiceField(
        choices=[
            ("maintenance", "Room maintenance"),
            ("cleanliness", "Cleanliness"),
            ("mess", "Mess / food"),
            ("internet", "Internet / Wi-Fi"),
            ("other", "Other"),
        ],
    )
    subject = forms.CharField(max_length=120)
    description = forms.CharField(
        min_length=15,
        max_length=700,
        widget=forms.Textarea(attrs={
            "rows": 5,
            "placeholder": "Describe the issue clearly...",
        }),
    )
