"""
PRG1406 — Advanced Programming (Python and C)
Group Assignment 1
Domain: Gym Membership Management System
"""


# ─────────────────────────────────────────────
# Part 2 & 3 — Classes with Inheritance and Magic Methods
# ─────────────────────────────────────────────

class Person:
    """Base class representing a person."""

    def __init__(self, name: str, age: int, email: str):
        self.name = name
        self.age = age
        self.email = email

    # Part 3 — Magic method: human-readable representation
    def __str__(self) -> str:
        return f"Person(name='{self.name}', age={self.age}, email='{self.email}')"

    # Part 3 — Magic method: equality comparison
    def __eq__(self, other) -> bool:
        if not isinstance(other, Person):
            return False
        return self.email == other.email


class Member(Person):
    """
    Child class: a Member IS a Person (inheritance).
    Adds membership-specific attributes and methods.
    """

    PLANS = {
        "basic":    {"monthly_fee": 5000.0,  "sessions_per_week": 3},
        "standard": {"monthly_fee": 10000.0, "sessions_per_week": 5},
        "premium":  {"monthly_fee": 18000.0, "sessions_per_week": float("inf")},
    }

    def __init__(self, name: str, age: int, email: str,
                 plan: str, weight_kg: float, is_active: bool):
        # Call the parent constructor
        super().__init__(name, age, email)

        # New attributes specific to Member
        self.plan = plan.lower()
        self.weight_kg = weight_kg
        self.is_active = is_active
        self.sessions_attended = 0

    # Part 3 — Override __str__ for Member
    def __str__(self) -> str:
        status = "Active" if self.is_active else "Inactive"
        return (
            f"Member: {self.name} | Age: {self.age} | "
            f"Plan: {self.plan.capitalize()} | Status: {status} | "
            f"Sessions attended: {self.sessions_attended}"
        )

    # Part 3 — Magic method: __len__ returns sessions attended
    def __len__(self) -> int:
        return self.sessions_attended

    def attend_session(self):
        """Record one gym session."""
        self.sessions_attended += 1

    def monthly_fee(self) -> float:
        """Return the monthly fee for this member's plan."""
        return Member.PLANS[self.plan]["monthly_fee"]

    def bmi(self) -> float:
        """Calculate BMI — requires height stored separately."""
        # BMI stored as simple ratio; height captured at registration
        return self.weight_kg / (self._height_m ** 2) if hasattr(self, "_height_m") else 0.0

    # Part 4 — @staticmethod: belongs to the class concept, not an instance
    @staticmethod
    def bmi_category(bmi_value: float) -> str:
        """Return WHO BMI category label."""
        if bmi_value < 18.5:
            return "Underweight"
        elif bmi_value < 25.0:
            return "Normal weight"
        elif bmi_value < 30.0:
            return "Overweight"
        else:
            return "Obese"

    # Part 4 — @classmethod: factory that creates a Member from a plan code
    @classmethod
    def available_plans(cls) -> str:
        """Return a formatted list of available plans."""
        lines = ["Available Plans:"]
        for name, info in cls.PLANS.items():
            sessions = (
                "Unlimited" if info["sessions_per_week"] == float("inf")
                else str(info["sessions_per_week"])
            )
            lines.append(
                f"  - {name.capitalize():<10} "
                f"{info['monthly_fee']:>8.0f} FCFA/month  |  "
                f"{sessions} sessions/week"
            )
        return "\n".join(lines)


# ─────────────────────────────────────────────
# Part 1 — Input utilities with validation
# ─────────────────────────────────────────────

def get_str(prompt: str) -> str:
    """Read a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ✗ This field cannot be empty. Please try again.")


def get_int(prompt: str, min_val: int = 0, max_val: int = 150) -> int:
    """Read an integer within [min_val, max_val]."""
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val <= value <= max_val:
                return value
            print(f"  ✗ Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  ✗ Invalid input. Please enter a whole number.")


def get_float(prompt: str, min_val: float = 0.0) -> float:
    """Read a positive float."""
    while True:
        try:
            value = float(input(prompt).strip())
            if value >= min_val:
                return value
            print(f"  ✗ Value must be at least {min_val}.")
        except ValueError:
            print("  ✗ Invalid input. Please enter a number (e.g. 72.5).")


def get_bool(prompt: str) -> bool:
    """Read a yes/no answer — correct boolean from string comparison."""
    while True:
        raw = input(prompt).strip().lower()
        if raw in ("yes", "y"):
            return True
        if raw in ("no", "n"):
            return False
        print("  ✗ Please answer 'yes' or 'no'.")


def get_plan(prompt: str) -> str:
    """Read a valid plan name."""
    valid = list(Member.PLANS.keys())
    while True:
        value = input(prompt).strip().lower()
        if value in valid:
            return value
        print(f"  ✗ Invalid plan. Choose from: {', '.join(valid)}.")


# ─────────────────────────────────────────────
# Main program
# ─────────────────────────────────────────────

def register_member() -> Member:
    """Collect all inputs and return a Member instance."""
    print("\n" + "═" * 50)
    print("         NEW MEMBER REGISTRATION")
    print("═" * 50)

    # 10+ input() calls with correct casting
    name       = get_str("Full name          : ")           # str  — input 1
    age        = get_int("Age (years)        : ", 15, 80)   # int  — input 2
    email      = get_str("Email address      : ")           # str  — input 3
    phone      = get_str("Phone number       : ")           # str  — input 4
    weight_kg  = get_float("Weight (kg)      : ", 30.0)    # float — input 5
    height_m   = get_float("Height (m)       : ", 0.5)     # float — input 6

    print()
    print(Member.available_plans())
    plan = get_plan("\nChoose a plan      : ")               # str  — input 7

    sessions   = get_int("Sessions attended so far: ", 0, 10000)  # int — input 8
    is_active  = get_bool("Is membership active? (yes/no): ")     # bool — input 9
    gym_name   = get_str("Gym branch name    : ")                  # str  — input 10

    member = Member(name, age, email, plan, weight_kg, is_active)
    member._height_m = height_m
    member.sessions_attended = sessions
    member._phone = phone
    member._gym_name = gym_name

    return member


def show_summary(member: Member):
    """Display the final summary screen using f-strings."""
    bmi_val  = member.bmi()
    category = Member.bmi_category(bmi_val)
    fee      = member.monthly_fee()

    # Arithmetic expressions
    annual_fee       = fee * 12                                          # expr 1
    cost_per_session = fee / max(member.sessions_attended, 1)           # expr 2
    bmi_delta        = round(bmi_val - 22.5, 2)                         # expr 3 (diff from normal midpoint)

    print("\n" + "═" * 50)
    print("              MEMBER SUMMARY")
    print("═" * 50)
    print(f"  Name            : {member.name}")
    print(f"  Age             : {member.age} years")
    print(f"  Email           : {member.email}")
    print(f"  Phone           : {member._phone}")
    print(f"  Gym branch      : {member._gym_name}")
    print(f"  Plan            : {member.plan.capitalize()}")
    print(f"  Status          : {'✓ Active' if member.is_active else '✗ Inactive'}")
    print(f"  Sessions        : {len(member)} (tracked via __len__)")
    print("─" * 50)
    print(f"  Weight          : {member.weight_kg} kg")
    print(f"  Height          : {member._height_m} m")
    print(f"  BMI             : {bmi_val:.2f} → {category}")
    print(f"  BMI vs normal   : {'+' if bmi_delta >= 0 else ''}{bmi_delta}")
    print("─" * 50)
    print(f"  Monthly fee     : {fee:,.0f} FCFA")
    print(f"  Annual fee      : {annual_fee:,.0f} FCFA")
    print(f"  Cost/session    : {cost_per_session:,.1f} FCFA")
    print("─" * 50)
    # __str__ magic method demo
    print(f"  Object repr     : {member}")
    print("═" * 50)


def main():
    print("╔══════════════════════════════════════════════╗")
    print("║         GymX — Membership Manager           ║")
    print("║      PRG1406 · Group Assignment 1           ║")
    print("╚══════════════════════════════════════════════╝")

    members = []

    while True:
        member = register_member()
        members.append(member)
        show_summary(member)

        # Demonstrate __eq__ magic method
        if len(members) > 1:
            prev = members[-2]
            if member == prev:
                print(f"\n  ⚠ Duplicate email detected with {prev.name} (__eq__ triggered).")

        again = get_bool("\nRegister another member? (yes/no): ")
        if not again:
            break

    print(f"\n✓ Session complete. {len(members)} member(s) registered.")
    


if __name__ == "__main__":
    main()
