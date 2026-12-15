# St. Xavier's Men's Hostel — Django UI Starter

A responsive, light-theme Django frontend starter for the St. Xavier's Men's Hostel web application. The visual direction is inspired by the reference screenshots you supplied:

- Institutional navy and maroon identity for the public-facing pages.
- Bright blue dashboard top bar, white sidebar, pale workspace canvas and structured tables for the internal portal.
- Larger type, high-contrast surfaces and clean spacing so the interface is clear when presented on a projector.

## What is included

### Public website
- Hostel landing page with hero section, about, resident services and contact footer.
- Student registration page.
- Login page.

### Student workspace
- Dashboard
- Profile
- Room details
- Leave applications and a leave application form
- Complaints and a complaint form
- Attendance overview
- Fee details
- Hostel notices

### Hostel Rector workspace
- Dashboard
- Student registration requests
- Room management
- Room allocation
- Leave requests
- Complaint management
- Attendance management
- Fee management
- Hostel notices

### Assistant Rector workspace
- Dashboard
- Student records
- Room allocation assistance
- Complaint follow-up
- Mess operations
- Fee details
- Hostel notices

### Administrator workspace
- Dashboard
- User management
- Roles and permissions
- Account status

## Run the demo project locally

This zip is a standalone UI starter. It uses SQLite so you can run the design without changing the MySQL database in your existing SDP project.

### Windows

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

### Demo accounts

All demo accounts use the password `Demo@12345`.

| Username | Role |
|---|---|
| `student` | Student |
| `rector` | Hostel Rector |
| `assistant` | Assistant Rector |
| `administrator` | Administrator |

Change or remove these demo credentials before any deployment. The seed command only creates these accounts for local preview.

## Important: how complete is the backend?

This package is primarily a **frontend and Django template starter**, not a replacement for your hostel system's existing database logic.

The following parts are genuinely wired:
- Django URL routing and template rendering.
- Student registration using Django's built-in `User` model and Student group.
- Login, logout and role-based dashboard routing.
- Server-side validation for student registration, leave application fields and complaint fields.
- Client-side validation and interface interactions.
- Demo account creation using `python manage.py seed_demo`.

The following currently use sample data and need to be connected to your existing models:
- Room and allocation records.
- Leave request persistence and approval/rejection.
- Complaint persistence and status updates.
- Attendance records.
- Hostel and mess fee records.
- Notices and mess menu updates.
- Administrator user/role changes.
- Table “View details” and modal demo actions.

The UI deliberately does not invent fields for your existing models. The sample rows in `portal/views.py` are presentation data so you can preview the screens before wiring in your actual database queries.

## Integrating into your existing SDP Django project

Your existing project already has separate apps for hostel functionality (such as `accounts`, `rooms`, `attendance`, `leave_management`, `complaints`, `notices` and `fees`). Do **not** replace your existing `settings.py`, database configuration, models or migrations with the standalone demo configuration.

A safe integration approach:

1. Copy `portal/templates/portal/` into your existing templates directory, or copy individual page templates into the relevant app template folders.
2. Copy `portal/static/portal/` into your static files structure.
3. Merge the shared CSS and JavaScript into your existing static assets. Keep your current static settings.
4. Reuse the layouts:
   - `portal/base.html` — common document head, CSS and JS.
   - `portal/base_public.html` — public website header/footer.
   - `portal/base_dashboard.html` — authenticated sidebar and top bar.
5. In your existing app views, pass context variables with the same names used by the templates. For example, a listing page expects `page.title`, `page.columns`, `page.rows`, and `navigation`.
6. Replace the sample rows in `portal/views.py` with `QuerySet` results from your own models. Keep access checks on the server side; hiding a link in the sidebar is not a security control.
7. Connect form POST handlers to your actual models and permissions. The current leave and complaint forms validate input but intentionally do not save records yet.

### Existing project caution

The standalone demo uses a new `portal` app, SQLite and Django's built-in `User` model. Your existing application uses MySQL and has its own `accounts` and domain models. Treat this zip as the presentation layer reference and merge it carefully rather than copying the demo database settings over your working SDP project.

## Frontend stack

- Django templates
- HTML5
- Tailwind CSS CDN for quick preview
- Custom CSS for the visual system and responsive layout
- Vanilla JavaScript for navigation, modals, table search/filtering, toast messages, reveal animations, password visibility and client-side validation

### Tailwind CLI (optional)

For a production build, use the local Tailwind CLI instead of the CDN:

```bash
npm install
npm run build:css
```

Then remove the Tailwind CDN script from `portal/templates/portal/base.html` and include the generated `portal/css/tailwind.css` file. The custom `style.css` should remain included.

## UI interactions

- Responsive sidebar drawer on smaller screens.
- Mobile public-site navigation.
- Profile dropdown.
- Search and status filters on data tables.
- Modal forms for layout demonstrations.
- Success/error toast messages.
- Scroll reveal effects (respects reduced-motion settings).
- Show/hide password control.
- Required-field, email, length, mobile-number and date-range validation.
- Django form validation on registration, leave and complaint forms.

## Project structure

```text
st_xaviers_hostel_ui/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── portal/
│   ├── management/commands/seed_demo.py
│   ├── static/portal/
│   │   ├── css/style.css
│   │   └── js/
│   │       ├── app.js
│   │       └── validation.js
│   ├── templates/portal/
│   │   ├── base.html
│   │   ├── base_public.html
│   │   ├── base_dashboard.html
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── register.html
│   │   └── pages/
│   ├── forms.py
│   ├── urls.py
│   └── views.py
├── manage.py
├── package.json
├── tailwind.config.js
└── requirements.txt
```

## Branding note

The small `SX` crest in the starter is a custom placeholder mark, not the official St. Xavier's College crest. Replace it with an approved logo asset if the college/hostel has one available for project use.
