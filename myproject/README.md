# Clinic Tracker (UI updates)

Project updated to the "Clinic Tracker" theme — soft clinic blue and coral accents, plus light/dark modes.

Files of interest:
- `templates/base.html` — shared layout and theme toggle
- `static/css/theme.css` — clinic theme variables (dark + light), components
- `static/js/theme-toggle.js` — toggles theme and persists choice in `localStorage`
- `templates/*.html` — pages now extend `base.html` and use Clinic-tracker copy

Run locally (development):
1. Ensure virtualenv is active and dependencies installed.
2. Run the Django dev server:
```bash
python manage.py runserver
```
3. Open http://127.0.0.1:8000/ and use the theme toggle (top-right) to switch themes.

Environment / Security notes:
- The project reads `SECRET_KEY`, `DJANGO_DEBUG`, and `DJANGO_ALLOWED_HOSTS` from environment variables when available.
- For local development you can leave these unset; for production set `DJANGO_SECRET_KEY` to a strong secret, `DJANGO_DEBUG=0`, and `DJANGO_ALLOWED_HOSTS` to a comma-separated host list.


Notes:
- For production static files, run `python manage.py collectstatic` and configure your web server to serve `/static/`.
- To change colors or typography, edit `static/css/theme.css`.
- The theme is stored in `localStorage` under `sms-theme`.

If you'd like, I can add an animated switch, refine the color palette, or store preferences per user.
