# Product Requirements Document (PRD)

**Project Title:** MRSP-EMP — MRSP Event Management & Automated Certificate Platform
*(the platform for the Mechatronics and Robotics Society of the Philippines)*

| Field | Value |
|---|---|
| Prepared for | [Professor's Name] |
| Course / Subject | [Course Name & Section] |
| Prepared by | [Your Name / Team Names] |
| Date | [Date] |
| Version | 1.0 (Draft) |
| Status | For Review |

---

## 1. Overview

### 1.1 Purpose of This Document
This PRD defines the scope, features, and requirements for a web-based platform for the
**Mechatronics and Robotics Society of the Philippines (MRSP)**. The platform lets MRSP publish
and run its events — trainings, competitions, conventions, certifications, and webinars —
automatically issue certificates to participants, maintain a permanent searchable record of all
events and certificates issued, and give admins the tools to schedule and manage everything. It is
meant to guide the design, development, and evaluation of the system as a course/capstone project.

### 1.2 Product Summary
The system has four pillars, taken directly from the assignment brief:

1. **Event Platform** — public-facing site where MRSP members and guests discover, register for, and attend events.
2. **Automatic Certificate Generation** — certificates are generated for participants automatically once an event/attendance condition is met, with no manual design work per participant.
3. **Lifetime Searchable Database** — every event, participant, and certificate ever issued is retained permanently and is searchable (for verification, records, and reporting).
4. **Admin Side** — a back-office panel for creating, scheduling, and managing events, registrations, and certificate templates.

### 1.3 Interpretation Notes (Assumptions Called Out)
The original brief is intentionally brief. This PRD assumes:
- "Lifetime DB searchable" = a permanent archive (no auto-deletion) of events, participants, and issued certificates, with a search/verification interface for looking up a certificate by name, event, date, or certificate ID.
- "Automatic certificate generation given an event" = once an event is marked complete (or a participant's attendance is confirmed), the system generates a personalized certificate from a template without an admin manually creating each one.
- "Admin side for event scheduling" = a role-gated dashboard for creating events, setting dates/times, managing capacity, and monitoring registrations/attendance.

If your professor has a different intent for any of these, adjust Sections 6 and 9 accordingly before development starts.

---

## 2. Problem Statement
Organizations like MRSP that run recurring events (webinars, trainings, seminars, workshops,
competitions) typically handle registration, attendance tracking, and certificate issuance through
disconnected tools (spreadsheets, manual Canva/Word certificates, email blasts). This is slow,
error-prone, and leaves no easy way for a participant or third party to verify that a certificate is
genuine, or for the organization to look up historical participation years later.

---

## 3. Goals & Objectives

### 3.1 Objectives
- O1: Allow participants to discover, register, and check in to events online.
- O2: Eliminate manual certificate creation by auto-generating certificates from templates.
- O3: Preserve a permanent, queryable record of all events and issued certificates.
- O4: Give admins a single dashboard to schedule events and oversee the full lifecycle.

### 3.2 Success Metrics
| Metric | Target |
|---|---|
| Time to issue certificates after event ends | ≤ 5 minutes for a batch, fully automated |
| Certificate verification lookup time | < 3 seconds per query |
| % of certificates generated without manual edits | ≥ 95% |
| Admin can schedule a new event in | ≤ 5 minutes, no dev involvement |
| Historical record availability | 100% of past events retrievable indefinitely |

---

## 4. Scope

### 4.1 In Scope
- Public event listing, detail pages, registration, and attendance check-in
- Certificate template creation and automatic PDF generation
- Certificate verification/search portal (public + admin)
- Admin panel: event CRUD, scheduling, registration/attendance management, template management, basic analytics
- Role-based access (Super Admin, Organizer, Participant)
- Email notifications (registration confirmation, certificate delivery)

### 4.2 Out of Scope (v1)
- Payment processing / paid ticketing
- Native mobile apps (web responsive only)
- Multi-language / i18n support
- Integration with third-party LMS or video-conferencing APIs (e.g., auto-tracking Zoom attendance)
- Social login (Google/Facebook OAuth) — nice-to-have, not required

---

## 5. User Roles & Personas

| Role | Description | Key Needs |
|---|---|---|
| **Super Admin** | Owns the platform; manages admin accounts and global settings | Full control, audit visibility |
| **Event Organizer (Admin)** | Creates/schedules events, manages templates and attendance | Fast event setup, reliable cert generation |
| **Participant** | Registers, attends, receives certificate | Easy signup, fast cert delivery, proof of attendance |
| **Verifier (Public/Guest)** | Employer, school, or third party checking a certificate's authenticity | Quick, trustworthy lookup, no login required |

---

## 6. Functional Requirements

Priority key: **P0** = must-have, **P1** = should-have, **P2** = nice-to-have.

### 6.1 Module A — Event Platform (Public-Facing)

| ID | Requirement | Priority |
|---|---|---|
| FR-A1 | Users can browse a list/grid of upcoming and past events with filters (category, date, mode: online/in-person) | P0 |
| FR-A2 | Event detail page shows description, schedule, venue/link, speaker(s), capacity, and remaining slots | P0 |
| FR-A3 | Users can create an account and/or register as a guest for an event | P0 |
| FR-A4 | On successful registration, system sends a confirmation email with a QR code / e-ticket | P0 |
| FR-A5 | Attendance can be marked via QR code scan at check-in, or manually by an organizer | P0 |
| FR-A6 | Participants have a personal dashboard listing events registered for, attended, and certificates earned | P1 |
| FR-A7 | Site is responsive across desktop and mobile viewports | P0 |
| FR-A8 | Waitlist activates automatically when an event reaches capacity | P2 |

### 6.2 Module B — Automatic Certificate Generation

| ID | Requirement | Priority |
|---|---|---|
| FR-B1 | System automatically generates a certificate per participant once attendance is confirmed and the event is marked complete | P0 |
| FR-B2 | Admins can create/upload certificate templates with placeholder fields (name, event title, date, hours/duration, signatory) | P0 |
| FR-B3 | Each certificate gets a unique certificate number and a QR code linking to its verification page | P0 |
| FR-B4 | Certificates are generated as PDF, downloadable by the participant, and auto-emailed | P0 |
| FR-B5 | Admin can trigger bulk generation for all confirmed attendees of an event in one action | P0 |
| FR-B6 | Multiple template types are supported (Participation, Completion, Appreciation, Speaker) and mapped per event | P1 |
| FR-B7 | Regeneration/reissue of a single certificate is possible if participant details were corrected | P1 |

### 6.3 Module C — Lifetime Searchable Database

| ID | Requirement | Priority |
|---|---|---|
| FR-C1 | All events, participants, registrations, and certificates are retained permanently; no automatic purging | P0 |
| FR-C2 | Public search/verification page: look up a certificate by certificate number, participant name, or event name | P0 |
| FR-C3 | Verification result shows validity status + core details (name, event, date) without exposing sensitive personal data | P0 |
| FR-C4 | Admin-side advanced search across all historical events/participants/certificates with filters (date range, event, status) | P0 |
| FR-C5 | Search results are exportable (CSV) for reporting purposes | P1 |
| FR-C6 | Any record deletion is a soft-delete with an audit trail — never a hard delete | P1 |

### 6.4 Module D — Admin Panel & Event Scheduling

| ID | Requirement | Priority |
|---|---|---|
| FR-D1 | Admin login is role-gated (Super Admin, Organizer) with authentication | P0 |
| FR-D2 | Admins can create, edit, and cancel events (title, description, date/time, venue/link, capacity, banner) | P0 |
| FR-D3 | Calendar view of scheduled events to spot date/time conflicts | P1 |
| FR-D4 | Admins can view, approve/reject, and export the registration list for an event | P0 |
| FR-D5 | Admins can manage attendance (check-in list, manual override, mark no-shows) | P0 |
| FR-D6 | Admins can manage certificate templates and trigger generation (linked to Module B) | P0 |
| FR-D7 | Dashboard shows key stats: registrations, attendance rate, certificates issued, per event and overall | P1 |
| FR-D8 | Super Admin can manage other admin/organizer accounts and permissions | P1 |
| FR-D9 | System sends automated email reminders before an event starts | P2 |

---

## 7. Non-Functional Requirements

| Category | Requirement |
|---|---|
| **Security** | Passwords hashed (e.g., bcrypt); HTTPS everywhere; role-based access control; certificate verification page must not leak emails/contact info |
| **Performance** | Public pages load in < 2s on average connection; certificate batch generation for 200 participants completes in < 2 minutes |
| **Scalability** | Architecture should handle growth in event/participant volume without redesign (e.g., paginated queries, indexed search fields) |
| **Availability** | Target 99% uptime if deployed for real use; graceful error handling on outages |
| **Data Integrity & Retention** | "Lifetime" data must be backed up regularly; no feature may hard-delete historical records |
| **Usability** | Registration and certificate download flows should require no training; admin panel should be usable without a manual |
| **Accessibility** | Reasonable adherence to WCAG basics (contrast, alt text, keyboard navigation) |
| **Auditability** | All admin actions (event edits, certificate reissues, deletions) are logged with actor and timestamp |
| **Data Privacy** | Personal data (names, emails) handled per applicable privacy regulations (e.g., Data Privacy Act of 2012 in the Philippines, if applicable to your deployment) |

---

## 8. Key User Flows

**Flow 1 — Participant Journey**
Browse events → Register → Receive confirmation + QR → Attend & check in → Event marked complete by admin → Certificate auto-generated → Participant notified by email → Downloads certificate from dashboard.

**Flow 2 — Admin Creates & Runs an Event**
Log in to admin panel → Create event (details, schedule, capacity) → Publish → Monitor registrations → Run check-in on event day → Mark event complete → Trigger/confirm bulk certificate generation → Review dashboard stats.

**Flow 3 — Third-Party Verifies a Certificate**
Visit public verification page → Enter certificate number or scan QR → System looks up "lifetime" database → Displays validity + basic details.

---

## 9. Data Model (High-Level Entities)

| Entity | Key Fields |
|---|---|
| **User** | id, name, email, password_hash, role (super_admin / organizer / participant) |
| **Event** | id, title, description, start_datetime, end_datetime, venue/mode, capacity, banner_url, status (draft/published/completed/cancelled) |
| **Registration** | id, user_id, event_id, registered_at, status (registered/waitlisted/cancelled) |
| **Attendance** | id, registration_id, check_in_time, method (QR/manual) |
| **CertificateTemplate** | id, name, event_type, file/layout, field_mappings |
| **Certificate** | id, user_id, event_id, template_id, certificate_number (unique), issue_date, file_url, verification_code |
| **AuditLog** | id, actor_id, action, target_entity, target_id, timestamp |

*A simple ER diagram should be drawn from this table during the design phase — happy to generate one if useful.*

---

## 10. Certificate Generation Workflow (Detail)

1. Admin marks an event as **Completed**.
2. System filters registrations with confirmed **Attendance**.
3. For each attendee, system merges their data into the assigned **CertificateTemplate** (name, event title, date, duration/hours).
4. System assigns a unique **certificate number** and generates a **QR code** pointing to that certificate's verification URL.
5. Certificate is rendered as a **PDF** and stored (file storage/bucket).
6. Certificate record is written to the database (permanent, part of the lifetime archive).
7. Email is sent to the participant with the certificate attached/linked.
8. Certificate becomes immediately visible in the participant's dashboard and searchable via the verification portal.

---

## 11. High-Level System Architecture

- **Frontend:** Web app (public site + admin dashboard), responsive
- **Backend:** REST (or GraphQL) API handling auth, events, registrations, certificates
- **Database:** Relational DB (PostgreSQL/MySQL) for structured records; indexed fields for search performance
- **File Storage:** Object storage (e.g., S3-compatible or local disk for a course project) for certificate PDFs and templates
- **Certificate Rendering Engine:** HTML-to-PDF or PDF templating library (e.g., WeasyPrint, ReportLab, xhtml2pdf)
- **Email Service:** SMTP or a transactional email provider (e.g., SendGrid) for confirmations and certificate delivery
- **Auth:** Session or JWT-based authentication with role checks

---

## 12. Suggested Tech Stack

Locked to FastAPI, based on confirmed hands-on experience.

| Layer | Choice |
|---|---|
| Backend | FastAPI |
| Data Validation / Schemas | Pydantic (also doubles as request/response models) |
| Database | PostgreSQL (or SQLite for local dev) via SQLAlchemy / SQLModel |
| Frontend | Jinja2 templates (simplest, server-rendered) or a separate React/Vue frontend consuming the FastAPI JSON API |
| PDF Generation | WeasyPrint or ReportLab |
| Background Jobs (bulk certificate generation) | FastAPI `BackgroundTasks` (simple) or Celery + Redis (more robust for larger batches) |
| Auth | `fastapi-users`, or hand-rolled JWT/OAuth2 using FastAPI's built-in security utilities |
| Admin Panel | **Trade-off to note:** FastAPI has no built-in admin site like Django's. Use `sqladmin` or `fastapi-admin` for a quick auto-generated admin UI, or build Module D's admin dashboard as custom API endpoints + frontend views |
| Hosting (student-friendly) | Render / Railway / Fly.io |

Both options stay within the Python ecosystem. Option A (Django) gets you further faster since its built-in admin and auth system directly support Module D (Admin Panel & Event Scheduling); Option B gives more manual control if you'd rather build the admin UI yourself.

---

## 13. Assumptions & Constraints
- Attendance confirmation (QR check-in or manual admin marking) is the trigger for certificate eligibility — no third-party attendance-tracking integration is assumed.
- "Lifetime" is treated as "permanently retained by the system," not tied to a specific number of years.
- Single organization/tenant system (not a multi-tenant SaaS) unless your professor specifies otherwise.
- Certificate design (visual branding) is created by the team; the system only handles templating and merge logic.

---

## 14. Risks & Mitigations

| Risk | Mitigation |
|---|---|
| Certificate template rendering breaks with special characters/long names | Test with edge-case names early; enforce reasonable field length limits |
| Database grows large over time, slowing search | Add indexes on searchable fields (name, cert number, event) from the start |
| Fraudulent/duplicate certificate claims | Unique certificate numbers + QR verification page as the source of truth |
| Bulk generation timing out for large events | Process generation as a background job/queue rather than a blocking request |

---

## 15. Suggested Development Phases

1. **Phase 1:** Requirements finalization, wireframes, data model, ERD
2. **Phase 2:** Core event platform (browse, register, check-in)
3. **Phase 3:** Certificate template system + automatic generation
4. **Phase 4:** Lifetime database search/verification portal
5. **Phase 5:** Admin panel (scheduling, management, dashboard)
6. **Phase 6:** Testing, deployment, documentation, defense/demo prep

---

## 16. Appendix — Glossary
- **PRD:** Product Requirements Document
- **RBAC:** Role-Based Access Control
- **QR Code:** Quick Response code, used here for check-in and certificate verification
- **Soft Delete:** Marking a record as inactive/hidden rather than physically removing it from the database
