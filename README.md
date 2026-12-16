# St. Xavier's Men's Hostel — Design-only Django UI

A small, presentation-ready Django frontend for the St. Xavier's College Men's Hostel SDP project.

## Pages included

- Homepage with hostel introduction, fee structure and selected rules
- Student registration form
- Student login page
- Forgot password page
- Basic student dashboard preview

## Technology

- Django templates and Python views
- HTML
- Tailwind CSS through its CDN
- Separate CSS files for common, homepage, authentication and dashboard styles
- Vanilla JavaScript for navigation, simple animations, password visibility and client-side validation

Tailwind is loaded from its CDN. An internet connection is required for Tailwind utility classes to load.

## Student registration fields

The registration form follows the student-entered fields in the Student model from the main Hostel Management System:

1. full_name
2. email
3. phone_number
4. date_of_birth
5. roll_number
6. degree
7. year_of_study
8. guardian_contact
9. home_address

System-managed fields such as student_status, submitted_at, reviewed_by, reviewed_at, remarks and hostel_admission_date are not entered by students on the registration form.

The Student model does not contain username or password fields. Login credentials belong to the separate login account table and are not collected on this registration form.

## Design-only behaviour

This repository is for frontend presentation. The login, registration and forgot-password forms are validated in the browser only. JavaScript prevents the forms from being submitted.

No student records, account credentials or password reset requests are created or stored. The dashboard contains static presentation content only.

## Run on Windows PowerShell

    py -m venv .venv
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python manage.py runserver

Open http://127.0.0.1:8000/.

No database migration is needed for the design-only pages. Existing Django migrations are left in the repository, but the pages in this UI preview do not write to them.

## CSS structure

    portal/static/portal/css/
        base.css
        home.css
        auth.css
        dashboard.css

- base.css is shared across the site.
- home.css styles the homepage.
- auth.css is shared by login, registration and forgot-password pages.
- dashboard.css styles the dashboard preview.

## Integration note

When integrating the templates into the main Hostel Management System, keep the actual MySQL configuration, models and migrations in that project. The registration field names match the Student model fields, but this design-only version does not submit or save the form.
