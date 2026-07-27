/* ==========================================================================
   PUP-EMP — Frontend behavior (Alpine.js)
   --------------------------------------------------------------------------
   The single most important primitive here is the "TODO Flash" system. In this
   frontend-only prototype, any action that would need a real backend call
   (sign in, create event, register, release certificates, ...) must instead:

     1. pop a dev-styled toast naming the action + a suggested REST route, and
     2. append that action to a persistent "TODO Activity Log" drawer, so the
        whole list of things needing backend wiring can be reviewed later.

   Usage from any template:
     <button @click="$store.todo.flash(
        'Sign in user', 'POST /api/auth/login', '{ email, password }')">
   Pure navigation (links, opening the drawer, switching tabs) must NOT flash.
   ========================================================================== */

document.addEventListener("alpine:init", () => {
  Alpine.store("todo", {
    entries: [],          // every placeholder action fired this session
    toasts: [],           // currently-visible toasts
    logOpen: false,       // is the Activity Log drawer open?
    _id: 0,

    /**
     * Fire a TODO placeholder.
     * @param {string} action  Plain-language name, e.g. "Sign in user"
     * @param {string} route   Suggested REST route, e.g. "POST /api/auth/login"
     * @param {string} payload Optional payload hint, e.g. "{ email, password }"
     */
    flash(action, route = "", payload = "") {
      const id = ++this._id;
      const time = new Date().toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit",
      });
      const entry = { id, action, route, payload, time };

      // Log it permanently (for the session) ...
      this.entries.unshift(entry);
      // ... and show a transient toast that auto-dismisses.
      this.toasts.push(entry);
      setTimeout(() => this.dismiss(id), 4500);
    },

    dismiss(id) {
      this.toasts = this.toasts.filter((t) => t.id !== id);
    },

    toggleLog() {
      this.logOpen = !this.logOpen;
    },

    clear() {
      this.entries = [];
    },
  });
});

/* --------------------------------------------------------------------------
   FastAPI sends a string detail for our own errors, but a list of field objects
   for 422s — flatten both into one line. Shared by the auth forms below.
   -------------------------------------------------------------------------- */
function apiErrorText(data) {
  const detail = data && data.detail;
  if (typeof detail === "string") return detail;
  if (Array.isArray(detail)) return detail.map((e) => e.msg).join(", ");
  return "Something went wrong.";
}

/* --------------------------------------------------------------------------
   Sign-up form validation (client-side only).
   Returned object is bound with x-data on the signup form.
   -------------------------------------------------------------------------- */
function signupForm() {
  return {
    fullName: "",
    email: "",
    institutionId: "",
    college: "",
    password: "",
    confirm: "",
    terms: false,
    touched: {},
    serverError: "",
    submitting: false,

    touch(field) {
      this.touched[field] = true;
    },

    get emailValid() {
      return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(this.email);
    },
    get passwordValid() {
      return this.password.length >= 8;
    },
    get confirmValid() {
      return this.confirm.length > 0 && this.confirm === this.password;
    },
    get formValid() {
      return (
        this.fullName.trim().length > 1 &&
        this.emailValid &&
        this.college !== "" &&
        this.passwordValid &&
        this.confirmValid &&
        this.terms
      );
    },

    async submitForm() {
      this.serverError = "";
      this.submitting = true;

      try {
        const res = await fetch("/api/auth/signup", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            full_name: this.fullName.trim(),
            email: this.email.trim(),
            institution_id: this.institutionId.trim() || null,
            college: this.college,
            password: this.password,
          }),
        });

        const data = await res.json();

        if (!res.ok) {
          this.serverError = apiErrorText(data);
          return;
        }

        window.location.href = "/login";
      } catch (err) {
        this.serverError = "Network error. Please try again.";
      } finally {
        this.submitting = false;
      }
    }
  };
}

/* --------------------------------------------------------------------------
   Sign-in form. Bound with x-data on the login form.
   -------------------------------------------------------------------------- */
function loginForm() {
  return {
    email: "",
    password: "",
    serverError: "",
    submitting: false,

    get formValid() {
      return this.email.trim().length > 0 && this.password.length > 0;
    },

    async submitForm() {
      this.serverError = "";
      this.submitting = true;

      try {
        const res = await fetch("/api/auth/login", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            email: this.email.trim(),
            password: this.password,
          }),
        });

        const data = await res.json();

        if (!res.ok) {
          this.serverError = apiErrorText(data);
          return;
        }

        // Destination comes from the role the server returned, not a UI toggle.
        window.location.href = data.role === "Organizer" ? "/admin" : "/discover";
      } catch (err) {
        this.serverError = "Network error. Please try again.";
      } finally {
        this.submitting = false;
      }
    }
  };
}