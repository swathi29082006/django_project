# Django Course

## Run in VS Code (Windows PowerShell)

```powershell
cd path\to\django_course
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations posts
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

- Home: `/`
- About: `/about/`
- Published posts: `/posts/`
- Login: `/accounts/login/`
- Admin: `/admin/`

Create posts after logging in. A post's author is assigned from `request.user` on the server; it is not accepted from form data. Only the owner can delete their own post.

## Notes
- The `.venv` folder is intentionally not included in the ZIP; create it on your Windows computer using the commands above.
- SQLite is configured for immediate local use. The production PostgreSQL/environment-variable release checklist in the lesson notes is a deployment task, not needed to run this local starter.
- The provided `select_related("author")` is valid because Post has an author ForeignKey. A `tags` relationship was not defined in the supplied lesson, so `prefetch_related("tags")` is intentionally not used.
- Run tests with `python manage.py test`.
