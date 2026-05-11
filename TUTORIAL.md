# PyTrack Tutorial — Python for Rails Engineers

A hands-on project building a real REST API in Python.  
Each step lives on its own Git branch. Treat each branch as a chapter.

**Stack:** Python 3.12 · FastAPI · SQLAlchemy · Alembic · Pydantic v2 · pytest · Poetry

---

## How to use this tutorial

```bash
# See all steps
git branch -a

# Jump to a step
git checkout step-02-domain-models

# See what changed vs the previous step (e.g., step 01 → 02)
git diff step-01-project-setup..step-02-domain-models
```

Each step has a `STEP_NOTES.md` file explaining:
- What we built
- The Rails analogue
- Key Python concepts introduced

---

## Step 01 — Project Setup & Tooling

**Branch:** `step-01-project-setup`  
**Rails analogue:** `rails new`, Bundler, `Gemfile`

### Concept map

| Rails | Python (this project) |
|---|---|
| `rails new myapp` | `poetry new pytrack` |
| `Gemfile` | `pyproject.toml` |
| `Gemfile.lock` | `poetry.lock` |
| `bundle install` | `poetry install` |
| `bundle exec rails s` | `poetry run python main.py` |
| `.ruby-version` | `.python-version` |

### Prerequisites

Install the tools once on your machine:

```bash
# Install pyenv (manages Python versions — like rbenv/asdf)
brew install pyenv

# Install the Python version used by this project
pyenv install 3.12.9

# Install Poetry (dependency manager — like Bundler but also manages venvs)
curl -sSL https://install.python-poetry.org | python3 -
# Then add to your shell: export PATH="$HOME/.local/bin:$PATH"
```

### Project layout explained

```
pytrack/
├── src/
│   └── pytrack/         # The Python package (importable as `import pytrack`)
│       └── __init__.py  # Like lib/pytrack.rb — marks this as a package
├── tests/               # Test suite (pytest discovers these automatically)
├── main.py              # Entry point (like bin/rails or config.ru)
├── pyproject.toml       # Project metadata + dependencies (like Gemfile + gemspec)
├── .python-version      # Pins Python version (like .ruby-version)
└── .gitignore
```

**Why `src/` layout?**  
Putting the package inside `src/` prevents accidentally importing the local folder
instead of the installed package during tests. Python equivalent of a gem's `lib/` directory.

**What is `__init__.py`?**  
An empty (or non-empty) file that tells Python "this directory is a package you can import."
Without it, `import pytrack` won't work. As you add modules, you'll use `__init__.py`
to control what's public (like `module_function` vs `public`, `private` in Ruby).

### Running it

```bash
# Install dependencies and create the virtual environment
poetry install

# Run the entry point
poetry run python main.py
# → PyTrack running

# Activate the Poetry environment (like `bundle exec` but persistent)
poetry env activate
python main.py
```

**Note:** Poetry 2.0+ replaced `poetry shell` with `poetry env activate`. Use `poetry run <command>` instead if you prefer not to activate the environment.

### Virtual environments vs. Bundler

In Ruby, `bundle exec` scopes gems to your project. In Python, a **virtual environment**
(venv) does the same — it's an isolated copy of Python + packages.

Poetry creates and manages this venv for you automatically.
By default it lives in Poetry's cache (`~/Library/Caches/pypoetry/virtualenvs/`).
Set `poetry config virtualenvs.in-project true` to put it in `.venv/` inside your project instead — useful for IDE integration.
You never need to activate it manually when using `poetry run`.

```bash
# See where your venv lives
poetry env info

# See installed packages (like `bundle list`)
poetry show
```

---

## Coming up in Step 02

We'll build the **core domain models** — pure Python OOP with no database yet.  
This is where `class`, `ABC`, `@property`, enums, and type hints come in.

```bash
git checkout step-02-domain-models
```
