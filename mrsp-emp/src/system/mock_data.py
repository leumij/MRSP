"""
Prototype-only mock data for the PUP-EMP frontend.

NOTE: This is NOT a database. It is a static, in-memory seed used purely so the
landing page and demo flows feel alive. In the real system this data comes from
the FastAPI backend + database. Nothing here persists or mutates between requests.
"""

# ---------------------------------------------------------------------------
# Category pills shown on the landing "Discover" strip.
# `slug` is used for client-side filtering later; `label` is what the user sees.
# ---------------------------------------------------------------------------
CATEGORIES = [
    {"slug": "academic", "label": "Academic"},
    {"slug": "org-events", "label": "Org Events"},
    {"slug": "seminars", "label": "Seminars & Webinars"},
    {"slug": "sports", "label": "Sports & Wellness"},
    {"slug": "culture", "label": "Culture & Arts"},
    {"slug": "student-council", "label": "Student Council"},
]

# ---------------------------------------------------------------------------
# A handful of realistic PUP events for the Discover strip.
# `mode` is one of: onsite | online | hybrid
# `approval` is one of: open | approval | invite | closed
# ---------------------------------------------------------------------------
EVENTS = [
    {
        "id": 1,
        "title": "AI in Public Administration Webinar",
        "category": "seminars",
        "category_label": "Seminars & Webinars",
        "date_label": "Aug 14, 2026 · 1:00 PM",
        "mode": "online",
        "is_free": True,
        "price": None,
        "approval": "open",
        "organizer": "Prof. Elena Marquez",
        "organizer_initials": "EM",
        "going": 128,
        "accent": "#7A0C2A",
    },
    {
        "id": 2,
        "title": "PUP Student Council Freshmen Orientation",
        "category": "student-council",
        "category_label": "Student Council",
        "date_label": "Aug 20, 2026 · 8:00 AM",
        "mode": "onsite",
        "is_free": True,
        "price": None,
        "approval": "open",
        "organizer": "PUP Central Student Council",
        "organizer_initials": "SC",
        "going": 542,
        "accent": "#F0B429",
    },
    {
        "id": 3,
        "title": "College of Engineering Research Colloquium",
        "category": "academic",
        "category_label": "Academic",
        "date_label": "Sep 03, 2026 · 9:00 AM",
        "mode": "hybrid",
        "is_free": False,
        "price": "150",
        "approval": "approval",
        "organizer": "College of Engineering",
        "organizer_initials": "CE",
        "going": 76,
        "accent": "#5A0920",
    },
    {
        "id": 4,
        "title": "Intramurals Opening Ceremony",
        "category": "sports",
        "category_label": "Sports & Wellness",
        "date_label": "Sep 12, 2026 · 3:00 PM",
        "mode": "onsite",
        "is_free": True,
        "price": None,
        "approval": "open",
        "organizer": "PUP Sports Development Office",
        "organizer_initials": "SD",
        "going": 890,
        "accent": "#7A0C2A",
    },
    {
        "id": 5,
        "title": "Sining Lahi: Culture & Arts Night",
        "category": "culture",
        "category_label": "Culture & Arts",
        "date_label": "Sep 25, 2026 · 6:00 PM",
        "mode": "onsite",
        "is_free": False,
        "price": "100",
        "approval": "approval",
        "organizer": "PUP Center for Culture and the Arts",
        "organizer_initials": "CA",
        "going": 213,
        "accent": "#F0B429",
    },
]

# ---------------------------------------------------------------------------
# Mock accounts used by the prototype-only "Preview as" role switcher.
# ---------------------------------------------------------------------------
MOCK_ORGANIZER = {
    "name": "Prof. Elena Marquez",
    "email": "e.marquez@pup.edu.ph",
    "role": "organizer",
    "initials": "EM",
}

MOCK_PARTICIPANT = {
    "name": "Juan Dela Cruz",
    "email": "juan.delacruz@iskolarngbayan.pup.edu.ph",
    "role": "participant",
    "initials": "JD",
}

# ---------------------------------------------------------------------------
# Phase 3.1 — the Admin Dashboard for the mock Organizer above.
#
# `status` is one of: draft | published | ongoing | completed
# `pending` only means anything for events whose `approval` is "approval".
# ---------------------------------------------------------------------------
ORGANIZER_EVENTS = [
    {
        "id": 1,
        "title": "AI in Public Administration Webinar",
        "category_label": "Seminars & Webinars",
        "date_label": "Aug 14, 2026 · 1:00 PM",
        "status": "published",
        "approval": "open",
        "registrants": 128,
        "pending": 0,
        "accent": "#7A0C2A",
    },
    {
        "id": 3,
        "title": "College of Engineering Research Colloquium",
        "category_label": "Academic",
        "date_label": "Sep 03, 2026 · 9:00 AM",
        "status": "published",
        "approval": "approval",
        "registrants": 76,
        "pending": 9,
        "accent": "#5A0920",
    },
    {
        "id": 6,
        "title": "Data Ethics Workshop for Public Servants",
        "category_label": "Seminars & Webinars",
        "date_label": "Jul 17, 2026 · 10:00 AM",
        "status": "ongoing",
        "approval": "approval",
        "registrants": 54,
        "pending": 3,
        "accent": "#F0B429",
    },
    {
        "id": 7,
        "title": "Thesis Writing Bootcamp (Session 2)",
        "category_label": "Academic",
        "date_label": "Oct 02, 2026 · 1:30 PM",
        "status": "draft",
        "approval": "open",
        "registrants": 0,
        "pending": 0,
        "accent": "#7A0C2A",
    },
    {
        "id": 8,
        "title": "Public Administration Alumni Homecoming",
        "category_label": "Org Events",
        "date_label": "Jun 28, 2026 · 5:00 PM",
        "status": "completed",
        "approval": "closed",
        "registrants": 214,
        "pending": 0,
        "accent": "#5A0920",
    },
]

# Human labels for the four event statuses (keys match `status` above).
EVENT_STATUS_LABELS = {
    "draft": "Draft",
    "published": "Published",
    "ongoing": "Ongoing",
    "completed": "Completed",
}


def organizer_stats(events=None) -> dict:
    """Derive the dashboard's four overview cards from the organizer's events.

    Computed rather than hard-coded so the cards can never drift out of sync
    with the list rendered right below them.
    """
    events = ORGANIZER_EVENTS if events is None else events
    return {
        # "Upcoming" = live to participants but not yet finished.
        "upcoming": sum(1 for e in events if e["status"] in ("published", "ongoing")),
        "registrants": sum(e["registrants"] for e in events),
        "pending": sum(e["pending"] for e in events),
        # Certificates are only releasable once an event is completed.
        "certificates": sum(
            e["registrants"] for e in events if e["status"] == "completed"
        ),
    }


# College / campus options for the sign-up form select.
COLLEGES = [
    "College of Accountancy and Finance",
    "College of Architecture, Design and the Built Environment",
    "College of Arts and Letters",
    "College of Business Administration",
    "College of Communication",
    "College of Computer and Information Sciences",
    "College of Education",
    "College of Engineering",
    "College of Human Kinetics",
    "College of Law",
    "College of Political Science and Public Administration",
    "College of Science",
    "College of Social Sciences and Development",
    "College of Tourism, Hospitality and Transportation Management",
]
