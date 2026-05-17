# classwork-organiser

A CLI tool that builds a structured directory tree for a university course, organised by year, semester, and subject. Run it at the start of each semester instead of creating folders manually.

## Output structure

```
Your Course Name/
└── Year1/
    └── Trimester 1/
        └── CSC5020 - Foundations of Programming/
            ├── Assessments/
            ├── Lectures/
            ├── Labs/
            │   ├── Week 1/
            │   ├── Week 2/
            │   └── ...
            └── Lecture Classwork/
                ├── Week 1/
                ├── Week 2/
                └── ...
```

## Prerequisites

- Python 3.8+
- `python-dotenv`

## Installation

```bash
git clone https://github.com/your-username/classwork-organiser.git
cd classwork-organiser
pip install -r requirements.txt
```

## Configuration

Copy `.env.example` to `.env` and fill in your details:

```bash
cp .env.example .env
```

| Variable | Description |
|----------|-------------|
| `COURSE_NAME` | Name of your course — must match the course folder name on disk |
| `ALLOWED_SEMESTERS` | JSON array of valid semester names |
| `ACTIVITY_WEEKS_REGULAR` | JSON object defining week ranges for a standard semester |
| `ACTIVITY_WEEKS_ANNUAL` | JSON object defining week ranges for a full-year semester |

**Example `.env`:**

```env
COURSE_NAME="Bachelor of Computer Science"
ALLOWED_SEMESTERS='["Autumn","Spring","Annual"]'
ACTIVITY_WEEKS_REGULAR='{"Lectures": {"start": 1, "end": 12}, "Labs": {"start": 1, "end": 12}, "Lecture Classwork": {"start": 1, "end": 12}}'
ACTIVITY_WEEKS_ANNUAL='{"Lectures": {"start": 1, "end": 26}, "Labs": {"start": 2, "end": 25}, "Lecture Classwork": {"start": 1, "end": 26}}'
```

> `.env` is gitignored — your local settings will never be committed.

## Usage

Run the script from anywhere inside your course directory:

```bash
python main.py
```

You will be prompted for:

1. **Academic year** — e.g. `1`, `2`, `3`
2. **Semester name** — must match an entry in `ALLOWED_SEMESTERS` (you will be offered the option to add a new one if it doesn't)
3. **Subject code and name** — repeat for each subject in the semester, then type `done`
4. Repeat steps 2–3 for additional semesters, then type `done`

The tool finds your existing course directory by walking up the file tree from the script's location, so it adds to your existing structure rather than creating a new folder.

## Project structure

| File | Purpose |
|------|---------|
| `main.py` | Entry point — handles user prompts and loads configuration from `.env` |
| `classwork_organiser.py` | Coordinates creation of year and semester directories |
| `subject_manager.py` | Creates subject directories and their activity subdirectories |
| `directory_manager.py` | Low-level helpers for creating directories and weekly subdirectories |
| `.env.example` | Template for required environment variables |
