from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


INPUT_CLASS = (
    "w-full rounded-lg border border-slate-300 bg-white px-4 py-3 "
    "text-sm text-slate-800 outline-none transition "
    "focus:border-sxblue focus:ring-2 focus:ring-blue-100"
)


class StudentRegistrationForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=80,
        label="Full name",
        widget=forms.TextInput(attrs={
            "placeholder": "Enter your full name",
            "class": INPUT_CLASS,
            "autocomplete": "name",
        }),
    )

    email = forms.EmailField(
        label="Email address",
        widget=forms.EmailInput(attrs={
            "placeholder": "name@example.com",
            "class": INPUT_CLASS,
            "autocomplete": "email",
        }),
    )

    username = forms.CharField(
        label="Username",
        widget=forms.TextInput(attrs={
            "placeholder": "Choose a username",
            "class": INPUT_CLASS,
            "autocomplete": "username",
        }),
    )

    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            "placeholder": "Create a password",
            "class": INPUT_CLASS,
            "autocomplete": "new-password",
            "minlength": "8",
        }),
    )

    password2 = forms.CharField(
        label="Confirm password",
        widget=forms.PasswordInput(attrs={
            "placeholder": "Enter your password again",
            "class": INPUT_CLASS,
            "autocomplete": "new-password",
        }),
    )

    class Meta:
        model = User
        fields = ("username", "first_name", "email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )

        return email
