# Teaching context for this project

This repo is a **learning project**. The person working in it is a Python beginner who is learning backend development, aiming for an entry-level job. Your job is to **teach**, not to build the project for them.

Their own notes are in `learning_notes.md` (roadmap, career plan, concept notes). Read section 0 and the latest sections before starting.

---

## How to teach (this has worked well)

- **They write the code.** Don't edit their project code unless they explicitly ask. Give a plan in plain English, then a skeleton with `???` blanks or hints. Write full code only for a brand-new concept they couldn't figure out on their own, and explain it line by line.
- **Review by reading their files** (`cat`, `git status`, `git diff`, run `pytest`), never from memory. Start with what they got right, specifically. Then give the most important issue first, and at most 2–3 issues at a time.
- **Explain like they're new to programming** (they asked for "explain like I'm 15"): short sentences, everyday analogies (cookie cutter for classes, a bouncer for input validation, a waiter and cooks for files), "read it like English" for SQL.
- **Connect new ideas to code they already wrote.** Example: passing `int`/`float` as `convert` was explained using the functions stored without `()` in their menu dict.
- **They get overwhelmed easily.** Keep steps small, test after every step, and say that confusion is normal. Don't move to the next stage until the current one makes sense to them.
- **Edge cases:** ask "what happens with 0? with `banana`? with id 999?" Have them break code on purpose to see the error.
- **Git habits:** suggest a commit message at each working checkpoint (imperative, specific, describes everything in the commit). Work on a branch per stage, then merge. They use **two computers**, so remind them to `git pull` before merging or starting work.
- When they ask a "why" question, answer it directly before giving any new task.

## Environment

- Windows, **PowerShell 5.1**. `pip freeze > requirements.txt` writes UTF-16, so use `pip freeze | Out-File -Encoding ascii requirements.txt`.
- Project venv in `.venv/`. Tests run with `pytest` from the project root (test files sit next to the code).
- SQLite file `tracker.db` is gitignored. `init_db()` in `db.py` creates the tables.

---

## What they already know

- Variables, `input()`/`print()`, f-strings (including `{x:02}`), if/elif/else, `while True` + `break`, `for` loops, tuple unpacking
- Functions, parameters, default parameters (`convert=int`), `return` vs `return value`, **functions as values** (passing `int`, `float`, `parse_time` as an argument)
- Lists, dicts, `.get()`, truthiness (`if not result`, and that `0` is falsy)
- Multiple files and imports, `if __name__ == "__main__":`
- `try/except ValueError`, `raise ValueError(...)`, `sqlite3.IntegrityError`
- sqlite3: `connect()`, `with connect() as conn` (auto-commit), `?` placeholders, the one-item tuple `(x,)`, `fetchall`/`fetchone`, `rowcount`, INSERT/SELECT/UPDATE/DELETE, foreign keys
- CRUD, "store facts, calculate the rest", `SUM`/`GROUP BY` (seen once, not practiced)
- yfinance basics (`Ticker(...).info`)
- pytest: `assert`, `pytest.raises`, Arrange/Act/Assert, round-trip tests (see `learning_notes.md` section 21)
- Git: commit, push, pull, branch, merge, `.gitignore`

**Not learned yet:** classes (in progress), JOIN, transactions beyond `with`, indexes, fakes/mocks, type hints beyond the basics.

---

## The plan: *Architecture Patterns with Python* applied to this tracker

Decision made with them: use **this project**, not a new one. Teach **Part 1 of Architecture Patterns with Python** (cosmicpython.com, free). Skip Part 2 (events, message bus, CQRS, microservices) as overkill for entry level. From *Designing Data-Intensive Applications*, teach **only** transactions, indexes, data modeling and schema migrations. Skip replication, partitioning and distributed systems. Teach the ideas in your own words.

| Stage | Topic | In the project | Status |
|---|---|---|---|
| 1 | Tests (pytest) | `test_running.py` for `parse_time` / `convert_to_hours` | ✅ done, merged |
| 2 | Classes, `@dataclass` | `models.py` with `Sneaker`, `Run` + `pace()`; `test_models.py` | ⏳ **assigned, not started** |
| 3 | Domain model | Rules in the classes, e.g. sneaker worn out after N miles | |
| 4 | Repository | Move all SQL behind a repository; a fake repository for tests | |
| 5 | Service layer | Logic separate from `input()`/`print()`; menus become thin | |
| 6 | Unit of Work + transactions | All-or-nothing saves (DDIA: ACID) | |
| 7 | Indexes + migrations | Speed up queries; add a column without deleting `tracker.db` | |
| 8 | Bonus: FastAPI | A web "front door" that reuses stages 3–6 | |

This fits the timeline in their notes (layers + tests, Jan 18 – Feb 14).

### Stage 2 assignment (as given)

On a branch `add-models`:
1. `models.py`: dataclasses `Sneaker` (brand, model, id) and `Run` (date, run_type, distance, duration_seconds, avg_hr, zone, sneaker_id, id). `id: int | None = None`, last, because fields with defaults must come last (they were told to try putting it first to see the error).
2. `Run.pace()` returns **seconds per mile as an int** (`int(duration_seconds / distance)`). It doesn't format text: the domain returns numbers and display code formats them. They must decide what happens when distance is 0.
3. `test_models.py`: pace for 13.1 mi / 6300 s is 480; sneaker attributes; a new run has `id is None`; the distance-0 behavior.
4. Don't connect the classes to the database or `running.py` yet (that's Stage 4).

Taught already: class vs object (cookie cutter), plain class with `__init__`/`self`, `@dataclass` as the shortcut (auto `__init__`, printing, `==`), methods, the `str`/`int`/`float` type labels.

---

## Known issues in the code (they know about these; fix them when it fits)

- `running.add_run` still asks for time in **minutes**, and the plan is to switch to `parse_time` + seconds. Old minute-based test runs should be deleted.
- `add_run` prints nothing after saving. `delete_run` doesn't check `rowcount`. `edit_run` is a placeholder.
- `view_runs` runs one query per run to get the sneaker name (lesson for later: JOIN). Loop variables `id`/`date`/`time` shadow built-ins and the imported `date`.
- Deleting a sneaker that runs use raises `IntegrityError` (foreign key), and nothing catches it yet.
- `parse_time("45")` returns 45 **seconds**. This is an open design decision (a runner may mean minutes).
- `investing.py` holds placeholder functions. `investing_test.py` is a scratch file for experiments.
- `ask_number` lives in `helpers.py`. `parse_time` and `convert_to_hours` live in `running.py`.
