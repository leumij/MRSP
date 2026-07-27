# MRSP-EMP — MRSP Event Management Platform

A web platform for discovering MRSP (Mechatronics and Robotics Society of the Philippines)
events, registering for them, and earning certificates.

> **Status: frontend prototype.** The pages are real and navigable, but every action that would need a
> server (sign in, sign up, register, release certificates) is a placeholder — see
> [TODO Flash](#todo-flash) below. There is no database yet; the app runs on hardcoded mock data.

---

## Stack

| Layer | Tech | Where |
|---|---|---|
| Backend | FastAPI (Python 3.11+), served by uvicorn | `src/system/` |
| Templates | Jinja2, server-rendered | `templates/` |
| Interactivity | Alpine.js (via CDN — no Node, no build step) | `static/js/main.js` |
| Styling | Plain CSS, one file, token-based | `static/css/main.css` |
| Certificates | Pillow (draft, not yet wired to the app) | `src/system/services/` |
| Tooling | `uv` for deps, Alembic scaffolded for migrations | `pyproject.toml` |

---

## Getting started

Requires [uv](https://docs.astral.sh/uv/) and Python 3.11+.

```bash
git clone <repo-url>
cd MRSP-event-platform/mrsp-emp    # the app lives in the mrsp-emp/ subfolder
uv sync                 # install dependencies
cp .env.example .env     # currently empty; no vars required yet

uv run uvicorn src.system.main:app --reload
```

Open **http://127.0.0.1:8000**.

`--reload` restarts the server on Python edits. Template/CSS/JS changes just need a browser refresh.

---

## Pages

| URL | What it is |
|---|---|
| `/` | Landing page — hero + event discovery strip (client-side category filter) |
| `/login` | Sign in, plus a temporary "Preview as: Organizer / Participant" switcher |
| `/signup` | Create account, with full client-side validation |
| `/forgot-password` | Password reset request |
| `/admin` | Organizer dashboard — placeholder for now |
| `/discover` | Participant event browser — placeholder for now |
| `/health` | JSON uptime check |

---

## Project layout

```
src/system/          Backend (Python)
├─ main.py           App entry point — mounts /static, includes routers
├─ config.py         All filesystem paths, via Pydantic settings
├─ mock_data.py      Fake events/colleges/accounts (read-only, resets on restart)
├─ api/pages.py      Page routes — rendering only, no business logic
└─ services/         Business logic (only certification_service.py exists so far)

templates/           Jinja2 HTML
├─ base.html         Skeleton every page extends
├─ components/       navbar, footer, event_card, todo_flash
├─ public/           Landing + placeholder pages
└─ auth/             login, signup, forgot-password

static/              CSS, JS, fonts, images
storage/             Generated certificate PDFs (output)
```

Many files under `src/system/` and `templates/` are **empty scaffolds** pre-created for the full
system. `DOCUMENTATION.md` §13 lists the intended purpose of each one — check there before adding
a new file.

---

## TODO Flash

The core convention of this prototype. Any action that would need a real backend does **not** fake
success. It calls a shared Alpine store function that pops a dev-styled toast naming the REST route
it should call, and logs it in an activity drawer:

```html
<button @click="$store.todo.flash('Sign in user', 'POST /api/auth/login', '{ email, password }')">
  Sign In
</button>
```

**Rule of thumb:** real data or logic → flash. Pure navigation (links, modals, tabs, on-screen
filtering) → no flash.

When you build a backend endpoint, replace its flash with the real call.

---

## Conventions

- **`main.js` must load before Alpine** (`base.html`) — the `todo` store registers on `alpine:init`.
- **`<body x-data>` is required** — Alpine only activates directives inside an `x-data` scope.
- **`TemplateResponse(request, name, context)`** — request comes first, or you get
  `TypeError: unhashable type: 'dict'`.
- **Mock data is not storage.** Never present `mock_data.py` as real persistence.
- **To re-skin the app**, edit the design tokens at the top of `main.css` (`--primary`, `--accent`, …),
  not individual rules.
- CRLF warnings on commit are harmless on Windows.

---

## Contributing

1. Branch off `master`.
2. Match the existing patterns — reuse the CSS classes and components rather than adding new ones.
3. New actions that need a backend get a TODO Flash, not a fake success.
4. Open a PR against `master`.

---

## Where to look next

- **`DOCUMENTATION.md`** — the full developer map: every file explained, the frontend and backend
  TO-DO lists, and the backend components each feature needs.
- **`PRD.md`** (repo root) — product requirements and data model.
</content>
</invoke>
