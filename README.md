# St. Xavier's Men's Hostel — Simple Django UI

A small Django website template for the St. Xavier's College Men's Hostel SDP project.

## Pages included

- Homepage
- Student login
- Student registration
- Forgot password and reset password pages
- One basic dashboard after login

The project is intentionally kept small for a short frontend assignment. The dashboard is a design template; room allocation, attendance, complaints and payments are not connected to live hostel records.

## Technology

- Django templates and Python
- HTML
- Tailwind CSS through its CDN
- Separate CSS files for common, homepage, authentication and dashboard styles
- Vanilla JavaScript for menu toggle, reveal animation, password visibility and basic form validation

Tailwind is loaded from its CDN to keep setup simple. An internet connection is required for Tailwind utility classes to load.

## Run on Windows PowerShell

Create and activate a virtual environment:

    py -m venv .venv
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
    .\.venv\Scripts\Activate.ps1

Install dependencies and run Django:

    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver

Open http://127.0.0.1:8000/ in your browser.

## Registration and login

- Students can create an account using the registration page.
- Django validates registration data and checks for duplicate email addresses.
- Login uses Django's authentication system.
- Staff roles can be assigned through Django Admin or by the existing project administrator.
- The dashboard is a simple shared layout for this UI demonstration.

Create an administrator account with:

    python manage.py createsuperuser

Then open http://127.0.0.1:8000/admin/.

## Forgot password

The password reset pages use Django's built-in password reset views.

For local testing, the project uses Django's console email backend. When a registered email is submitted, Django prints the reset email and link in the terminal running the server. Open that link in the browser to set a new password.

## Fee information

The homepage displays the values supplied for this project:

- Hostel accommodation: ₹10,200 per semester
- Mess: ₹2,820 per month

Confirm any future changes with the Hostel Office before using these values outside the project demonstration.

## Hostel rules shown on the homepage

The homepage displays seven selected points based on the hostel rule sheets supplied for this project. It is a short summary, not a replacement for the complete hostel rules.

## CSS structure

    portal/static/portal/css/
        base.css
        home.css
        auth.css
        dashboard.css

- base.css is shared across the site.
- home.css styles the public homepage.
- auth.css is shared by login, registration and password reset pages.
- dashboard.css styles the dashboard.

## Important integration note

This repository is a standalone UI starter and uses SQLite for local preview. When integrating the templates into the existing Hostel Management System, retain your current MySQL settings, models, migrations and app structure. Copy only the required templates and static files, then connect the forms and dashboard to your existing Django views and models.
