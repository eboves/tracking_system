# Python Backend Learning Notes

My notes on learning Python backend development: the roadmap, the run tracker project, and the concepts I've learned so far.

---

## 0. Context (for a new chat)

- **Goal:** become a backend developer with Python and FastAPI.
- **Method:** build a real project, hit a problem, learn what solves it, keep building. **I write the code myself.** AI explains, quizzes me, reviews my code and points out problems, but doesn't write the project for me.
- **Main project:** a **terminal run tracker** (runs + sneakers) with SQLite. Later it becomes a FastAPI app, then I'll add input by text message, then an AI agent.
- **Side project:** a one-page personal site with FastAPI that shows my projects.
- **Where I am now:** I built a working terminal menu with a dict of options. Next: a two-level menu, then SQLite.

---

## 1. The roadmap (4 stages)

Rule for every stage: **if I can't explain a line of code, I don't write it.**

| Stage | Build | What I learn | How I use AI |
|---|---|---|---|
| **1. Fundamentals** | Terminal tracker: add / list / quit, saved to a file | variables, types, if/else, loops, functions, lists, dicts, files, try/except | No pasted code. Only explanations, quizzes and reviews. |
| **2. Talk to the internet** | Pull data from a real API (e.g. Strava for runs, deals for sneakers) and send alerts | HTTP, GET/POST, status codes (401, 403, 429), API keys, `.env`, `.gitignore`, rate limits, caching, nested JSON, basic Git | It can help with syntax, but **check everything against the docs**, because AI invents endpoints. |
| **3. Work like a real developer** | Modules, tests, SQLite, a FastAPI app, deployment | pytest, Git branches, `.venv` + `requirements.txt`, splitting code into modules, reading tracebacks, debugging, basic SQL, Big O, deployment, auth | A design partner: "What are the options and trade-offs?" Read every change before accepting it. |
| **4. AI agent** | "How was my training this week?" The agent calls my own functions. | LLM API, tool calling, the agent loop, validating output, limiting steps, token cost | Build it with the raw API before using frameworks. |

**Habits:**
- Write the steps in plain English on paper **before** coding.
- **Predict** what code will do before running it.
- Debug it yourself first: reproduce the bug, isolate it, test your guesses.
- Daily practice: 20–30 minutes of easy logic problems (HackerRank, easy LeetCode).

---

## 2. Run tracker: design

### Why a database (SQLite) and not CSV
- CSV works for a single sheet, but **sneakers are their own table** and each run **points to** a sneaker.
- SQLite is built into Python (`import sqlite3`) and stores everything in one file (`tracker.db`).
- Questions like "miles per sneaker" become one SQL query.

### Tables

```
sneakers                         runs
┌────┬─────────────┬────────┐    ┌────┬────────────┬───────┬──────────────┬────────┬────────────┐
│ id │ name        │ brand  │    │ id │ date       │ miles │ pace_seconds │ avg_hr │ sneaker_id │
├────┼─────────────┼────────┤    ├────┼────────────┼───────┼──────────────┼────────┼────────────┤
│ 1  │ Pegasus 41  │ Nike   │◄───│ 1  │ 2026-12-08 │ 5.2   │ 525          │ 152    │ 1          │
│ 2  │ Clifton 9   │ Hoka   │◄─┐ │ 2  │ 2026-12-10 │ 3.1   │ 500          │ 158    │ 1          │
└────┴─────────────┴────────┘  └─│ 3  │ 2026-12-11 │ 6.0   │ 540          │ 149    │ 2          │
                                 └────┴────────────┴───────┴──────────────┴────────┴────────────┘
```

| Table | Columns | When |
|---|---|---|
| `sneakers` | id, name, brand, date_bought, retired | now |
| `runs` | id, date, miles, pace_seconds, avg_hr, sneaker_id, notes | now |
| `deals` | id, sneaker_name, store, price, url, date_found | stage 2 (API) |

- Store pace **as seconds** (`8:45` → 525), so you can calculate averages.
- Store dates as `YYYY-MM-DD`. Pressing Enter could default to today.
- Adding a column later: `ALTER TABLE runs ADD COLUMN weather TEXT`

### Menu design

```
=== Tracker ===            === Running ===
1 - Running      ───►      1 - Add run
2 - Sneakers               2 - List runs
3 - Deals                  3 - Edit run
0 - Exit                   4 - Delete run
                           0 - Back
```

| Menu option | SQL | Same idea in FastAPI |
|---|---|---|
| Add | `INSERT` | `POST` |
| List | `SELECT` | `GET` |
| Edit | `UPDATE` | `PATCH` |
| Delete | `DELETE` | `DELETE` |

### File layout

```
run_tracker/
  main.py        → starts the program (if __name__ == "__main__")
  menu.py        → show_menu + terminal interface functions (input/print)
  database.py    → connect, create tables
  runs.py        → run logic (no input/print)
  sneakers.py    → sneaker logic (no input/print)
  tracker.db     → created automatically (add it to .gitignore)
```

### Build order
1. `database.py`: `CREATE TABLE IF NOT EXISTS` for both tables, with a `FOREIGN KEY`
2. Sneakers: add and list (first, because runs need a sneaker)
3. Runs: add and list (pick the sneaker from a numbered list)
4. Main menu + submenus
5. Edit and delete for both
6. Stats: miles per sneaker (`JOIN` + `GROUP BY`)

### SQLite things to look up
- `?` placeholders: **never build SQL with f-strings** (that allows SQL injection)
- `conn.commit()`, `cursor.fetchall()`
- `PRAGMA foreign_keys = ON`

### Problems to expect (and what to look up)

| Problem | Look up |
|---|---|
| Typing `abc` for miles crashes it | `float()`, `try` / `except ValueError` |
| Typing `5.2` as heart rate is accepted | `int()`, checking a range (40–220) |
| Pace `8:45` is text | `split(":")`, convert to seconds |
| Dates in different formats | `datetime.date.today()`, `YYYY-MM-DD` |
| Typing the sneaker name every time | show a numbered list to pick from |

---

## 3. Lessons from my first menu (bugs I fixed)

My original code had these bugs:

1. **The question came before the menu.** Fix: print the options first, then call `input()`.
2. **The action logic was inside the `for` loop**, so choosing `1` ran the action 3 times. Fix: the `for` loop **only prints**, and the `if/elif/else` goes after it.
3. **I couldn't quit:**
   - `input()` always returns **text**, so `"0" == 0` is `False`. Compare with `"0"`.
   - `break` only exits the **innermost** loop. It must be outside the `for` loop to exit the `while`.
4. **`"Enter a valid number"` on its own line does nothing.** You need `print(...)`.
5. **There was no "0 - Exit" in the menu.** Always show how to quit.

Small improvements:
- `input(...).strip()` so `" 2"` still works.
- Name things for what they are: `options`, not `tables`.
- Put 2 blank lines between functions (PEP 8).

**The correct order inside a menu loop:**
```
while True:
    1. print the title
    2. for each option → print "key - label"   (only printing!)
    3. print "0 - Exit"
    4. choice = input(...).strip()
    5. if choice == "0"        → break
       elif choice in options  → run the function once
       else                    → print an error
```

---

## 4. Concept: tuple unpacking and functions as values

### Unpacking
```python
options = {
    "1": ("Add run", add_run),
    "2": ("List runs", list_runs),
}

options["1"]          # ("Add run", add_run)  ← a tuple with 2 items
options["1"][0]       # "Add run"
options["1"][1]       # add_run (the function itself)

label, action = options["1"]   # unpacking: names are matched BY POSITION
# label  = "Add run"
# action = add_run
```

More examples:
```python
x, y = (3, 7)
name, miles, sneaker = ("Elvis", 5.2, "Pegasus 41")

for key, (label, _) in options.items():   # _ = "I don't need this one"
    print(f"{key} - {label}")
```
The number of names must match the number of items.

### Functions are values
```python
add_run      # the function itself, NOT run (like holding a remote)
add_run()    # the () RUNS it (like pressing the button)

greeting = say_hi   # store the function in a variable
greeting()          # run it
```

So these are the same:
```python
options[choice][1]()            # hard to read

label, action = options[choice]  # easy to read
action()
```

**Why use a dict of functions:** adding a menu option takes **one line**, and you avoid long `if/elif` chains.

---

## 5. Concept: `if __name__ == "__main__":`

Every file has a built-in variable `__name__`:

| How the file is used | `__name__` |
|---|---|
| Run directly: `python menu.py` | `"__main__"` |
| Imported: `import menu` | `"menu"` |

```python
if __name__ == "__main__":
    main_menu()
```
This means: **"run this only if this file was started directly, not when it's imported."**

**Why:** `import helpers` **runs the whole file**. Without the check, code at the bottom of `helpers.py` would run every time another file imports it.

**Rules:**
- The **file you start** (`main.py`): put the starting call inside the check.
- Files that **only define functions**: no check needed.
- Optional: add it to a helper file to test that file alone (`python sneakers.py`).
- The real goal: **nothing should run just because a file was imported.**

Try it: `print(__name__)` in a file, run it, then import it from another file.

---

## 6. Concept: the two-level menu

Some options run **actions**; others run a function that **opens another menu**.

### Write the menu loop once and reuse it
```python
def show_menu(title, options):
    while True:
        print(f"\n=== {title} ===")
        for key, (label, _) in options.items():
            print(f"{key} - {label}")
        print("0 - Back")

        choice = input("Select: ").strip()

        if choice == "0":
            break
        elif choice in options:
            label, action = options[choice]
            action()
        else:
            print("Enter a valid number")
```

### Build the menus with it
```python
def add_run():
    print("Adding a run...")

def delete_run():
    print("Deleting a run...")

def add_sneaker():
    print("Adding a sneaker...")


def running_menu():
    show_menu("Running", {
        "1": ("Add run", add_run),
        "2": ("Delete run", delete_run),
    })


def sneakers_menu():
    show_menu("Sneakers", {
        "1": ("Add sneaker", add_sneaker),
    })


def main_menu():
    show_menu("Main Menu", {
        "1": ("Running", running_menu),     # ← opens a submenu
        "2": ("Sneakers", sneakers_menu),
    })


if __name__ == "__main__":
    main_menu()
```

### How "Back" works
When a function is called, Python **remembers where you were**, and when the function ends, it **goes back there**.

```
main_menu()
 └─ show_menu("Main Menu")          ← loop running
      choose 1 → running_menu()
           └─ show_menu("Running")  ← new loop (main loop is paused)
                choose 0 → break → this menu ends
      back in the Main Menu loop    ← continues where it paused
      choose 0 → break → program ends
```
`break` ends the current menu, and Python returns to the menu that opened it.

**Exercise:** in the main menu, `0` should say "Exit", not "Back". Hint: add a third parameter to `show_menu` with a default value of `"Back"`.

**Why this design is good:** the loop is written once, a new option is one line, and a new table is one submenu function plus one line in the main menu.

---

## 7. Concept: separating logic from input and print

**The most important habit right now.** It makes testing, the phone version, and the website version possible.

- **Logic functions do the work.** Values come in as **parameters**, results go out with **`return`**, and problems are reported with **`raise`**. **No `input()` or `print()`.**
- **Interface functions talk to the user.** They **ask**, call the logic, and **show** the result or the error.

### Before (mixed)
```python
def add_run():
    miles = float(input("Miles: "))
    pace = input("Pace (mm:ss): ")
    minutes, seconds = pace.split(":")
    pace_seconds = int(minutes) * 60 + int(seconds)
    runs.append({"miles": miles, "pace_seconds": pace_seconds})
    print(f"✅ Saved {miles} miles")
```
Problems: a phone can't reach `input()`, you can't test it without typing, and nothing else can reuse the pace conversion.

### After: logic layer
```python
runs = []

def pace_to_seconds(pace):
    """'8:45' → 525"""
    minutes, seconds = pace.split(":")
    return int(minutes) * 60 + int(seconds)


def save_run(miles, pace):
    if miles <= 0:
        raise ValueError("Miles must be more than 0")
    run = {"miles": miles, "pace_seconds": pace_to_seconds(pace)}
    runs.append(run)
    return run


def total_miles():
    return sum(run["miles"] for run in runs)
```

### After: terminal interface
```python
def add_run_terminal():
    miles_text = input("Miles: ").strip()
    pace = input("Pace (mm:ss): ").strip()

    try:
        run = save_run(float(miles_text), pace)
        print(f"✅ Saved {run['miles']} miles. Total: {total_miles()} miles")
    except ValueError as error:
        print(f"❌ {error}")
```
(`float("abc")` also raises `ValueError`, so one `except` catches both.)

### Later: phone interface, same logic
```python
@app.post("/telegram")
def add_run_phone(message: str):        # "run 5.2 8:45"
    try:
        _, miles_text, pace = message.split()
        run = save_run(float(miles_text), pace)
        return reply(f"✅ Saved {run['miles']} mi. Total: {total_miles()} mi")
    except ValueError as error:
        return reply(f"❌ {error}")
```
(`reply` stands for whatever the messaging service needs; it's not a real function yet.)

```
   TERMINAL                    PHONE
   add_run_terminal()          add_run_phone()       ← interfaces
          └──────────┐    ┌──────────┘
                     ▼    ▼
               save_run(5.2, "8:45")                 ← logic
                     ▼
                  database
```

### Bonus: logic is easy to test
```python
import pytest

def test_pace_to_seconds():
    assert pace_to_seconds("8:45") == 525

def test_save_run_rejects_zero_miles():
    with pytest.raises(ValueError):
        save_run(0, "8:45")
```

| Logic functions | Interface functions |
|---|---|
| Values from **parameters** | Values from **`input()`** or a message |
| Results with **`return`** | Results with **`print()`** or a reply |
| Problems with **`raise`** | Catch with **`try/except`** and show a message |
| Don't know who's using them | Know exactly who they're talking to |

**Quick check:** search the logic files for `input(` or `print(`. If you find either one, that code belongs in the interface.

**Exercise:** rewrite `add_something` as one logic function plus one terminal function.

---

## 8. Future feature: tables created from the menu (dynamic schema)

Goal: a "+ Add new table" option where I type a table name (e.g. `travel`) and its columns (`date`, `days`, `destination`, `flight price`). The table then appears in the menu automatically, and Add/List/Edit/Delete work for it.

### The 3 building blocks
1. **Create the table from input:** build a `CREATE TABLE travel (id INTEGER PRIMARY KEY, date TEXT, days INTEGER, destination TEXT, flight_price REAL)` statement.
2. **List the tables that exist:** `SELECT name FROM sqlite_master WHERE type = 'table';` The main menu is built from this.
3. **Get a table's columns:** `PRAGMA table_info(travel);` One generic Add function loops over the columns and asks for each value. The same goes for List, Edit and Delete.

### ⚠️ Security
- `?` placeholders work **only for values, not for table or column names.**
- Raw input in a name allows **SQL injection** (e.g. `x; DROP TABLE runs; --`).
- **Validate every name:** letters, numbers and `_` only, starting with a letter. Use the `re` module with `^[A-Za-z][A-Za-z0-9_]*$`.
- Turn spaces into `_`: `flight price` → `flight_price`.

### Trade-offs

| | Fixed tables (runs, sneakers) | Dynamic tables (travel…) |
|---|---|---|
| Add a table | Write code | Type it in the menu |
| Special rules (pace, HR range) | ✅ | ❌ only text/number checks |
| Links between tables | ✅ | ❌ hard |

**Plan:** keep runs and sneakers **fixed**, and use dynamic tables for simple things. Build this **after** the fixed version works.
Later: add columns to an existing table with `ALTER TABLE ... ADD COLUMN`, validating the name the same way.

---

## 9. Future feature: adding runs by text message

```
📱 "run 5.2 8:45 152 pegasus"
      ▼
Messaging service (Telegram / Twilio)
      ▼  webhook = it calls a route on my server
FastAPI  @app.post("/telegram")  → parse → save to SQLite
      ▼
📱 "✅ Run saved: 5.2 mi @ 8:45, Pegasus 41 (total: 187 mi)"
```

| Option | Cost | Setup | Notes |
|---|---|---|---|
| **Telegram bot** | Free | Easiest | **Start here** |
| Real SMS (Twilio) | Paid | Medium | US carriers require a registration process for business texting |
| WhatsApp | Mostly free at small scale | Harder | Needs a Meta business setup |
| Discord bot | Free | Easy | |

**Message format:**
- Simple: one line, `run 5.2 8:45 152 pegasus`, and use `.split()`.
- Later: a conversation (bot asks "Miles?", "Pace?"…). This needs the server to remember where you are ("state").
- Other commands: `runs`, `miles pegasus`, `help`.

**What it needs:**
1. **Logic separated from input/print** (section 7). This is the key.
2. **A server that's always on** (deploy to Render, Railway, Fly.io…). For testing locally, **ngrok** gives a temporary public URL.
3. **Security:** only accept messages from **my own** chat ID or number. With Twilio, verify the request signature.
4. **Friendly error replies** instead of crashes.

---

## 10. FastAPI basics (from the notes example)

### The 3 rules: where an argument comes from
1. **The name is in the path** (`/notes/{note_id}`) → **URL path**
2. **A simple type** (`str`, `int`) not in the path → **query string** (`?search=abc`)
3. **A Pydantic model** (`data: NoteCreate`) → **JSON body**

### Route pattern
```python
@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: int):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note not found")
    return notes[note_id]
```

| Method | Meaning | Status |
|---|---|---|
| `get` | read | 200 |
| `post` | create | 201 |
| `patch` | change part of an item | 200 |
| `delete` | remove | 204 (nothing returned) |

- Use **separate models** for create (`NoteCreate`), update (`NoteUpdate`, every field optional) and output (`Note`, with `id`).
- `data.model_dump(exclude_unset=True)` gives only the fields the client sent, and `model_copy(update=...)` applies them.
- Run with `uvicorn file_name:app --reload` and test at `http://127.0.0.1:8000/docs`.

---

## 11. Personal site notes

### One-page site
- Only **one route, `/`**. Sections are linked with `#about`, `#projects` and `#contact`, which the **browser** handles (FastAPI never sees them).
```python
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse("static/index.html")
```
- External links and demos open in a new tab with plain HTML: `<a href="..." target="_blank" rel="noopener">`

### Projects from GitHub
- One route, `/api/projects`, calls the GitHub API with `httpx`, **caches for about 10 minutes** (the limit without a token is 60 requests per hour), and returns only the needed fields.
- **Adding a project needs no code:** on the GitHub repo, add the topic `portfolio`, and put the demo URL in the "Website" field.
- Projects not on GitHub go in a small `projects.json`.

### Blog
- Each post needs **its own URL** (`/blog/my-post`).
- **Option A (recommended): Markdown files.** Add a `.md` file and push. No database or login.
- **Option B: database + admin page.** Needs CRUD, login and security. A good learning project for later.

### Backend checklist for the site
Must have: serve the page, `/api/projects`, settings in `.env`, deployment.
Optional: contact form (`POST /api/contact`), tests with a fake GitHub response, a fallback when GitHub is down.

---

## 12. Other backend project ideas (in order)

1. **Notes / to-do API with SQLite:** CRUD, `Depends`, tests
2. **URL shortener:** unique codes, redirects, click counts
3. **Blog API with login:** JWT, password hashing, permissions, table relationships
4. **Expense tracker:** filtering, pagination, reports (`GROUP BY`, `SUM`)
5. **Something from my own work** (e.g. an engineering parts/specs search API): real domain data
6. **Price or website monitor:** background jobs, caching, Docker, PostgreSQL

---

## 13. Excel from Python (reference)

- Library: `openpyxl` (`pip install openpyxl`). It edits `.xlsx` files without opening Excel.
```python
from openpyxl import Workbook, load_workbook
from openpyxl.worksheet.table import Table, TableStyleInfo

wb = Workbook()
ws = wb.active
ws.title = "Prices"
ws.append(["Item", "Price", "Store"])
ws.append(["Milk", 3.49, "Walmart"])

table = Table(displayName="PriceTable", ref="A1:C2")
table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium9", showRowStripes=True)
ws.add_table(table)
wb.save("prices.xlsx")
```
- Edit cells with `ws["B2"] = 3.79`. Change structure with `ws.insert_cols(2)`, `ws.delete_cols(3)` and `ws.delete_rows(5)`.
- **The catch with Excel tables:** when renaming a header, also update `table.tableColumns[i].name`. When adding or removing rows or columns, update `table.ref`. The easy way is to change the data first and create the table again at the end.
- Close the file in Excel before saving from Python.
- `xlwings` controls an Excel window that's open. `pandas` handles large data (`read_excel`, `to_excel`).

---

## 14. Next steps (checklist)

- [ ] Add `.strip()` to the menu input
- [ ] Use `label, action = options[choice]` instead of `options[choice][1]()`
- [ ] Rename `tables` → `options`, and `"PROCESSING......"` → a title
- [ ] Build the two-level menu with one reusable `show_menu(title, options)`
- [ ] Make the main menu say "Exit" (third parameter with a default)
- [ ] Rewrite one action as **logic function + terminal function**
- [ ] Create the `run_tracker/` folder with the file layout from section 2
- [ ] Write the `CREATE TABLE` statements for `sneakers` and `runs`, and get them reviewed
- [ ] Sneakers: add + list → Runs: add + list → edit/delete → stats




---

# PART 2: Career plan (added Dec 17, 2026)

## 15. Where I am and where I'm going

| | |
|---|---|
| **Background** | Mechanical drafter, marine industry. B.S. in Mechanical Engineering Technology (a real bachelor's degree; fine for developer roles) |
| **Goal** | Get hired in tech by ~May 2027. Fintech / finance-flavored backend work preferred. Long term: AI engineer |
| **Location** | Fort Lauderdale area or remote |
| **Study time** | 12 hours a week (about 20 weeks of study, Dec 21, 2026 to May 2027) |
| **Staying at current job** | Yes, until I get a new job |
| **Existing asset** | A material calculator script (reads a BOM in CSV, computes square feet of material). **AI wrote the code and I guided it.** 5 coworkers use it |

### Honest odds
- **Interviews by May:** realistic if I stay consistent and start applying in March.
- **Offer by May:** possible but a stretch. A more likely window is summer to fall 2027.
- What lowers my odds: inconsistency, reading more than building, and not being able to explain my own code.

### Rules to protect myself
- **Own the BOM script.** Explain every line, then (optionally) rebuild a small version myself. Say honestly that it began with AI help. I must be able to change it live in an interview.
- **Company data stays private.** Ask permission before publishing anything from work. Use invented sample BOMs. No real part numbers, customers or vessel names.
- **Telegram bot:** only respond to MY Telegram user id (allowlist). Token goes in `.env`, never in Git.
- **No brokerage logins** in any project. Manual entry plus public price data only.
- **No investment advice** in any output. Tracking and reporting only.

### Jobs this can lead to (check real postings to confirm)
| Group | Examples |
|---|---|
| Domain + code (best odds) | Engineering/CAD automation developer, manufacturing or ERP systems analyst, technical/application engineer at an engineering-software company |
| Fintech / finance-adjacent | Junior backend developer at a fintech, financial data analyst/engineer, internal tools developer at a wealth manager or investment firm |
| General | Junior backend (Python/FastAPI), junior software engineer at a small company |
| Later | AI engineer (usually reached through backend first). Quant roles usually need advanced math, not a May target |

Pitch: *"Mechanical drafter who builds automation tools, now building fintech software."*

---

## 16. Calendar (weeks run Monday to Sunday)

Rule: **if I fall behind, cut scope, not dates.** Never move the Mar 29 start of applications.

| Phase | Weeks | Dates | Work | Checkpoint (yes/no) |
|---|---|---|---|---|
| 1. Tracker foundations | W1-W4 | Dec 21 - Jan 17 | Running + Sneakers CRUD working. Pattern Lab exercises 1-6. Read the BOM script line by line. | Can I explain the BOM script? Lab 1-6 green? |
| 2. Layers + tests | W5-W8 | Jan 18 - Feb 14 | Split the tracker into layers (menus -> services -> repository -> db). pytest on services. Lab 7-9. Cosmic Python ch.3-5. | Tracker has tests and layers? |
| 3. Telegram + deploy | W9-W12 | Feb 15 - Mar 14 | Telegram bot (start with polling) calling the SAME services. Allowlist. README + demo. Deploy on a small host. | **Tracker project DONE** with a README? |
| 4. Finance project starts | W13-W17 | Mar 15 - Apr 18 | Ledger practice exercises, then MVP ledger (section 17). Resume, LinkedIn. **Start applying Mar 29** (5-10/week). SQL practice. Message people in the marine and fintech worlds. | 30+ applications sent? |
| 5. Finish + agent + interviews | W18-W23 | Apr 19 - May 30 | Finish the finance MVP. AI agent with tools over my own functions. Mock interviews, interviews. | Interviews happening? |

Weekly shape (12 hours): about 8 hours coding, 2 hours reading, 1 hour review/notes, 1 hour practice (SQL/logic). Holiday weeks (Dec 21 - Jan 3) may be lighter. That's fine, just don't go to zero.

### The tracker project (finish this FIRST)
Order: Sneakers CRUD -> Runs CRUD -> miles per sneaker (JOIN + GROUP BY) -> layers and tests -> Telegram bot -> deploy.
- Optional/later: Garmin import (unofficial library, credentials in `.env`), sneaker deal checks.
- CSV first for BOMs, PDF reading is optional and goes behind an adapter.

---

## 17. The finance project (starts AFTER the tracker is done)

A personal finance + long-term investing + some trading tracker. Same layers, new domain.

**Core idea: a ledger.** Store immutable transactions (buy, sell, dividend, deposit, withdrawal, fee). Everything else (positions, cost basis, gain/loss, cash) is **derived** from them. If a number is wrong, fix the code and recompute. History is never edited, only corrected with a new entry.

**MVP**
1. Record transactions
2. Positions and cost basis
3. Prices from a market-data adapter (yfinance; a fake for tests) -> unrealized gain/loss
4. Allocation (% per holding)
5. Same features in the terminal and in Telegram (`/portfolio`, `/buy AAPL 10 185.20`)

**Stretch:** realized gain/loss with FIFO, a simple budget tracker, price alerts, performance vs an index, then the AI agent ("how's my portfolio this month?" calling `get_portfolio` and `get_quote`).

**Fintech details that impress interviewers**
- **Never use floats for money.** Use `Decimal` or integer cents (SQLite has no decimal type: store cents or text).
- **Immutable records + audit trail.** Corrections are new entries.
- **Idempotency.** A repeated Telegram message must not create two trades (track message ids).
- **Dates and time zones** are deliberate, exchange time vs my time.
- **Tests on the money math.**

*(A ledger practice set will be added to the lab around Feb 15, once the tracker is done. Not before.)*

---

## 18. How I learn finance (starts light around Feb 15, 30-60 min a week)

The point is vocabulary and judgment, not stock picking. I should be able to explain: cost basis, dividends, ETFs vs stocks, diversification, expense ratios, compounding, realized vs unrealized gains, risk vs return.

Titles below come from memory. **Check that each is still available and which edition is current before buying.** I did not verify links.

| Type | Start here | Why |
|---|---|---|
| Book | *The Little Book of Common Sense Investing* (Bogle) | Short, clear case for low-cost index investing |
| Book | *The Psychology of Money* (Housel) | Behavior and mindset, easy reading |
| Book | *A Random Walk Down Wall Street* (Malkiel) | Broad tour of how markets work |
| Book (later) | *The Intelligent Investor* (Graham) | Classic value-investing ideas; denser |
| Video/course | Khan Academy: finance and capital markets | Free, builds the vocabulary |
| Video/course | Yale "Financial Markets" (Robert Shiller) on Coursera | University-level overview |
| YouTube | Ben Felix (Common Sense Investing), The Plain Bagel | Evidence-based explanations in plain language |
| Reference | Investopedia | Look up any term while building |

**Method:** after each chapter or video, write 3 sentences in my own words. For each term I learn, ask: "which table, field or function in my ledger does this become?"

**Tech-for-finance reading**
| Resource | Why |
|---|---|
| Modern Treasury's "Accounting for Developers" article series | How double-entry ledgers work, written for programmers |
| Stripe's engineering blog on idempotency | Why repeated requests must be safe |
| Python docs: `decimal` module | Correct money math |
| Martin Fowler: the "Money" pattern (*Patterns of Enterprise Application Architecture*) | Handling currency in code |

---

## 19. How I stay on top of the field

**Core technical books (read in this order, only as the build needs them)**
1. *Architecture Patterns with Python* (Percival & Gregory), physical copy. Ch.1-2 now, ch.3-5 in phase 2, ch.6 (Unit of Work) in phase 3-4.
2. *Fluent Python* (Ramalho): after the basics, to write more idiomatic Python.
3. *Python Testing with pytest* (Okken): practical testing.
4. *Designing Data-Intensive Applications* (Kleppmann): skim. Focus on data models, indexes, transactions, schema evolution, reliability. Skip the distributed-systems parts for now.
5. *Design Patterns* (GoF): only Adapter, Strategy, Command. Skim the rest.
6. SQL: any solid book or course on joins, GROUP BY, indexes, transactions (e.g. *Learning SQL*, Beaulieu). Practice weekly.
7. Algorithms/data structures basics (e.g. *Grokking Algorithms*): enough for junior interviews.

**Free courses:** Harvard CS50P (Python) and CS50 SQL are good for filling gaps.

**Official docs beat tutorials:** Python, `sqlite3`, FastAPI, `python-telegram-bot`, pytest. For the agent stage: the Anthropic API docs on tool use.

**Security and finance awareness (just awareness, not a goal):** OWASP Top 10, how secrets are stored (`.env`, never in Git), what PCI DSS and SOC 2 are, and what "open banking" / Plaid-style APIs do.

**Newsletters/podcasts (pick 1-2, don't drown):** Python Weekly or Real Python for coding; Money Stuff (Matt Levine) for how finance really works; Fintech Business Weekly or Net Interest for fintech news.

**Habit:** one hour a week, not a day. Read job postings for my target titles and write down the skills that repeat. That list is the real syllabus.

---

## 20. Pattern Lab (practice, local only)

`lab/` has a plant-watering practice project (not committed) with failing pytest tests I fill in.
```
cd lab
../.venv/bin/python -m pytest -x -q
```
Exercises 1-2 first (`domain.py`), then 3-6 (`repository.py`), then 7-9 (`services.py`), then 10 (`adapters.py`).
Loop: **predict -> red -> green -> refactor.** When stuck over 20 minutes, ask with my code and the full error.

### This week (Dec 17-20)
- [ ] Lab exercises 1 and 2
- [ ] Half-page, plain-English explanation of the BOM script, step by step
- [ ] Ask one of the 5 coworkers how much time the script saves per use (resume number)
- [ ] Look at job postings in Fort Lauderdale, Miami and remote; list repeated skills and titles

---

## 21. Concept: the shape of a test (pytest)

A test runs my function and **asserts** the answer is what I expect. `assert` means "this must be true": if it's false, the test fails.

### Shape 1: check the answer

```python
def test_name_of_test():
    assert function_i_want_to_test(value_it_takes) == expected_value
```

"When I give my function **this**, I expect **that** back."

```python
def test_parse_time_minutes_and_seconds():
    assert parse_time("45:30") == 2730
```

### Shape 2: check that it raises an error

```python
import pytest

def test_name_of_test():
    with pytest.raises(ErrorType):
        function_i_want_to_test(bad_value)
```

"When I give my function **this bad thing**, I expect it to **complain** with this error." If no error happens, the test fails.

```python
def test_parse_time_text_only():
    with pytest.raises(ValueError):
        parse_time("abc")
```

`ErrorType` is the kind of error I expect, like `ValueError`, `KeyError` or `ZeroDivisionError`.

### Longer tests: Arrange, Act, Assert

When a test needs setup, split it into 3 steps:

```python
def test_round_trip():
    original = "1:05:30"                             # Arrange: set things up
    result = convert_to_hours(parse_time(original))  # Act: run the code
    assert result == original                        # Assert: check the answer
```

**Round trip test:** two functions that do opposite jobs should give back what I started with. I don't need to know the middle value.

### Rules

- File names start with `test_` and function names start with `test_`, or pytest ignores them.
- Give tests long names that describe the situation, so a failure tells me what broke.
- **One idea per test.**
- Other checks work too: `assert result > 0`, `assert "Nike" in result`, `assert result is None`.
- Break a test on purpose once, to prove it really checks something.
- Writing a test forces a decision: what *should* `parse_time("45")` return? Decide, then make the test match.
- Run all tests with `pytest` (or `pytest -q` for short output).

---

## 22. Concept: reading errors and pytest failures

### How to read a pytest failure (4 steps)

1. **Start at the bottom, with the summary.** `FAILED test_models.py::test_distance_value_zero - Failed: DID NOT RAISE ValueError` tells me **which test** failed and **what kind** of problem it was.
2. **Find the `>` line: where.** The arrow points at the exact line that failed. `test_models.py:20` under it is the file and line number.
3. **Read the `E` lines: what.** `E` = Error, pytest's explanation in plain words. Lines starting with `+ where` show the actual values, for example `where 0 = Run(...).distance`.
4. **Ask: what did I expect, and what actually happened?** The error says *what*. I figure out *why* by following the code step by step.

**Habit:** before changing any code, fill in this sentence:

> "I expected ___ to happen, but ___ happened, because ___."

If I can't fill in the "because", add a `print()` to see what's going on. Don't change things at random until it passes.

### Error types to recognize

| Error | Means |
|---|---|
| `AssertionError` | My `assert` was false: I got a different answer than expected |
| `DID NOT RAISE` | I expected an error (`pytest.raises`) and none happened |
| `AttributeError` | I asked an object for something it doesn't have (typo, old name, or wrong object) |
| `TypeError` | Wrong kind of value (like `"45:30" / 5`), or the wrong number of arguments |
| `NameError` | I used a name Python has never heard of (typo, or forgot to import) |
| `ValueError` | Right type but bad value, like `int("abc")` |
| `SyntaxError` | Python can't even read the file (like `raise.ValueError`). Nothing in the file runs. |
| `KeyError` | A dict doesn't have that key. Use `.get()` if it might be missing. |
| `ZeroDivisionError` | I divided by 0 |
| `sqlite3.IntegrityError` | The database refused to save, for example a foreign key pointing to a row that doesn't exist |

### Real examples I hit

- **`AttributeError: 'float' object has no attribute 'distance'`**: I called `Run.pace(dis/sec)` on the **class**, so `self` became a float. pytest showed `self = 0.00207...`, which was the clue. Fix: call it on the object, `run.pace()`.
- **`AttributeError: 'Run' object has no attribute 'time_in_seconds'`**: I renamed a field but forgot to update the method. It only showed up when `pace()` was actually **called**, which is why tests matter.
- **`DID NOT RAISE ValueError`**: inside `pytest.raises` I only **read** `run.distance`. Reading a value never raises. The `raise` lives inside `pace()`, so the block has to call `run.pace()`.
- **`AssertionError: assert 0`**: `assert run.distance` with distance `0` fails, because `0` counts as false. Don't put `assert` inside `pytest.raises`; just do the action that should fail.

---

## 23. Concept: the domain model and validation rules (Stage 3, Part 1)

### What "domain" means

The **domain** is the real-world thing my app is about: **running and sneakers**. The **domain model** is my code's version of its **rules**:

- A run can't have a distance of 0 or less
- Heart rate zones go from 1 to 5
- A sneaker is worn out after 400 miles (Part 2)

These rules are true **however** the data is stored (SQLite, a spreadsheet) and **however** it's typed in (terminal, phone, website). So they live in `models.py`, the center of the app, not in the menus or the database code.

**Big idea from *Architecture Patterns with Python*:** keep the rules in one place, in plain Python, away from the database and the screen. Then they're easy to find, easy to test, and every part of the app follows them.

### The problem: bad objects could exist

Before Part 1, this worked with no error:

```python
run = Run("2026-12-22", "easy", 0, 6300, 145, 2, 1)   # distance 0, no complaint
```

The error only showed up **later**, when something called `run.pace()`. That's the same lesson as quiz #7 and #14: **bad data that isn't stopped right away causes a crash somewhere else later.**

New rule: **a run with distance 0 shouldn't be possible to create at all.**

### The tool: `__post_init__`

`@dataclass` writes `__init__` for me. If I write a method called **`__post_init__`**, Python runs it **automatically, right after** the fields are filled in ("post" = after).

```python
@dataclass
class Run:
    date: str
    run_type: str
    distance: float
    duration_seconds: int
    avg_hr: int
    zone: int
    sneaker_id: int
    id: int | None = None

    def __post_init__(self):
        if self.distance <= 0:
            raise ValueError("Distance must be greater than 0.")
        if self.duration_seconds <= 0:
            raise ValueError("Duration must be greater than 0.")
        if not 1 <= self.zone <= 5:
            raise ValueError("Zone must be between 1 and 5.")
```

- **One `__post_init__` per class**, with all the checks inside it, one `if` per rule. A second `__post_init__` would replace the first.
- **Not every field needs a rule.** Ask: *"Would this value be impossible in real life?"* A 0-mile run or zone 9 is impossible, so they get a rule. A run type I've never heard of isn't impossible, so it doesn't.
- `1 <= self.zone <= 5` reads like math class: "zone is between 1 and 5". I raise when it's **not** true.
- `if not self.model` uses truthiness: an empty string `""` counts as false.
- Give each rule its **own clear message**, so I know which rule failed.

**Why it's stronger than `ask_number`:** `ask_number` only protects the terminal. `__post_init__` protects **every** way a run gets created: terminal, website, phone, or my own buggy code.

**Side effect:** `pace()` doesn't need its own `distance <= 0` check anymore. A run with a bad distance can't exist, so that check could never be true. Delete code that can never run.

### `__post_init__` vs tests

| | `__post_init__` (the bouncer) | Tests (the manager checking the bouncer) |
|---|---|---|
| Runs when? | Every time the app creates an object | Only when I run `pytest` |
| Protects | My **data** | My **code** |
| Part of the app? | Yes | No |
| Who it's for | Everything that creates objects, including my own code | Me, the developer |

I need **both**. Without the bouncer, bad data gets in. Without tests, I don't **know** the bouncer works (maybe I wrote `>=` instead of `<=`, which I've done before).

**Every rule in `__post_init__` gets a test.**

### Which line goes inside `with pytest.raises`?

**The rule: the line that should raise the error goes inside the `with`.**

`pytest.raises` is a **net**: it only catches errors that happen **inside** it. An error before the net crashes the test.

Go through the test line by line and ask: **"Should this line work, or fail?"**
- **Should work** → outside the `with` (save it in a variable if I need it later)
- **Should fail** → inside the `with`

**Before Part 1**, creating the run worked and `pace()` failed:

```python
def test_distance_value_zero():
    run = Run("2026-12-21", "long", 0, 6300, 145, 2, 3)   # should work → outside
    with pytest.raises(ValueError):
        run.pace()                                       # should fail → inside
```

**After Part 1**, the bouncer stops the run at creation, so `Run(...)` is the line that fails:

```python
def test_distance_value_zero():
    with pytest.raises(ValueError):
        Run("2026-12-21", "long", 0, 6300, 145, 2, 3)     # should fail → inside
```

No variable here: the run is never created, so there's nothing to save.

| Test | `Run(...)` should... | `pace()` should... | Inside the `with` |
|---|---|---|---|
| Pace is 480 | work | work | nothing (no `with` at all) |
| Distance 0, old design | work | fail | `run.pace()` |
| Distance 0, now | **fail** | never reached | `Run(...)` |
| Zone 6 | **fail** | never reached | `Run(...)` |

**My mistake:** I wrote `run = Run(..., zone=6, ...)` and then `assert run.zone <= 5`. The run never exists, because the error happens on the first line, before any check. 6 tests failed, but each failure showed **my own error message**, which proved the bouncer worked; the tests were just asking the wrong question.

**When the design changes, tests have to change too.** The error moved from `pace()` to `Run(...)`, so the tests had to move with it. The failing tests showed me exactly which ones.

### How to decide what a test checks

Before writing a test, ask: **"When I do this, what should happen?"**

- **"It should work and give me ___"** → assert shape: `assert run.pace() == 480`
- **"It should be refused"** → raises shape, with the refused action inside: `with pytest.raises(ValueError): Run(...)`

### Good habits for these tests

- **One bad value per test.** A raises test passes for **any** `ValueError`. If a zone test also had distance `0`, it would pass because of the **distance** rule, and I'd never know the zone rule was broken.
- **Check which error with `match=`:**
  ```python
  with pytest.raises(ValueError, match="Zone"):
      Run("2026-12-22", "long", 13.1, 6300, 145, 6, 3)
  ```
  This only passes if the error message contains "Zone".
- **Test the edges.** Zone `1` and zone `5` should be **allowed**. Testing the exact edges catches `<` vs `<=` mistakes.
- **Names say what's tested:** `test_<what>_<situation>_<expected result>`, for example `test_zone_six_is_rejected`. My `test_duration_greater_than_zero` actually tested duration **0**, so the name said the opposite of the test.

---

## 24. Concept: sneaker miles, strong tests, and `is` vs `==` (Stage 3, Part 2)

### How does a sneaker know its miles?

**Store facts, calculate the rest** (same as the investing question). The runs are the facts. If I stored `total_miles` on the sneaker, I'd have to remember to update it every time I add, edit or delete a run, and one mistake makes the numbers wrong. So I **calculate** it.

A sneaker doesn't contain its runs, so I **give it the runs**:

```python
MAX_SNEAKER_MILES = 400   # ALL CAPS = a constant, a value that never changes

@dataclass
class Sneaker:
    ...
    def total_miles(self, runs):
        total = 0
        for run in runs:
            if run.sneaker_id == self.id:   # only MY runs
                total = total + run.distance
        return total

    def is_worn_out(self, runs):
        return self.total_miles(runs) >= MAX_SNEAKER_MILES
```

- A method can take parameters besides `self`: `self` is the sneaker, `runs` is the list I hand it.
- A method can call another method through `self`: `self.total_miles(runs)`.
- Put the limit in a **constant** at the top instead of writing `400` inside the method. To change it, I change one line.

### Return the comparison directly

A comparison like `450 >= 400` **already is** `True` or `False`. These two do exactly the same thing:

```python
# Long version
if self.total_miles(runs) >= MAX_SNEAKER_MILES:
    return True
return False

# Short version
return self.total_miles(runs) >= MAX_SNEAKER_MILES
```

The long version is like asking "Is it raining? If yes, say yes. If no, say no." The short version just asks "Is it raining?"

### The domain returns facts, not messages

My first `is_worn_out` returned the text `"Sneaker needs to be changed."`, and `None` when it wasn't worn out (no `return` for that case). Two problems:
- It should always answer the question: **`True` or `False`**.
- The sneaker shouldn't decide **what to show on screen**. A website might show a red icon, the terminal might print a message. Same rule as `pace()` returning `480` and not `"8:00"`.

Display code decides how to show it: `if sneaker.is_worn_out(runs): print("Time for new shoes!")`

### `>` vs `>=`: what my choice really means

`>` vs `>=` only changes **one exact value**: a shoe at exactly 400.0 miles. "400 isn't set in stone" is a reason about **which number** to pick (maybe 450). A clear reason for `>=`: **"when a shoe reaches the limit, I want the warning."** Whatever I pick, test that exact edge.

### Strong tests: would a bug make it fail?

Every `assert` needs to be true to pass. The real question is: **"If my code had a bug, would this assert become false?"**

| Assert | Right answer (15) | Buggy answer (18) | Good test? |
|---|---|---|---|
| `total <= 400` | ✅ passes | ✅ **also passes** | ❌ can't tell them apart |
| `total == 15` | ✅ passes | ❌ fails | ✅ catches the bug |

Work out the **exact** answer by hand and compare to it.

### A passing test isn't always a good test

My `test_sneaker_is_still_good_to_use` passed, but the sneaker was **id 3** and the runs were for sneakers **1 and 2**. It passed because sneaker 3 had **0 miles**, not because 235 miles is under 400. Same mismatch made `test_sneaker_is_worn_down` fail: `assert False == True`, and the `where ... id=3` line was the clue.

A test has to pass **for the right reason**. The cause was **copy and paste**: I copied the runs and changed the sneaker id but not the runs' ids.

### Stop copy-pasting: helper functions and fixtures

**Tool 1, a helper function with defaults**, for many slightly different objects:

```python
def make_run(distance=5.0, sneaker_id=1, zone=2, duration_seconds=1800):
    return Run("2026-12-20", "easy", distance, duration_seconds, 140, zone, sneaker_id)

runs = [
    make_run(distance=5.0),
    make_run(distance=10.0),
    make_run(distance=3.0, sneaker_id=2),   # different sneaker, easy to see
]
```

`distance=5.0` is a **keyword argument**: I give the value **by name**, so order doesn't matter and I can skip anything with a default. Each test only shows **what matters** for it.

**Tool 2, a pytest fixture**, for the same object in many tests:

```python
@pytest.fixture
def sneaker():
    return Sneaker("Nike", "Pegasus 41", id=1)

def test_no_runs_means_zero_miles(sneaker):   # same name → pytest passes it in
    assert sneaker.total_miles([]) == 0
```

Every test gets a **fresh** sneaker, so tests stay independent.

| Situation | Use |
|---|---|
| Many slightly different objects (runs with different distances) | Helper function with defaults (`make_run`) |
| The same object in many tests (one sneaker) | Fixture |

With a `sneaker` fixture at id 1 and `make_run` defaulting to `sneaker_id=1`, the ids match automatically. I only write a sneaker id when I **mean** a different shoe.

### `is` vs `==`

**`==` checks "equal value":** "are these two things equal?"
**`is` checks "the exact same thing":** there's only **one** `True`, one `False` and one `None` in all of Python.

The surprise: underneath, `True` acts like `1` and `False` like `0`:

```python
1 == True     # True  😮
0 == False    # True  😮
1 is True     # False ✅
```

So if `is_worn_out` had a bug and returned `1` instead of `True`:

```python
assert sneaker.is_worn_out(runs) == True   # 1 == True → passes, bug NOT caught
assert sneaker.is_worn_out(runs) is True   # 1 is True → fails, bug caught
```

| Comparing to... | Use |
|---|---|
| `True`, `False`, `None` | `is` (`is True`, `is False`, `is None`) |
| Anything else (numbers, text, objects) | `==` (`== 15`, `== "Nike"`) |

---

## 25. Cheat sheet: when do I need each pattern?

**The big rule: start simple. Add a pattern when I feel the pain it fixes.** Every pattern costs more files and more code, so it has to earn its place. The order I learned them in (tests → classes → domain → repository...) is a **learning** order, not a checklist for every project.

Interview version: not "I used a repository" but "I used a repository **because** ___."

### Always (every project, even small ones)

- **Git** with clear commits, one branch per feature
- **Some tests**, at least for the logic that would hurt if it broke
- **Files with one job each**
- **Store facts, calculate the rest**
- **Validate data right away** (the bouncer at the door)

### Pattern by pattern

#### Functions
- **Use when:** I'm writing the same lines twice, or a chunk of code has one clear job I can name.
- **Signal:** copy and paste. ("I wrote the menu loop 3 times" → `run_menu`.)
- **Skip when:** the code runs once and is 3 lines long.

#### Tests (pytest)
- **Use when:** the code has logic that can be wrong: math, rules, conversions, edge cases.
- **Signal:** "I keep running the program and typing things to check it still works." Or: "I'm scared to change this because something might break."
- **Skip when:** the code only moves data around with no decisions (like a plain `print`).
- **Check:** "If this broke, would I notice right away?" If not, test it.

#### Helper functions and fixtures in tests
- **Use when:** I'm building the same objects again and again in tests.
- **Signal:** copy-pasted `Run(...)` lines, or a test bug from copying (like my sneaker id 3 mistake).
- `make_run(...)` with defaults for **many slightly different** objects; `@pytest.fixture` for **the same** object in many tests.

#### Classes / `@dataclass`
- **Use when:** several values always travel together and describe **one thing** (a run, a sneaker).
- **Signal:** unpacking long tuples like `for id, date, run_type, distance, ... in result`, or reading `row[3]` and having to count to know what it is.
- **Skip when:** it's just one value, or a function does the job and nothing needs to be "remembered".

#### Domain rules (`__post_init__`, methods on the class)
- **Use when:** my app has **rules** that are true no matter how the data is stored or typed in ("zone is 1–5", "worn out at 400 miles").
- **Signal:** the same check is written in several places (menu, input, database code), or bad data got in and crashed something later.
- **Skip when:** the app has no real rules. It just saves and shows what the user typed (a plain notes app).
- **Check:** "Would this value be **impossible** in real life?" Then it's a rule for `__post_init__`.

#### Repository (Stage 4, in progress, see section 26)
- **What it is:** one place that knows how to save and load my objects. The rest of the app says `repo.add(run)` and never writes SQL.
- **Use when:** SQL is spread across many files, or I can't test my logic without a real database.
- **Signal:** "I changed one table column and had to fix 5 files." Or: "My tests need `tracker.db` to run."
- **Skip when:** there's one small file that talks to the database, and it's easy to follow.

#### Service layer (Stage 5, not learned yet)
- **What it is:** functions for **what the app does** ("add a run", "show worn-out sneakers") with no `input()` or `print()` inside.
- **Use when:** the app has, or will have, **more than one front door** (terminal + website + phone), or the menu code is full of logic.
- **Signal:** "I'd have to copy this whole function to make the website do the same thing." Or: "I can't test this because it calls `input()`."
- **Skip when:** there's only one front door and it will stay that way.

#### Unit of Work / transactions (Stage 6, not learned yet)
- **What it is:** saving several things **all or nothing**. Either every change is saved, or none are.
- **Use when:** one action changes **more than one thing**, and half-saved data would be wrong (move money from A to B; add a run and update a total).
- **Signal:** "If the program crashed in the middle, my data would be half updated."
- **Skip when:** each action saves just one row.

#### Pydantic (Stage 8, with FastAPI)
- **What it is:** a class that **checks and converts** data, unlike a dataclass, whose types are only labels.
- **Use when:** messy data comes **in from outside**: a web request, JSON from an API, a file.
- **Signal:** "This data comes from someone else and I can't trust it."
- **Skip when:** the data is created inside my own code. A dataclass is enough there.

#### Indexes (Stage 7, not learned yet)
- **What it is:** like the index at the back of a book. It lets the database find rows without reading every one.
- **Use when:** a query is **slow** because the table is big, and I often search by the same column.
- **Signal:** "Searching runs by date got slow once I had thousands of them."
- **Skip when:** the table is small. A few hundred rows are always fast.

#### Migrations (Stage 7, not learned yet)
- **What it is:** a safe, repeatable way to **change a table that already has data** (add a column, add `NOT NULL`).
- **Use when:** the table already has real data I can't lose, and it needs to change.
- **Signal:** "I changed `CREATE TABLE` in `db.py` and nothing happened" (because of `IF NOT EXISTS`). Or: "my class and my table disagree."
- **Skip when:** it's test data I can delete and recreate.

### Quick decision table

| I notice... | Reach for |
|---|---|
| Copy and paste in my code | A function |
| Copy and paste in my tests | `make_run`-style helper or a fixture |
| "I keep checking this by hand" / "I'm scared to change it" | Tests |
| Long tuples, `row[3]`, counting positions | A class / dataclass |
| The same rule checked in many places, or bad data got in | Domain rules (`__post_init__`, methods) |
| SQL spread everywhere; tests need the real database | Repository |
| Logic stuck inside `input()`/`print()`; a second front door is coming | Service layer |
| Half-saved data would be wrong | Unit of Work / transaction |
| Data comes from outside and can't be trusted | Pydantic |
| Queries got slow on a big table | Index |
| A table with real data needs to change | Migration |

### Sizing a new project

| Project | What it needs |
|---|---|
| **Tiny script** (rename files, one-off report) | Functions, maybe a test for the tricky part |
| **Small app** (to-do list, simple CRUD API) | Functions or a few classes, tests, separate files |
| **App with real rules** (my tracker) | Domain model + tests; repository once the SQL gets messy |
| **Bigger app** (several front doors, a team, data that must stay correct) | All of it: domain, repository, service layer, unit of work |

---

## 26. Concept: `make_run` with defaults, and the repository (Stage 4, Part 1)

### Finishing Stage 3: stronger tests

**`make_run` = "the usual, but..."** Like ordering "the usual burger, but with extra cheese." Every field has a default that makes a **valid** run, and the test only says what's different:

```python
def make_run(date="2026-12-23", run_type="easy", distance=5.0, duration_seconds=6300,
             avg_hr=145, zone=2, sneaker_id=2):
    return Run(date, run_type, distance, duration_seconds, avg_hr, zone, sneaker_id)

make_run(zone=6)                       # a normal run, except the zone is 6
make_run(distance=300, sneaker_id=3)   # 300 miles on sneaker 3
```

- `zone=6` is a **keyword argument**: I name the value I'm changing, so I don't have to count positions.
- It lives in **`test_models.py`**, not in `models.py`. It builds fake runs with made-up dates, and only tests need that. (The crash-test dummy stays on the test track, not inside the car.)
- Rules: the defaults must pass the bouncer (`__post_init__`). If the test's answer **depends** on a value, write it in the call even when it matches the default.
- Parameter names should match the class's field names (`duration_seconds`, not `time`).

**Fixture vs `make_run`:** `@pytest.fixture` hands every test **the same** ready-made object (pytest sees the parameter name and passes it in; I never call it myself). It pays off when setup is long, like a database connection. For a one-line `Sneaker(...)`, `make_run` style was enough.

**Two asserts, two different bugs.** In the exactly-400 test:

```python
assert sneaker.total_miles(runs) == 400      # catches wrong adding
assert sneaker.is_worn_out(runs) is True     # catches > instead of >=
```

If I keep only the second one and `total_miles` wrongly returns 500, `500 >= 400` is still True, so the test still passes. **Mutation experiment:** changing `>=` to `>` should break exactly **1** test, the edge one (exactly 400). 450 and 135 give the same answer either way. That's why edge tests matter.

**`FAILED` vs `ERROR` in pytest:** `F` = the code ran but an assert was wrong (what a mutation should cause). `E` or a `SyntaxError`/`NameError` = the code broke before it could check (usually a typo).

### The repository = the librarian

Before, every function wrote its own SQL and got back **tuples**. A repository is one place that does the SQL and hands back **objects**:

```
menus → running.py → REPOSITORY → database
                          ↓
                  hands back Run objects
```

My first one, in `repository.py`:

```python
class SqliteRunRepository:
    def list(self):
        with connect() as conn:
            rows = conn.execute(
                "SELECT date, run_type, distance, time, avg_hr, zone, sneaker_id, id FROM Runs"
            ).fetchall()
        runs = []
        for date, run_type, distance, duration_seconds, avg_hr, zone, sneaker_id, id in rows:
            runs.append(Run(date, run_type, distance, duration_seconds, avg_hr, zone, sneaker_id, id))
        return runs
```

**Why it helps:**
- `view_runs` has **no SQL** now. It asks and prints.
- The "row → `Run`" translation lives in **one place**. If the table changes, I fix one function, not every `SELECT`.
- The table column is `time`, but the class field is `duration_seconds`. Translating names is the repository's job.
- Every row goes through the bouncer when it becomes a `Run`, so bad data is stopped right here.
- I get **objects with methods**: `run.pace()` finally works in the app. A tuple could never do that.

### Tuple unpacking: order is everything

```python
person = ("Elvis", 30, "Miami")
name, age, city = person     # matched by POSITION, not by name
age, name, city = person     # no error, just quietly wrong data!
```

The variables must be in the **same order as the `SELECT`**, not some other query's order. Wrong count → `ValueError: not enough values to unpack` / `too many values to unpack (expected 7)` (I hit that one when I removed `id` from the `for` line but the `SELECT` still gave 8 values).

**`row.date` doesn't work on a tuple.** Tuples have no names inside: `AttributeError: 'tuple' object has no attribute 'date'`.

**Empty loop trap:** my first `list()` had that bug but printed `[]` with no error, because the table was empty and the loop ran **zero times**. Code inside a loop that never runs can't crash. Test with real data.

### `()` makes an object

`()` means "call this." I can call functions, methods, **and classes**. Calling a class makes a new object:

| I write | What it is | What `()` does |
|---|---|---|
| `SqliteRunRepository()` | a class | makes an object |
| `repo.list()` | a method | runs the method |
| `print("hi")` | a function | runs the function |

```python
repo = SqliteRunRepository()   # step 1: make the librarian (empty () because no fields)
runs = repo.list()             # step 2: ask it for runs. Python fills in self
```

My bug: `result = SqliteRunRepository` (no `()`) → that's the cookie cutter, not a cookie → `TypeError: list() missing 1 required positional argument: 'self'`. Same with `run.pace` without `()`: it passes the method itself, not its answer.

Rule of thumb: a **Capital Letter** name is usually a class, and `Name()` gives me an object.

### Fields vs methods

| | Comes from | Use it |
|---|---|---|
| `run.distance` | a **field**, filled from a database column | no `()` |
| `run.pace()` | a **method**, code in the `Run` class | `()` |

There's no `pace` column. The database stores facts, and the class calculates the rest.

Moving from tuples to objects: `for id, date, ... in runs:` → `TypeError: cannot unpack non-iterable Run object`. The fix is `for run in runs:` and then `run.date`, `run.distance`. Forgetting `run.` doesn't crash, it prints junk: `{id}` printed `<built-in function id>` and `{date}` printed `<class 'datetime.date'>`. **Read the output, not just "did it crash."**

### Imports don't chain

`repository.py` imports `Run`, but that does **not** give `running.py` the name `Run`. Each file only knows what **it** imports.

> **Import a name when I write that name in my file.** Using an object someone handed me needs no import. The object carries its methods with it.

`repository.py` writes `Run(...)` → needs `from models import Run`. `running.py` only receives runs and calls `run.pace()` → no import of models needed. It does write `SqliteRunRepository()` → imports that.
