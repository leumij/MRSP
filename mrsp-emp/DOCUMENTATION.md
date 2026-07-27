# MRSP-EMP — Developer Documentation

**MRSP Event Management Platform (MRSP-EMP)** — a web platform for discovering MRSP
(Mechatronics and Robotics Society of the Philippines) events, registering, and earning
certificates. This document is a **map of the codebase**: what each file does, how the pieces
fit together, and what still needs building.

> **Current stage:** frontend prototype. The pages are real and navigable, but every action that
> would normally hit a server (sign in, sign up, register, release certificates…) is a **placeholder**
> that pops a "TODO Flash" instead of calling a backend. See [The TODO Flash protocol](#the-todo-flash-protocol).

---

## Table of contents
1. [How to run it](#1-how-to-run-it)
2. [The big picture (architecture)](#2-the-big-picture-architecture)
3. [The TODO Flash protocol](#the-todo-flash-protocol)
4. [Folder structure](#3-folder-structure)
5. [Section: App wiring & serving](#4-section-app-wiring--serving)
6. [Section: Design system (styling)](#5-section-design-system-styling)
7. [Section: Shared layout & components](#6-section-shared-layout--components)
8. [Section: Landing page](#7-section-landing-page)
9. [Section: Sign in / Sign up](#8-section-sign-in--sign-up)
10. [Section: Certificates](#9-section-certificates)
11. [Conventions & gotchas](#10-conventions--gotchas)
12. [TO-DOs — Frontend](#11-to-dos--frontend)
13. [TO-DOs — Backend](#12-to-dos--backend)
14. [What goes in every other empty file](#13-what-goes-in-every-other-empty-file)
15. [Backend components each feature needs (detailed)](#14-backend-components-each-feature-needs-detailed)

---

## 1. How to run it

```bash
# from the project folder (the one with pyproject.toml)
uv run uvicorn src.system.main:app --reload
```

Then open **http://127.0.0.1:8000**. `--reload` restarts the server automatically when you edit
Python; template/CSS/JS edits show up on a normal browser refresh.

**Stack:** FastAPI (Python) serves server-rendered **Jinja2** HTML pages. Interactivity is added with
**Alpine.js** (loaded from a CDN — no Node, no build step). All styling is plain CSS in one file.

---

## 2. The big picture (architecture)

```
Browser  ──HTTP GET /login──►  FastAPI (main.py → pages.py)
                                     │ renders a Jinja2 template with mock data
                                     ▼
                               templates/auth/login.html  ──extends──►  base.html
                                     │ (base.html pulls in navbar, footer, todo_flash)
                                     ▼
                               HTML sent back to the browser
                                     │ browser loads /static/css/main.css + /static/js/main.js
                                     ▼
                               Alpine.js brings the page to life (toasts, validation, filters)
```

Two layers, separated by folder:

| Layer | Where | Language |
|---|---|---|
| **Backend** (routing, serving) | `src/system/` | Python |
| **Frontend** (what the user sees) | `templates/` + `static/` | HTML, CSS, JS |

There is intentionally **no** separate `frontend/` project. Because Jinja2 pages are rendered *by*
FastAPI, they live inside the same app — that is the idiomatic FastAPI layout.

---

## The TODO Flash protocol

This is the single most important idea in the prototype, so read this once.

Any button/action that would need a real backend in the finished product does **not** fake success.
Instead it calls one shared function that:

1. **Pops a toast** (top-right) — a deliberately "dev-looking" dashed box naming the action and the
   REST route it *should* call, e.g. `🔧 TODO → POST /api/auth/login`.
2. **Logs it** in the **TODO Activity Log drawer** (bottom-right, with a count badge) so the whole
   list of "things that still need a backend" accumulates as a checklist during a demo.

Call it from any template like this:

```html
<button @click="$store.todo.flash('Sign in user', 'POST /api/auth/login', '{ email, password }')">
  Sign In
</button>
```

**Rule of thumb:** real data/logic → flash. Pure navigation (links, opening a modal, switching tabs,
filtering a list on-screen) → **no** flash. The store lives in `static/js/main.js`; the toast + drawer
markup lives in `templates/components/todo_flash.html`.

---

## 3. Folder structure

```
mrsp-emp/                           ← project root (pyproject.toml, this file)
├─ src/system/                      ← BACKEND (Python)
│  ├─ main.py                       ← app entry point: mounts static, includes routes
│  ├─ config.py                     ← file paths (templates, static, storage) via Pydantic
│  ├─ mock_data.py                  ← fake events/colleges/accounts for the prototype
│  ├─ api/pages.py                  ← the page routes ( / /login /signup … )
│  └─ services/certification_service.py  ← certificate PDF drafting (Pillow)
├─ templates/                       ← FRONTEND: Jinja2 HTML
│  ├─ base.html                     ← shared page skeleton every page extends
│  ├─ components/                   ← reusable partials (navbar, footer, cards, todo log)
│  ├─ public/                       ← landing + placeholder pages
│  └─ auth/                         ← login, signup, forgot-password
├─ static/                          ← FRONTEND: assets
│  ├─ css/main.css                  ← ALL styling + design tokens (one file)
│  ├─ js/main.js                    ← TODO Flash system + signup validation
│  └─ fonts/ images/                ← Dancing Script font, sample certificate
└─ storage/                         ← generated certificate PDFs (output)
```

---

## 4. Section: App wiring & serving

Everything that turns a browser request into an HTML page.

| File | What it does |
|---|---|
| `src/system/main.py` | Creates the FastAPI app, **mounts `/static`** (so CSS/JS/images load), **includes the pages router**, and keeps a `/health` check. This is the entry point uvicorn runs. |
| `src/system/config.py` | One place for all filesystem paths (`TEMPLATES_DIR`, `STATIC_DIR`, `OUTPUT_DIR`, …) using Pydantic settings. Import `settings` anywhere you need a path. |
| `src/system/api/pages.py` | Defines every page URL and which template it renders. Each route builds a small context dict and returns `templates.TemplateResponse(request, "…​.html", context)`. Contains `/`, `/login`, `/signup`, `/forgot-password`, plus placeholder `/admin` and `/discover`. **No business logic** — just rendering. |
| `src/system/mock_data.py` | Static, in-memory sample data so the prototype feels alive: ~5 realistic MRSP events, the category list, the college dropdown options, and mock organizer/participant accounts. **Not a database** — it never changes and resets every run. |

**Route → template map**

| URL | Template | Purpose |
|---|---|---|
| `/` | `public/home.html` | Landing page |
| `/login` | `auth/login.html` | Sign in + role switcher |
| `/signup` | `auth/signup.html` | Create account |
| `/forgot-password` | `auth/forgot_password.html` | Password reset request |
| `/admin` | `public/placeholder.html` | Organizer landing (placeholder for now) |
| `/discover` | `public/placeholder.html` | Participant landing (placeholder for now) |
| `/health` | — (JSON) | Uptime check |

---

## 5. Section: Design system (styling)

| File | What it does |
|---|---|
| `static/css/main.css` | **The only stylesheet.** Top of the file defines *design tokens* (colors, fonts, spacing, radius, shadow) as CSS variables. Everything below uses those tokens to style **semantic classes** like `.btn-primary`, `.card`, `.event-card`, `.tag-free`, `.input`. |

**Why it's built this way:** you rarely touch CSS. To restyle the whole app, change a token near the
top (e.g. `--primary`) and it updates everywhere. In the HTML you just apply a readable class name
(`class="btn btn-primary"`) instead of writing styles inline.

**Key tokens** (edit these to re-skin the site):

```css
--primary:      #1B3A6B;   /* Circuit Blue — buttons, navbar, links  */
--primary-dark: #122747;   /* hover state                            */
--accent:       #F2743C;   /* Gear Orange — badges, highlights, focus */
--background:   #F7F8FA;   /* cool off-white page canvas             */
```

**Class groups you'll reuse:** `.btn` / `.btn-primary` / `.btn-outline` (buttons), `.card` (white
panel), `.event-card` (event tile), `.tag-*` (status pills), `.field` + `.input` (form rows),
`.hero` + `.aura` (landing header), `.todo-flash` / `.todo-log` (the dev placeholder UI).

---

## 6. Section: Shared layout & components

Pieces every page reuses. Editing one of these updates every page at once.

| File | What it does |
|---|---|
| `templates/base.html` | The HTML skeleton **every page extends**. Loads the CSS, loads `main.js` then Alpine, and drops in the navbar, footer, and TODO-flash UI. Pages fill the `{% block content %}` area. `<body x-data>` makes the whole page an Alpine "root" so interactivity works everywhere. |
| `templates/components/navbar.html` | Top bar (logged-out version): MRSP seal, `MRSP-EMP` wordmark, a mock campus tag, "Explore Events", and the "Sign In" button. |
| `templates/components/footer.html` | Circuit-blue footer with platform/help/social links and a "not an official MRSP service" prototype note. |
| `templates/components/event_card.html` | One reusable event tile (cover, free/paid tag, title, date, organizer avatar, "N going"). Expects an `event` dict in context. Used on the landing page now; reused later on Discover. |
| `templates/components/todo_flash.html` | The **TODO Flash toasts + Activity Log drawer**. Included once in `base.html`; driven by the Alpine `todo` store. This is what makes the [TODO Flash protocol](#the-todo-flash-protocol) visible. |
| `static/js/main.js` | Registers the Alpine **`todo` store** (`flash()`, the toast list, the log drawer) and the **`signupForm()`** validation object. This file must load **before** Alpine. |

---

## 7. Section: Landing page

| File | What it does |
|---|---|
| `templates/public/home.html` | The public landing page. Two parts: (1) a **hero** with the tagline, a blurred blue→orange "aura" blob, and "Explore Events" / "Sign In" buttons; (2) a **Discover strip** — category pills + a grid of event cards from `mock_data`. Clicking a category pill filters the grid **client-side** (Alpine `x-show`) with no server call and no flash. |
| `templates/public/placeholder.html` | A friendly "this screen gets built in a later phase" page. Used by `/admin` and `/discover` so the sign-in role links resolve instead of 404-ing. |

**Flow:** browse freely as a guest → clicking an event card or "Register" routes to `/login` first
(registration requires an account).

---

## 8. Section: Sign in / Sign up

| File | What it does |
|---|---|
| `templates/auth/login.html` | Email + password sign-in. The "Sign In" button fires a TODO flash (`POST /api/auth/login`). Includes a **prototype-only "Preview as: Organizer / Participant" switcher** — this is the flow's *divergence point*: Organizer → `/admin`, Participant → `/discover`. (Clearly labeled temporary; remove before launch.) "Forgot password?" links to the reset page. |
| `templates/auth/signup.html` | Create-account form: full name, email, optional student/employee no., college select, password + confirm, terms checkbox. **Client-side validation** via `signupForm()` in `main.js`: inline error messages, and the submit button stays **disabled until every field is valid**. Submitting fires `POST /api/auth/signup` as a flash. |
| `templates/auth/forgot_password.html` | Minimal single-field page; submit fires `POST /api/auth/forgot-password` as a flash. |

**How validation works (signup):** each field is bound with Alpine `x-model`. Getters like
`emailValid`, `passwordValid`, `confirmValid`, and `formValid` recompute as you type; `formValid`
controls whether the button is enabled. All of this is browser-only — no data leaves the page yet.

---

## 9. Section: Certificates

| File | What it does |
|---|---|
| `src/system/services/certification_service.py` | **Draft** certificate generator using Pillow (PIL). Opens a template image, draws a participant's name with the Dancing Script font, and saves a per-name PDF into `storage/certificates/`. Currently a standalone script with a hardcoded names list and rough text positioning. |

This is the earliest backend piece and is **not yet wired to the web app**. See the backend TO-DOs.

---

## 10. Conventions & gotchas

- **Alpine loads after our JS.** In `base.html`, `main.js` is included *before* the Alpine CDN so the
  `todo` store is registered on Alpine's `alpine:init` event. Keep that order.
- **`<body x-data>` is required.** Alpine only activates directives inside an `x-data` scope. The body
  carries an empty `x-data` so navbar/login/toast directives work. Nested `x-data` (signup form,
  discover filter) are child scopes and still work.
- **TemplateResponse argument order.** With this Starlette version the signature is
  `TemplateResponse(request, name, context)` — **request first**. Passing `(name, context)` throws
  `TypeError: unhashable type: 'dict'`.
- **Mock data is not storage.** Anything in `mock_data.py` is read-only and resets on restart. Never
  present it as real persistence.
- **CRLF warnings on commit** ("LF will be replaced by CRLF") are harmless on Windows.

---

## 11. TO-DOs — Frontend

Remaining prototype screens (from the build spec, roughly in order):

- [ ] **Admin dashboard** (`/admin`): overview cards (upcoming events, registrants, pending approvals,
      certificates to release) + the organizer's event list with status tags. *(replaces the placeholder)*
- [ ] **Create/Edit Event wizard**: multi-step form (Basics → Schedule → Location → Pricing →
      Audience/Approval → Review) with a left-side progress stepper.
- [ ] **Manage Attendees**: registrant table with status filters and approve/reject buttons.
- [ ] **Post-event tools**: mark event completed, evaluation form builder, certificate designer +
      "Release Certificates" action.
- [ ] **Discover page** (`/discover`): full filter bar (search, category, free/paid, date, my-campus).
      *(replaces the placeholder)*
- [ ] **Event detail page**: cover, date/location cards, approval badge, organizer, description,
      attendee avatar stack, sticky Register button whose label adapts to approval type.
- [ ] **Registration flow**: modal collecting organizer-defined fields (+ mock checkout if paid).
- [ ] **My Events dashboard**: Upcoming / Pending / Past tabs; "Complete Evaluation" or "View
      Certificate" per past event.
- [ ] **Evaluation form** (participant) → unlocks certificate view.
- [ ] **Certificate view**: rendered MRSP certificate with name/QR/verification code + download/share.
- [ ] **Public certificate verification page**: single search box → "Verified" / "Not found" states.
- [ ] **Polish**: logged-in navbar variant, notification bell, profile/settings, loading skeletons &
      empty states everywhere, dark mode, accessibility/responsive audit.

---

## 12. TO-DOs — Backend

Nothing here exists yet except the certificate draft. Each frontend TODO Flash names the route it needs.
Grouped by area:

- [ ] **Project setup**: database (PostgreSQL via SQLAlchemy/SQLModel), migrations (Alembic is
      scaffolded), replace `mock_data.py` with real DB queries.
- [ ] **Auth**: `POST /api/auth/signup`, `POST /api/auth/login`, `POST /api/auth/forgot-password`;
      password hashing (bcrypt), sessions/JWT, role-based access (Super Admin / Organizer / Participant),
      and real role routing after login (remove the "Preview as" switcher).
- [ ] **Events**: `POST /api/events`, `PATCH /api/events/{id}`, list/detail endpoints, event status
      lifecycle (Draft/Published/Ongoing/Completed/Cancelled), capacity + campus filtering.
- [ ] **Registration & attendance**: `POST /api/events/{id}/register`,
      `PATCH /api/events/{id}/registrations/{reg_id}` (approve/reject), waitlist, QR check-in, list export.
- [ ] **Certificates**: wire `certification_service.py` into the app —
      `POST /api/events/{id}/certificates/release` (bulk generate as a background job), per-participant
      merge from a template, unique certificate number + QR, store PDF, email delivery. Fix the draft's
      hardcoded names and centered text alignment (measure text with `textbbox`).
- [ ] **Verification**: `GET /api/certificates/verify?query=` — public lookup by certificate ID / name /
      event, returning validity + safe details only (no emails).
- [ ] **Evaluation**: `POST /api/events/{id}/evaluation`, organizer-built form schema, gate certificate
      release on completion.
- [ ] **Notifications/email**: registration confirmation (+ QR e-ticket), certificate ready, reminders.
- [ ] **Cross-cutting**: audit log for admin actions, soft-delete (never hard-delete historical
      records), indexed search fields, pagination, campus switching (`GET /api/campuses`).

---

## 13. What goes in every other empty file

The scaffold pre-created many empty files for the full system. Here's the one-line purpose of each,
so you know where new code belongs. (Empty `__init__.py` files just mark a folder as a Python package —
leave them empty or use them to re-export.)

### Backend — `src/system/`

**App plumbing**
| File | Put here |
|---|---|
| `database.py` | DB engine + session factory + `Base` + a `get_db()` dependency. |
| `dependencies.py` | Shared FastAPI dependencies (current user, DB session, pagination params). |
| `exceptions.py` | Custom exception classes + handlers (NotFound, Forbidden, etc.). |
| `api/router.py` | Aggregates every sub-router below and is included by `main.py`. |

**Models** (`models/`) — SQLAlchemy/SQLModel table classes (see the PRD data model)
| File | Table |
|---|---|
| `user.py` | User: id, name, email, password_hash, role. |
| `event.py` | Event: title, description, start/end, mode, capacity, banner, status, organizer_id. |
| `registration.py` | Registration: user_id, event_id, status, registered_at. |
| `attendance.py` | Attendance: registration_id, check_in_time, method. |
| `audit_log.py` | AuditLog: actor_id, action, target_entity, target_id, timestamp. |
| *(add later)* | Certificate + CertificateTemplate models are also needed but not stubbed yet. |

**Services** (`services/`) — business logic (thin routers call these)
| File | Handles |
|---|---|
| `user_service.py` | Create/find users, hash & verify passwords. |
| `event_service.py` | Event CRUD + status transitions. |
| `registration_service.py` | Register, approve/reject, waitlist. |
| `attendance_service.py` | Check-in, mark no-show. |
| `template_service.py` | Certificate templates + field mappings. |
| `email_service.py` | Send confirmation / certificate / reminder emails. |
| `search_service.py` | Search & verify events/participants/certificates. |
| `audit_service.py` | Write audit-log entries. |
| `certification_service.py` | *(exists — draft)* Render certificate PDFs. |

**API routers** (`api/`) — FastAPI endpoints, grouped by audience
| File | Endpoints |
|---|---|
| `auth/auth.py` | signup, login, logout, forgot-password. |
| `public/events.py` | Public event list + detail. |
| `public/registration.py` | Participant register / request-to-join. |
| `public/verification.py` | Public certificate verification. |
| `participant/dashboard.py` | My events (upcoming / pending / past). |
| `participant/profile.py` | View/edit own profile. |
| `admin/events.py` | Organizer event CRUD. |
| `admin/registrations.py` | Approve/reject/export registrants. |
| `admin/attendance.py` | Check-in management. |
| `admin/certificates.py` | Release / reissue certificates. |
| `admin/templates.py` | Certificate template management. |
| `admin/users.py` | Super-admin account management. |
| `admin/analytics.py` | Dashboard stats. |
| `admin/audit.py` | View audit log. |

**Core** (`core/`) — infrastructure
| File | Put here |
|---|---|
| `security.py` | Password hashing + JWT/session create & verify. |
| `permissions.py` | Role guards (e.g. `require_organizer`). |
| `background.py` | Background-job helpers (bulk certificate generation). |

**Utils** (`utils/`) — small helpers
| File | Put here |
|---|---|
| `file_storage.py` | Save/serve uploads & generated PDFs. |
| `formatters.py` | Date / currency / name formatting. |
| `pagination.py` | Paginate query results. |

### Frontend — empty `templates/`

| File | Put here |
|---|---|
| `public/event_detail.html` | Read-only event page (cover, date/location, approval badge, register button). |
| `public/register_form.html` | Registration modal/form (organizer-defined fields, mock checkout if paid). |
| `public/verification.html` | Public "verify a certificate" search page + result states. |
| `participant/dashboard.html` | My events tabs; "Complete Evaluation" / "View Certificate". |
| `participant/profile.html` | Participant profile view/edit. |
| `admin/dashboard.html` | Organizer overview cards + event list. |
| `admin/events/{list,create,edit,detail}.html` | Event management + the create/edit wizard. |
| `admin/users/list.html` | Super-admin user management. |
| `admin/audit_log.html` | Audit-log viewer. |
| `admin/certificates/{templates_list,template_form,issued_list}.html` | Template list, template editor, issued-certificates list. |
| `certificates/{completion,appreciation,speaker}.html` | Printable certificate layouts (formal serif, seal, QR, signatures). |
| `emails/{registration_confirmation,certificate_ready,event_reminder}.html` | Transactional email bodies. |
| `components/flash_messages.html` | Server-side flash-message partial (success/error banners). |
| `components/pagination.html` | Reusable page navigation control. |

---

## 14. Backend components each feature needs (detailed)

For each user-facing feature, this is the full chain of backend pieces required to make it real.
Read it as: **DB model(s) → service → endpoint → supporting infra**. Every item maps back to a
`TODO Flash` route already wired in the frontend.

**Prerequisite for everything:** `database.py` (engine + session), the `models/` tables, and Alembic
migrations to create those tables. Nothing below works until the DB layer exists.

### Sign up  →  `POST /api/auth/signup`
- **Model:** `User`.
- **Service:** `user_service.create_user()` — validate email uniqueness, hash the password.
- **Core:** `security.hash_password()`.
- **Endpoint:** `auth/auth.py` — accept the form, create the user, return session/token.
- **Frontend swap:** replace the signup TODO flash with a real POST; show server-side errors.

### Sign in + role routing  →  `POST /api/auth/login`
- **Model:** `User`.
- **Service:** `user_service.authenticate()` — look up user, verify password.
- **Core:** `security.verify_password()` + `security.create_token()`; `dependencies.get_current_user()`.
- **Endpoint:** `auth/auth.py` — on success issue a session/JWT and return the user's **role**.
- **Then:** the frontend routes by real role (Organizer→admin, Participant→discover) and the
  prototype "Preview as" switcher is **removed**.

### Browse / Discover events  →  `GET /api/events`
- **Model:** `Event` (+ `Registration` count for "N going").
- **Service:** `event_service.list_events()` — filter by category/mode/free-paid/campus, paginate.
- **Utils:** `pagination.py`, `formatters.py`.
- **Endpoint:** `public/events.py`.
- **Frontend swap:** replace `mock_data.EVENTS` in `pages.py` with a call to this service/endpoint.

### Event detail  →  `GET /api/events/{id}`
- **Model:** `Event`, `Registration`, `User` (organizer).
- **Service:** `event_service.get_event()` — include approval type, remaining slots, attendee count.
- **Endpoint:** `public/events.py`.
- **Template:** fill `public/event_detail.html`.

### Registration / Request to join  →  `POST /api/events/{id}/register`
- **Model:** `Registration` (status: registered / pending / waitlisted).
- **Service:** `registration_service.register()` — enforce capacity, approval type, invitation list;
  create the row with the right status.
- **Depends on:** `get_current_user` (must be logged in).
- **Endpoint:** `public/registration.py`.
- **Also:** `email_service.send_registration_confirmation()` (+ QR e-ticket).

### Manage attendees / approvals  →  `PATCH /api/events/{id}/registrations/{reg_id}`
- **Model:** `Registration`.
- **Service:** `registration_service.approve()` / `.reject()`.
- **Core:** `permissions.require_organizer` (only the event's organizer).
- **Endpoint:** `admin/registrations.py` (+ export list).
- **Also:** `audit_service.log()` the action.

### Attendance check-in  →  (QR scan / manual)
- **Model:** `Attendance` (links to a `Registration`).
- **Service:** `attendance_service.check_in()` — record time + method; guard against duplicates.
- **Endpoint:** `admin/attendance.py`.

### Certificate generation & release  →  `POST /api/events/{id}/certificates/release`
- **Models:** `Certificate`, `CertificateTemplate` *(both still need creating)*.
- **Services:** `template_service` (which template + field mappings) → `certification_service`
  (merge name/event/date, assign a unique cert number, generate QR, render PDF, save to `storage/`).
- **Core:** `background.py` — run the bulk render as a **background job** so the request doesn't time out.
- **Trigger condition:** event marked *Completed* **and** attendee's evaluation submitted (if required).
- **Also:** `email_service.send_certificate_ready()`; write `Certificate` rows (permanent record).
- **Fixes needed in the draft `certification_service.py`:** remove the hardcoded names list, accept a
  real attendee + template, and center text by measuring it (`ImageDraw.textbbox`).

### Certificate verification (public)  →  `GET /api/certificates/verify?query=`
- **Model:** `Certificate`.
- **Service:** `search_service.verify()` — look up by cert number / name / event; return validity +
  **safe** fields only (never emails/contact info).
- **Endpoint:** `public/verification.py`; **Template:** `public/verification.html`.

### Post-event evaluation  →  `POST /api/events/{id}/evaluation`
- **Model:** an `Evaluation` / form-response model *(needs creating)*.
- **Service:** store responses; mark the participant eligible so the certificate unlocks.
- **Endpoint:** participant-facing; gates the certificate-release condition above.

### Admin dashboard & analytics  →  `GET /api/admin/analytics`
- **Models:** `Event`, `Registration`, `Attendance`, `Certificate`.
- **Service:** aggregate counts (registrations, attendance rate, certificates issued) per event & overall.
- **Core:** `permissions` (organizer/super-admin only).
- **Endpoint:** `admin/analytics.py`; **Templates:** `admin/dashboard.html`.

### Notifications / email (cross-cutting)
- **Service:** `email_service.py` — SMTP or a provider (e.g. SendGrid); render the `emails/*.html`
  templates for confirmation, certificate-ready, and reminders.
- **Core/infra:** background jobs for reminders; a scheduler for "before event starts" emails.

### Auditing & data retention (cross-cutting)
- **Model:** `AuditLog`; **Service:** `audit_service.log(actor, action, target)` called from every
  admin mutation. Enforce **soft-delete** (a `deleted_at`/`is_active` flag) everywhere — never hard-delete
  historical records, per the "lifetime database" requirement.
