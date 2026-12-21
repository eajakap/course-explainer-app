# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Flask-based web application that displays course information. The application uses a simple MVC-style architecture with Flask handling routing, view functions rendering templates, and a Course model managing course data.

## Development Environment

### Setup

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Unix/Mac
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application

```bash
python src/app.py
```

The application will be available at `http://127.0.0.1:5000`

### Running Tests

Use the `venv/` interpreter: it is the only environment with Flask installed. The system `python` and the stray `.venv/` both fail with `ModuleNotFoundError: No module named 'flask'`. Without activating, run `venv/Scripts/python.exe -m unittest discover -s tests` (Windows).

```bash
# Run all tests
python -m unittest discover -s tests

# Run a specific test file
python -m unittest tests.test_app

# Run a specific test case
python -m unittest tests.test_app.AppTestCase.test_index
```

## Architecture

### Application Structure

The application follows a modular Flask design:

- **src/app.py**: Application entry point and Flask configuration. Routes are registered using `add_url_rule()` rather than decorators, which allows views to remain decoupled from Flask.
- **src/views.py**: View functions that handle HTTP requests and return rendered templates. Views are pure functions that don't depend on Flask decorators.
- **src/models.py**: Data models (currently in-memory Course objects stored in a list). No database backend - all course data is hardcoded.
- **src/templates/**: Jinja2 HTML templates with inheritance structure (layout.html as base)
- **src/static/css/**: CSS stylesheets for the application

### Key Design Patterns

1. **Separation of concerns**: Routes (app.py), view logic (views.py), and data (models.py) are separated into distinct modules.
2. **Template inheritance**: Templates use Jinja2's extends/block pattern with layout.html as the base template.
3. **Manual route registration**: Routes are registered with `add_url_rule()` instead of `@app.route()` decorators, allowing view functions to be imported and registered separately.

### Routes

| URL | View | Notes |
|-----|------|-------|
| `/` | `index` | Lists all courses |
| `/course/<course_id>` | `course` | Detail page; returns plain-text 404 for out-of-range IDs |
| `/contact` | `contact` | GET renders the form; POST validates it on the server (see below) |

### Data Model

- Course data is stored in memory as a list of `Course` objects (title, description, instructor, duration, topics) in models.py
- No database or persistence layer exists
- To add new courses, modify the `courses` list in models.py

## Important Notes

- **Course IDs are 1-based list positions**, not stable IDs: `course()` does `courses[int(course_id) - 1]`, and index.html builds links with `loop.index`. Reordering or inserting into `courses` changes every URL after that point, and tests such as `test_golang_course` (`/course/4`) depend on the order. A non-numeric ID raises `ValueError` (500), not a 404.
- **Contact form** (`contact` in views.py): validates name (required), email (regex), and address (at least 10 characters) on the server; it re-renders `contact.html` with `errors` and the submitted values, or with `success=True`. Submissions are only `print`ed; nothing is stored.
- **Imports are flat**: src/ modules import each other as top-level modules (`from views import ...`, `from models import courses`), so src/ must be on `sys.path`. `python src/app.py` handles that; tests/test_app.py inserts `../src` into `sys.path` before `from app import app`. Run commands from the repo root.
- `.env` (FLASK_APP / FLASK_ENV) is gitignored and may not exist; `python src/app.py` doesn't need it (debug mode is set in `app.run(debug=True)`).

## Project Claude Tooling

`.claude/` holds tooling for this repo's workflow:
- `ux-design-planner` agent: design a UI feature before coding it
- `ui-designer` skill (with `references/design-system.md`): styling and layout work; follow its design system for CSS changes
- `ui-testing-agent` agent: does the Playwright verification described below
- `/implement_ui_user_story` and `/explain_this_file` commands
- `settings.local.json` (committed, despite the name) registers `Stop` and `Notification` hooks that run `.claude/play_sound.py`, which plays `.claude/sounds/notification.mp3` via PowerShell and swallows all errors

`.github/workflows/` runs Claude Code on GitHub: `claude.yml` responds to `@claude` mentions in issues/PRs, and `claude-code-review.yml` reviews every pull request automatically.

## Development Workflow

### Add Unit Tests

- Whenever you add any changes add unit tests and run and make sure the tests passes.

### Verify Changes with Playwright (MANDATORY)

**After implementing any new feature, you MUST:**

1. Start the Flask application (if not already running - `python src/app.py`)
2. Use the Playwright MCP tool to connect to the application at `http://127.0.0.1:5000`
3. Navigate to and interact with the new feature to verify it works correctly
4. Take a screenshot of the working feature
5. Save the screenshot in the `test-output/` folder with a descriptive filename (e.g., `feature-name-verification-YYYY-MM-DD.png`)

This step ensures that all features are visually verified and provides documentation of the working state of the application.
