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
- pytest: `assert`, `pytest.raises`, Arrange/Act/Assert, round-trip tests, a fresh object in each test (see `learning_notes.md` section 21)
- Reading errors: the 4-step way to read a pytest failure (summary → `>` line → `E` lines → expected vs. actual) and the common error types (see `learning_notes.md` section 22)
- Classes: class vs object (cookie cutter), `__init__`/`self`, `@dataclass`, methods that use the object's own data (`run.pace()`, not `Run.pace(...)`), `int | None` = `Optional[int]`, fields with defaults go last, dataclass vs Pydantic (dataclass types are labels only; Pydantic validates at the edges)
- Git: commit, push, pull, branch, merge, `.gitignore`

**Not learned yet:** JOIN, transactions beyond `with`, indexes, fakes/mocks, `__post_init__`, pytest fixtures, type hints beyond the basics.

---

## The plan: *Architecture Patterns with Python* applied to this tracker

Decision made with them: use **this project**, not a new one. Teach **Part 1 of Architecture Patterns with Python** (cosmicpython.com, free). Skip Part 2 (events, message bus, CQRS, microservices) as overkill for entry level. From *Designing Data-Intensive Applications*, teach **only** transactions, indexes, data modeling and schema migrations. Skip replication, partitioning and distributed systems. Teach the ideas in your own words.

| Stage | Topic | In the project | Status |
|---|---|---|---|
| 1 | Tests (pytest) | `test_running.py` for `parse_time` / `convert_to_hours` | ✅ done, merged |
| 2 | Classes, `@dataclass` | `models.py` with `Sneaker`, `Run` + `pace()`; `test_models.py` | ✅ done, merged (13 tests pass) |
| 3 | Domain model | Rules in the classes, e.g. sneaker worn out after N miles | 🟡 **Part 1 done** (`__post_init__` validation, 17 tests pass, branch `domain_rules`). They were asked to: delete the commented-out check in `pace()`, rename 2 misleading test names, add an empty-brand test; optionally `match=` and edge tests (zone 1/5). **Part 2 in progress** on branch `sneaker_miles` (Part 1 merged to main): `MAX_SNEAKER_MILES`, `Sneaker.total_miles(runs)`, `is_worn_out(runs)` written. To do: fix the sneaker id mismatch in the 2 `is_worn_out` tests, add an exactly-400 test (they chose `>=`), add `make_run` + a `sneaker` fixture, use `is True`/`is False`. Notes: `learning_notes.md` sections 23–24. |
| 4 | Repository | Move all SQL behind a repository; a fake repository for tests | |
| 5 | Service layer | Logic separate from `input()`/`print()`; menus become thin | |
| 6 | Unit of Work + transactions | All-or-nothing saves (DDIA: ACID) | |
| 7 | Indexes + migrations | Speed up queries; add a column without deleting `tracker.db` | |
| 8 | Bonus: FastAPI | A web "front door" that reuses stages 3–6 | |

This fits the timeline in their notes (layers + tests, Jan 18 – Feb 14).

### Where Stage 2 ended

- `models.py`: `Sneaker(brand, model, id=None)` and `Run(date, run_type, distance, duration_seconds, avg_hr, zone, sneaker_id, id=None)`. **`sneaker_id` is required** (their decision: every run must record its sneaker). `Run.pace()` returns seconds per mile as an int, and raises `ValueError("Distance must be greater than 0.")` when distance is `<= 0`.
- `test_models.py` covers: pace 13.1 mi / 6300 s = 480, sneaker attributes, a new run has `id is None`, distance 0 raises, negative distance raises.
- **`models.py` isn't used by the app yet, on purpose.** They asked about this and were told: build and test the "engine on a stand" first, and connect it in Stage 4 (the repository turns rows into `Run` objects). The layers picture was shown: menus → services → models ← repository.
- Mistakes they made and learned from (use these as reference points): calling `Run.pace(x)` on the class so `self` became a float; renaming a field but not the method that uses it; reading `run.distance` inside `pytest.raises` instead of calling `run.pace()`; `assert` inside `pytest.raises`.

### Quiz on 2026-12-21 (15 questions on everything so far)

- **Solid:** functions as values / calling with `()`, `return` vs `return value`, store facts and calculate the rest, why seconds instead of text, `DID NOT RAISE` fix, `self`, field order with defaults, `self` missing from a method.
- **Partial, revisit:** the one-item tuple bug (`"12"` gives **2 bindings** and raises an error, not "uses 1"); `.get()` vs `[]` (they knew `None`, but not that `[]` raises `KeyError`); `Run.pace(run)` vs `run.pace()` (both work; they thought `run.pace()` "creates an object"); `.gitignore` only affects **untracked** files.
- **Weak, re-teach:** why to validate input right away (bad data is saved quietly and crashes later, far from the cause); dataclass types are **labels only** (they thought an error handler decides; really there's no error at creation, only a `TypeError` later in `pace()`).
- **Done 2026-12-22:** Q8 and Q9 answered correctly (both test shapes). Bonus: they saw that NULL means "no link to a sneaker". They were then taught that the real problem is the class and the table **disagreeing**: code that skips the class can save NULL, and loading that row breaks the class's rule. They asked what "stage" meant (the 8-stage plan above), so mention stage numbers together with their names.
- Before starting Stage 3, briefly re-check the weak points (Q7, Q14).

### Stage 3 kickoff (teaser already given)

They were told: classes will start holding **rules**, not just data, e.g. "a sneaker is worn out after 400 miles", and asked to think about where that rule belongs and how a sneaker knows its miles. Start Stage 3 from that question. Ideas that fit: validating at creation with `__post_init__` (distance > 0, zone 1–5) versus inside methods; a `Sneaker` method such as `is_worn_out(total_miles)` or a mileage computed from a list of runs; pytest fixtures once they notice they repeat `Run(...)` in every test (they were told to say when they notice this).

---

## Known issues in the code (they know about these; fix them when it fits)

- `running.add_run` still asks for time in **minutes**, and the plan is to switch to `parse_time` + seconds. Old minute-based test runs should be deleted.
- `add_run` prints nothing after saving. `delete_run` doesn't check `rowcount`. `edit_run` is a placeholder.
- `view_runs` runs one query per run to get the sneaker name (lesson for later: JOIN). Loop variables `id`/`date`/`time` shadow built-ins and the imported `date`.
- Deleting a sneaker that runs use raises `IntegrityError` (foreign key), and nothing catches it yet.
- `parse_time("45")` returns 45 **seconds**. This is an open design decision (a runner may mean minutes).
- `investing.py` holds placeholder functions. `investing_test.py` is a scratch file for experiments.
- `ask_number` lives in `helpers.py`. `parse_time` and `convert_to_hours` live in `running.py`.
- The `Runs.sneaker_id` column in the database still allows NULL, but `Run.sneaker_id` is required in the class. Fix it in Stage 7 (migrations).
- `learning_notes.md` is listed in `.gitignore` but is still tracked, so it gets pushed. They were told about this and the two options (stop ignoring it, or `git rm --cached`); it's their call.
