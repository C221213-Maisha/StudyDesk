<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/logo-dark.svg">
  <img src="docs/assets/logo-light.svg" alt="StudyDesk" width="400">
</picture>

<p><b>A study planner for university students.</b><br>
Your class schedule, study files, practice quizzes and deadlines,<br>
together in one calm place, on your phone or computer.</p>

<img src="docs/assets/badge-django.svg" alt="Built with Django 5.1">
<img src="docs/assets/badge-python.svg" alt="Python 3.10 or later">
<img src="docs/assets/badge-gemini.svg" alt="Quizzes by Google Gemini">
<img src="docs/assets/badge-theme.svg" alt="Light and dark mode">
<img src="docs/assets/badge-devices.svg" alt="Works on phone and desktop">
<img src="docs/assets/badge-email.svg" alt="Class reminders by email">

<p>
<a href="#why-studydesk">Why</a> &nbsp;&middot;&nbsp;
<a href="#what-it-does">What it does</a> &nbsp;&middot;&nbsp;
<a href="#quick-start">Quick start</a> &nbsp;&middot;&nbsp;
<a href="#a-look-inside">A look inside</a> &nbsp;&middot;&nbsp;
<a href="#for-developers">For developers</a> &nbsp;&middot;&nbsp;
<a href="#credits">Credits</a>
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/demo-dark.svg">
  <img src="docs/assets/demo-light.svg" alt="The StudyDesk dashboard filling in with today's classes and upcoming deadlines, and a goal being ticked off" width="880">
</picture>

</div>

<br>

## <img src="docs/assets/icons/question.svg" width="22" align="top"> What is StudyDesk?

StudyDesk is a website that keeps a student's semester in one place. You add your weekly classes once, keep your notes and slides in folders, turn any PDF into a short practice quiz, and track assignments and exams as goals with deadlines.

Every time you open it, the dashboard shows today's classes, what is due next and your latest files. A reminder email arrives 15 minutes before each class.

> [!NOTE]
> A full walkthrough with screenshots of every step is in [Project Walkthrough.pdf](Project%20Walkthrough.pdf).

<br>

## <img src="docs/assets/icons/target.svg" width="22" align="top"> Why StudyDesk?

Most students keep their semester in five places at once: a timetable photo, a notes app, a drive folder, a chat group and their memory. Things get lost between them.

| | Scattered apps and notes | StudyDesk |
|---|---|---|
| <img src="docs/assets/icons/layers.svg" width="18" align="top"> **One place** | Timetable, files and deadlines live in different apps. | Classes, files, quizzes and goals sit together and link to each other. |
| <img src="docs/assets/icons/calendar.svg" width="18" align="top"> **Today at a glance** | You check several apps to plan the day. | The dashboard shows today's classes and what is due next as soon as you log in. |
| <img src="docs/assets/icons/bell.svg" width="18" align="top"> **Reminders** | Easy to forget a class that moved or a room change. | An email reminder arrives 15 minutes before each class. |
| <img src="docs/assets/icons/repeat.svg" width="18" align="top"> **Study, not just store** | Notes are read once and forgotten. | Turn any PDF into a quiz and test yourself, one of the most effective ways to remember. |
| <img src="docs/assets/icons/goal.svg" width="18" align="top"> **Deadlines you can see** | Due dates hide in messages and emails. | Every goal shows "Due tomorrow", "Due in 4 days" or "Overdue", soonest first. |
| <img src="docs/assets/icons/phone.svg" width="18" align="top"> **Any device** | Some tools only work well on a computer. | Works the same on a phone, with light and dark mode. |

<br>

## <img src="docs/assets/icons/book.svg" width="22" align="top"> What it does

| | Tool | What you get |
|---|---|---|
| <img src="docs/assets/icons/layers.svg" width="22"> | **Dashboard** | Today's classes, upcoming deadlines with your progress, your latest files, and counts of classes, goals, files and quizzes. |
| <img src="docs/assets/icons/calendar.svg" width="22"> | **Class schedule** | Your week from Friday to Thursday, grouped by day and sorted by time, with room and teacher. Today is highlighted. |
| <img src="docs/assets/icons/folder.svg" width="22"> | **Study files** | Folders and files like a drive. Upload with a button or by dragging a file onto the list, rename and delete folders, download files. |
| <img src="docs/assets/icons/quiz.svg" width="22"> | **Practice quizzes** | Choose "Make a quiz" next to any PDF to get five multiple-choice questions about it. Your score and the right answers appear as soon as you submit, and you can try again. |
| <img src="docs/assets/icons/goal.svg" width="22"> | **Goals** | Assignments and exams with due dates. Tick them off as you go and watch your progress bar fill. |
| <img src="docs/assets/icons/lightbulb.svg" width="22"> | **Study methods** | Short, plain guides to eight proven methods, such as the Pomodoro Technique, Active Recall and Spaced Repetition. |
| <img src="docs/assets/icons/moon.svg" width="22"> | **Light and dark mode** | A switch on every page. Until you choose, the site follows your device's setting, and it remembers your choice. |

<br>

## <img src="docs/assets/icons/rocket.svg" width="22" align="top"> Quick start

1. **Create an account** with your name and email.
2. **Add your classes.** Choose **Add class**, then the course, day, start time, room and teacher. Do this once for each class in your week.
3. **Upload your notes.** Open **Study files**, make a folder for each course, and drag your slides and PDFs in.
4. **Make a quiz.** Next to any PDF, choose **Make a quiz**. Answer the five questions and check your score.
5. **Add your deadlines** as goals, and tick them off when they are done.

> [!TIP]
> Quizzes work on PDFs that contain real text. A scanned page saved as a picture has no text to read, so StudyDesk will say so instead of making a quiz.

<br>

## <img src="docs/assets/icons/palette.svg" width="22" align="top"> A look inside

<table>
<tr>
<td colspan="2"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/screens/home-dark.png"><img src="docs/screens/home-light.png" alt="StudyDesk home page"></picture><p align="center"><sub>Home page</sub></p></td>
</tr>
<tr>
<td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/screens/dashboard-dark.png"><img src="docs/screens/dashboard-light.png" alt="Dashboard with today's classes, recent files and upcoming goals"></picture><p align="center"><sub>Dashboard</sub></p></td>
<td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/screens/schedule-dark.png"><img src="docs/screens/schedule-light.png" alt="Weekly class schedule grouped by day with today highlighted"></picture><p align="center"><sub>Class schedule, with today highlighted</sub></p></td>
</tr>
<tr>
<td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/screens/files-dark.png"><img src="docs/screens/files-light.png" alt="Study files in a folder, with Make a quiz next to a PDF"></picture><p align="center"><sub>Study files</sub></p></td>
<td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/screens/quiz-dark.png"><img src="docs/screens/quiz-light.png" alt="Quiz results showing a score of 3 out of 5 with the right answers marked"></picture><p align="center"><sub>Quiz results</sub></p></td>
</tr>
<tr>
<td colspan="2" align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/screens/mobile-dark.png"><img src="docs/screens/mobile-light.png" alt="Dashboard on a phone" width="260"></picture><p align="center"><sub>On a phone. Every screenshot here switches with your GitHub light or dark theme.</sub></p></td>
</tr>
</table>

<br>

---

<br>

## <img src="docs/assets/icons/code.svg" width="22" align="top"> For developers

Everything below is for people who run, change or deploy StudyDesk.

### Architecture

```mermaid
flowchart LR
  subgraph Browser
    UI["templates/ + static/<br>base.css, theme.js"]
  end
  subgraph Django["Django (study_management)"]
    M["main<br>home, dashboard, study methods"]
    U["users<br>accounts and log-in"]
    S["create_schedule<br>classes and reminders"]
    R["study_repository<br>folders and files"]
    Q["quiz<br>PDF to quiz"]
    G["goals<br>deadlines"]
  end
  DB[("SQLite")]
  MEDIA[("media/<br>uploaded files")]
  GEM["Google Gemini API"]
  SMTP["Gmail SMTP"]
  UI --> M & U & S & R & Q & G
  M & U & S & R & Q & G --> DB
  R --> MEDIA
  Q -- "text of the PDF" --> GEM
  S -- "reminder email" --> SMTP
```

| Path | Role |
|---|---|
| `main/` | Home page, dashboard and study methods. `main/templatetags/ui.py` holds the built-in icons, the logo, due-date labels and the theme switch. |
| `users/` | A custom user model that logs in with email, plus sign-up, log-in and log-out. |
| `create_schedule/` | Weekly classes. `reminders.py` finds classes starting in the next 15 minutes and emails their owners. |
| `study_repository/` | Folders and file uploads. `open_file` sends a file only to the student who uploaded it. |
| `quiz/` | `ai_quiz.py` reads the PDF and asks Gemini for a quiz; the views let you take it and see your score. |
| `goals/` | Goals with due dates and a done tick that saves without reloading the page. |
| `templates/`, `static/css/base.css`, `static/js/theme.js` | Shared layout, all styles, and the light/dark switch. No outside scripts; the only outside service is Google Fonts. |
| `docs/` | README artwork and screenshots. `docs/make_assets.py` rebuilds the artwork. |

<details>
<summary><b>How practice quizzes are made</b></summary>
<br>

1. `extract_pdf_text()` reads the PDF's text with pypdf and keeps the first 14,000 characters. A PDF with no text layer gets a clear error message.
2. `generate_quiz_questions()` sends that text to Gemini (`gemini-3.5-flash`) and asks for exactly five questions as strict JSON, each with one correct answer.
3. The answer is checked before anything is saved: at least one question, four choices for each, and exactly one correct choice. Anything else is rejected with a message instead of a broken quiz.
4. Busy or rate-limited replies from Gemini are retried up to three times, waiting 1, 2 and then 4 seconds.
5. The quiz, its questions and choices are saved together, so a failure never leaves half a quiz behind.

Only the text of the chosen PDF is sent, and only when someone presses **Make a quiz**.

</details>

<details>
<summary><b>How class reminders work</b></summary>
<br>

- When the site runs with `python manage.py runserver`, a background job (APScheduler) checks every 60 seconds for classes that start within the next 15 minutes and emails each owner once per day.
- On a host that serves Django another way (such as PythonAnywhere), that background job does not start. Run the same check as a scheduled task instead:
  ```bash
  python manage.py send_class_reminders
  ```
- Times use `TIME_ZONE = 'Asia/Dhaka'` in `study_management/settings.py`. Change it if your classes are in another time zone.

</details>

### Run it on your computer

```bash
python -m venv venv
venv\Scripts\activate              # macOS or Linux: source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env             # macOS or Linux: cp .env.example .env
```

Fill in `.env` (see the table below), then:

```bash
python manage.py migrate
python manage.py runserver         # open http://127.0.0.1:8000
```

### Settings

Every secret lives in `.env` next to `manage.py`. It is listed in `.gitignore` and must never be uploaded.

| Setting | Meaning |
|---|---|
| `DJANGO_SECRET_KEY` | Required on any live site. A long random string. Make one with `python -c "import secrets; print(secrets.token_urlsafe(50))"`. |
| `DJANGO_DEBUG` | `True` on your own computer. Off by default, so a live site never shows debug pages by accident. With it off, the site will not start without a real `DJANGO_SECRET_KEY`. |
| `DJANGO_ALLOWED_HOSTS` | The site's host names, for example `studydesk.pythonanywhere.com`. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Live site only: its full address, for example `https://studydesk.pythonanywhere.com`. |
| `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` | A Gmail address and a Gmail [App Password](https://myaccount.google.com/apppasswords) (not your normal password), for class reminders. |
| `GEMINI_API_KEY` | For practice quizzes. Get a free key at [aistudio.google.com](https://aistudio.google.com). On the free tier Google may use what is sent to improve its models, so avoid uploading anything sensitive. |

### Deploy on PythonAnywhere

1. Make a free account. Your username becomes the address, for example `studydesk.pythonanywhere.com`.
2. In a **Bash console**:
   ```bash
   git clone https://github.com/YOUR-NAME/YOUR-REPO.git
   cd YOUR-REPO
   python3.13 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   nano .env          # DJANGO_SECRET_KEY, DJANGO_DEBUG=False, DJANGO_ALLOWED_HOSTS, DJANGO_CSRF_TRUSTED_ORIGINS, email and Gemini keys
   python manage.py migrate
   python manage.py collectstatic
   ```
3. **Web** tab: **Add a new web app**, **Manual configuration**, Python 3.13. Set **Source code** and **Virtualenv** to the project and `venv` folders, map the URL `/static/` to the `staticfiles` folder, and turn on **Force HTTPS**. Do **not** add a mapping for `/media/`: files must go through the owner check.
4. In the **WSGI configuration file**, replace everything with:
   ```python
   import os, sys
   path = "/home/YOUR-USERNAME/YOUR-REPO"
   if path not in sys.path:
       sys.path.insert(0, path)
   os.environ["DJANGO_SETTINGS_MODULE"] = "study_management.settings"
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
5. Press **Reload** and open your address. Start with this fresh database; never upload your local `db.sqlite3`.

On the free plan, class reminders cannot run (they need a task every minute), and quizzes only work if Google's Gemini service is on PythonAnywhere's list of allowed sites.

### Security notes

- **Secrets** come only from `.env`. Never upload `.env`, `db.sqlite3` (it holds every account) or the `media/` folder (everyone's uploaded files).
- **Passwords** are stored with Django's password hashing.
- **Every page is private to its owner.** Each view looks things up by the logged-in user, so one student's pages never show another student's classes, folders, quizzes or goals.
- **Uploaded files are private too.** They are never served from `/media/`. The only way to open or download one is `study_repository/file/<id>/`, which checks that the file belongs to the logged-in user and answers "not found" otherwise. On a host, do not add a static mapping for `/media/`.
- **Uploads cannot run code on the site.** Only PDFs, images and plain text open in the browser; every other type, such as an uploaded `.html` or `.svg` page, is always downloaded instead.
- **Changes only happen through forms with CSRF protection.** Deleting, ticking off goals and logging out only work by POST, so a link on another website cannot do any of them.
- **After log-in** you are sent back to the page you wanted, but only if it is a page on this site.
- **Pages cannot be shown inside another website's frame** (`X-Frame-Options: DENY`).
- **On the live site, the log-in and form cookies are only sent over HTTPS**, and requests for any web address not in `DJANGO_ALLOWED_HOSTS` are refused.

### Known limits

- Quizzes need a PDF with real text, and use only its first 14,000 characters.
- Reminders need the email settings, and on most hosts a scheduled task (see above).
- The week runs Friday to Thursday, as in Bangladesh, and classes repeat every week.
- Uploaded files are stored on the server's disk, so a host that wipes its disk on restart will lose them.
### Roadmap

Editing and deleting classes, reminders for goal deadlines, sharing a folder with classmates, and choosing how many questions a quiz has.

<br>

---

<br>

## <img src="docs/assets/icons/user.svg" width="22" align="top"> Credits

<table>
<tr>
<td>

**Mahfuza Maisha**<br>
<sub>Researcher and Research Mentor &middot; Creator of StudyDesk</sub>

Starts from a real problem and follows it into whatever field the solution needs.

<a href="https://mahfuza-maisha-portfolio.netlify.app/">Portfolio</a> &nbsp;&middot;&nbsp;
<a href="https://github.com/C221213-Maisha">GitHub</a> &nbsp;&middot;&nbsp;
<a href="https://linkedin.com/in/mahfuza-maisha">LinkedIn</a> &nbsp;&middot;&nbsp;
<a href="https://scholar.google.com/citations?user=zTnZHBQAAAAJ&amp;hl=en">Google Scholar</a> &nbsp;&middot;&nbsp;
<a href="https://orcid.org/0009-0001-7309-5771">ORCID</a>

</td>
</tr>
</table>

<div align="center">
<br>
<img src="docs/assets/icons/book.svg" width="16" align="top"> <sub>StudyDesk is a helper for your studies. Always check deadlines and room changes with your university.</sub>
</div>
