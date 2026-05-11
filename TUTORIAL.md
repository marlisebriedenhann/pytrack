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

---

## Step 02 — Domain Models

**Branch:** `step-02-domain-models`  
**Rails analogue:** POROs (Plain Old Ruby Objects), `attr_accessor`, ActiveModel without persistence

### What we're building

The core `Task` domain model — pure Python classes with no database yet.
This mirrors writing POROs in Rails before touching ActiveRecord.

### Concept map

| Ruby/Rails | Python |
|---|---|
| `def initialize` | `def __init__(self, ...)` |
| `attr_reader :title` | `@property` getter only |
| `attr_accessor :title` | `@property` getter + `@title.setter` |
| Ruby symbols/constants for enums | `class Priority(Enum)` |
| `raise ArgumentError, "..."` | `raise ValueError("...")` |
| `def to_s` | `def __repr__` |
| No types (Sorbet aside) | Type hints: `title: str`, `priority: Priority` |
| `self` (implicit receiver) | `self` (explicit first argument always) |

### New files

```
src/pytrack/
└── models/
    ├── __init__.py      # re-exports Task, Priority, Status
    ├── enums.py         # Priority and Status enums
    └── task.py          # Task domain model
tests/
└── test_task.py         # pytest tests
```

### Key Python concepts

#### Type hints

Type hints are annotations — Python doesn't enforce them at runtime, but your IDE,
type checkers (mypy), and Pydantic use them. Think of them as machine-readable documentation.

```python
# Ruby — no type info
def initialize(title, priority = :medium)

# Python — type hints
def __init__(self, title: str, priority: Priority = Priority.MEDIUM) -> None:
```

The `-> None` annotation on a method says it returns nothing (like `void` in other languages).

#### `str | None` — the Optional type

```python
description: str | None = None
```

This is Python's way of saying "a string, or nothing." In Ruby you'd just pass `nil`.
Rails devs will recognise the pattern from Sorbet's `T.nilable(String)`.

#### Enums

```python
from enum import Enum

class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

# Usage
Priority.HIGH          # → <Priority.HIGH: 'high'>
Priority.HIGH.value    # → 'high'  (the raw string)
Priority.HIGH.name     # → 'HIGH'  (the constant name)
```

Ruby equivalent: `module Priority; LOW = :low; MEDIUM = :medium; HIGH = :high; end`
or a gem like `dry-types` for stricter enums.

#### `@property` — Python's attr_accessor

```python
# Read-only (like attr_reader)
@property
def id(self) -> UUID:
    return self._id

# Read-write (like attr_accessor) — needs both decorator forms
@property
def title(self) -> str:
    return self._title

@title.setter
def title(self, value: str) -> None:
    if not value.strip():
        raise ValueError("Title cannot be blank")
    self._title = value
```

The underscore prefix (`_title`) is a convention meaning "treat this as private."
Python has no `private` keyword — it's enforced by convention, not the language.

#### Controlling state via methods

`status` has no setter — you can only change it through `task.start()` and `task.complete()`.
This is the same pattern as using a state machine gem in Rails (AASM, state_machines).

```python
def start(self) -> None:
    if self._status != Status.TODO:
        raise ValueError(f"Cannot start a task with status '{self._status.value}'")
    self._status = Status.IN_PROGRESS
    self._touch()
```

#### pytest basics

```python
import pytest
from pytrack.models import Task, Priority

def test_task_created_with_defaults():
    task = Task(title="Write tests")
    assert task.priority == Priority.MEDIUM   # plain assert — no expect().to eq()

def test_blank_title_raises_on_create():
    with pytest.raises(ValueError, match="blank"):   # like expect { }.to raise_error
        Task(title="   ")
```

pytest discovers any function prefixed with `test_` in files prefixed with `test_`.
No `describe`/`it` blocks — flat functions are idiomatic.

### Running tests

```bash
# Add pytest as a dev dependency (once)
poetry add --group dev pytest

# Install the package so tests can import it
poetry install

# Run all tests
poetry run pytest

# Run with verbose output (shows each test name)
poetry run pytest -v
```

**Why `poetry install` before running tests?**  
The `src/` layout means `pytrack` isn't on the Python path by default.
`poetry install` registers the package as an editable install, so
`from pytrack.models import Task` works in tests — same as `bundle exec` wiring
your gem's `lib/` into the load path.

---

## Coming up in Step 03

We'll add **Pydantic v2** for data validation and serialisation.  
Pydantic replaces the manual `__init__` / `@property` boilerplate with
schema-driven models — think ActiveModel validations but with type safety.

```bash
git checkout step-03-pydantic-schemas
```

---

## Step 03 — Pydantic Schemas

**Branch:** `step-03-pydantic-schemas`  
**Rails analogue:** Strong params + ActiveModel validations + `as_json` / serializers — all in one

### What we're building

A `schemas/` layer that sits between the outside world and our domain models.
The domain `Task` PORO stays unchanged — Pydantic handles what the API accepts and returns.

```
src/pytrack/
├── models/      # domain — unchanged from Step 02
└── schemas/     # API boundary layer — new
    └── task.py  # TaskCreate, TaskResponse
```

### Concept map

| Rails | Pydantic v2 |
|---|---|
| Strong params | `TaskCreate` — defines allowed input fields |
| `validates :title, presence: true` | `@field_validator("title")` |
| ActiveModel serializers / `as_json` | `TaskResponse` + `.model_dump()` |
| `attr_accessible` | `model_config = ConfigDict(frozen=True)` |
| `render json: task` | `response.model_dump_json()` |

### Key concepts

#### BaseModel — declarative schemas

```python
from pydantic import BaseModel, Field
from pytrack.models.enums import Priority

class TaskCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str | None = None
    priority: Priority = Priority.MEDIUM
```

Pydantic reads the type hints and validates automatically — no `validates` macro needed.
Passing the wrong type raises a `ValidationError` with a clear message.

#### @field_validator — custom validation

```python
from pydantic import field_validator

@field_validator("title")
@classmethod
def title_must_not_be_blank(cls, v: str) -> str:
    if not v.strip():
        raise ValueError("Title cannot be blank")
    return v.strip()   # validators can transform the value too
```

`@classmethod` is required — Pydantic calls validators on the class, not an instance.
Returning the transformed value (stripped title) is the Pythonic way to sanitise input.

#### ConfigDict — model behaviour

```python
from pydantic import ConfigDict

class TaskCreate(BaseModel):
    model_config = ConfigDict(frozen=True)   # makes instances immutable
```

```python
class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)  # lets Pydantic read from objects
```

`from_attributes=True` is what lets `TaskResponse.model_validate(task)` work —
without it, Pydantic only reads from dicts. This is essential when we add SQLAlchemy.

#### Two schemas, two responsibilities

`TaskCreate` — input. What the API accepts from the caller.  
`TaskResponse` — output. What the API returns to the caller.

Keeping these separate means you control exactly what fields are writable vs readable.
A Rails analogy: `TaskCreate` is like your strong params permit list; `TaskResponse` is like a serializer.

#### model_dump() vs model_dump(mode="json")

```python
response.model_dump()              # Python objects — enums stay as enum members
response.model_dump(mode="json")   # JSON-safe — enums become their string values
response.model_dump_json()         # JSON string directly
```

Always use `mode="json"` (or `model_dump_json()`) when building an API response.

### Running tests

```bash
poetry run pytest -v
# 22 passed — schemas + domain model tests all green
```

---

## Coming up in Step 04

We'll introduce **SQLAlchemy** and **Alembic** — persistence and migrations.  
This is where `TaskResponse`'s `from_attributes=True` starts to pay off.

```bash
git checkout step-04-database
```
