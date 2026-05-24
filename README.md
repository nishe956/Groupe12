# GymX — Membership Manager

> PRG1406 · Advanced Programming (Python and C)  
> Group Assignment 1 · Burkina Institute of Technology  
> Deadline: Sunday 24 May 2026

---

## What the program does

**GymX Membership Manager** is a command-line application for registering gym members.  
The operator enters each member's personal details, chooses a subscription plan, and receives a complete summary screen including BMI analysis and fee breakdown.

The application domain is **gym membership management** — all data types, classes, and methods are coherent within this context.

---

## Project structure

```
.
├── gym_manager.py   ← main program (all four parts)
└── README.md        ← this file
```

---

## How to run

**Requirements:** Python 3.8 or higher — no external libraries needed.

```bash
python3 gym_manager.py
```

Follow the prompts. The program will ask for 10 inputs, validate each one, and display a summary.  
When finished, choose `no` to exit or `yes` to register another member.

---

## Classes

### `Person` (parent)

| Element | Details |
|---|---|
| Attributes | `name` (str), `age` (int), `email` (str) |
| `__str__` | Returns a readable string representation (**Part 3**) |
| `__eq__` | Compares two persons by email — detects duplicates (**Part 3**) |

### `Member(Person)` (child)

Inherits from `Person` via `class Member(Person)` and calls `super().__init__()`.

| Element | Details |
|---|---|
| New attributes | `plan`, `weight_kg`, `is_active`, `sessions_attended`, `_height_m`, `_phone`, `_gym_name` |
| `__str__` | Overrides parent — shows plan, status, sessions (**Part 3**) |
| `__len__` | Returns `sessions_attended` (**Part 3**) |
| `attend_session()` | Increments the session counter |
| `monthly_fee()` | Returns the fee for the member's plan |
| `bmi()` | Calculates Body Mass Index |
| `bmi_category(bmi)` | **`@staticmethod`** — returns WHO category label (**Part 4**) |
| `available_plans()` | **`@classmethod`** — returns a formatted plan list (**Part 4**) |

---

## Assignment checklist

### Part 1 — Fix the Foundations
- [x] All four data types used: `str`, `int`, `float`, `bool`
- [x] Correct boolean: `is_active = input(...).strip().lower() in ("yes", "y")`
- [x] 10+ `input()` calls with correct type casting
- [x] 3+ meaningful arithmetic expressions (`annual_fee`, `cost_per_session`, `bmi_delta`)
- [x] Input validation with `while` loop + `try/except`, re-prompt on bad input
- [x] f-strings for all output + clear summary screen

### Part 2 — Inheritance
- [x] Parent class: `Person`
- [x] Child class: `Member(Person)` — a Member **is a** Person
- [x] `super().__init__()` called in `Member.__init__`
- [x] Child adds new attributes and methods not present in the parent

### Part 3 — Magic Methods
- [x] `__str__` — on both `Person` and `Member` (overridden)
- [x] `__eq__` — email-based equality on `Person`
- [x] `__len__` — returns `sessions_attended` on `Member`

### Part 4 — Decorators
- [x] `@staticmethod` — `Member.bmi_category(bmi_value)`: no instance needed, pure utility
- [x] `@classmethod` — `Member.available_plans()`: accesses `cls.PLANS` class data

---

## Example session

```
╔══════════════════════════════════════════════╗
║         GymX — Membership Manager           ║
║      PRG1406 · Group Assignment 1           ║
╚══════════════════════════════════════════════╝

══════════════════════════════════════════════════
         NEW MEMBER REGISTRATION
══════════════════════════════════════════════════
Full name          : Zanga Figue
Age (years)        : 22
Email address      : zanga@gymx.bf
...

══════════════════════════════════════════════════
              MEMBER SUMMARY
══════════════════════════════════════════════════
  Name            : Zanga Figue
  Plan            : Premium
  Status          : ✓ Active
  Sessions        : 12 (tracked via __len__)
  BMI             : 23.83 → Normal weight
  Monthly fee     : 18,000 FCFA
  Annual fee      : 216,000 FCFA
  Object repr     : Member: Zanga Figue | Age: 22 | Plan: Premium | ...
══════════════════════════════════════════════════
```

---

## Authors


| *DORI Marie , KAGAMBEGA Saturnin , NACOULMA Betsaleel , NIKIEMA Marieta , TRAORE Matthias * | Development |

*Burkina Institute of Technology — May 2026*
