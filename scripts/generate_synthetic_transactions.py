#!/usr/bin/env python3
"""Generate and validate deterministic synthetic financial transactions."""

import calendar
import csv
import os
import random
import tempfile
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


SEED = 20250101
EXPECTED_ROWS = 1000
YEAR = 2025

FIELDS = [
    "transaction_id",
    "transaction_date",
    "description",
    "category",
    "amount",
    "transaction_type",
]

CATEGORIES = [
    "Salary",
    "Freelance",
    "Housing",
    "Utilities",
    "Food",
    "Transport",
    "Insurance",
    "Entertainment",
    "Health",
    "Other",
]

INCOME_CATEGORIES = {"Salary", "Freelance"}

CATEGORY_TYPE = {
    category: "Income" if category in INCOME_CATEGORIES else "Expense"
    for category in CATEGORIES
}

# These fixed, generic descriptions ensure that the generated dataset
# contains no personal or sensitive information.
DESCRIPTIONS = {
    "Salary": ["Monthly salary"],
    "Freelance": [
        "Freelance project payment",
        "Freelance consulting payment",
    ],
    "Housing": [
        "Housing payment",
        "Rent or housing payment",
    ],
    "Utilities": [
        "Utility bill",
        "Monthly utilities payment",
    ],
    "Food": [
        "Grocery purchase",
        "Dining expense",
        "Food purchase",
    ],
    "Transport": [
        "Public transportation expense",
        "Fuel or transit expense",
    ],
    "Insurance": ["Insurance premium"],
    "Entertainment": [
        "Entertainment purchase",
        "Recreation expense",
    ],
    "Health": [
        "Healthcare expense",
        "Pharmacy purchase",
    ],
    "Other": [
        "Miscellaneous expense",
        "General household purchase",
    ],
}

# Minimum and maximum amounts in cents.
# These are illustrative synthetic values only.
AMOUNT_CENTS = {
    "Salary": (350000, 650000),
    "Freelance": (5000, 150000),
    "Housing": (80000, 180000),
    "Utilities": (8000, 35000),
    "Food": (1500, 22000),
    "Transport": (500, 18000),
    "Insurance": (3000, 25000),
    "Entertainment": (1000, 18000),
    "Health": (1000, 30000),
    "Other": (500, 25000),
}

# Salary and Housing are deliberately excluded because one baseline
# transaction for each is already created every month.
CATEGORY_WEIGHTS = {
    "Freelance": 5,
    "Utilities": 10,
    "Food": 25,
    "Transport": 14,
    "Insurance": 7,
    "Entertainment": 13,
    "Health": 8,
    "Other": 18,
}


def choose_weighted_category(rng):
    """Select a category according to the configured relative weights."""

    categories = list(CATEGORY_WEIGHTS)
    weights = [CATEGORY_WEIGHTS[category] for category in categories]

    return rng.choices(
        categories,
        weights=weights,
        k=1,
    )[0]


def make_transaction(rng, month, category):
    """Create one synthetic transaction."""

    last_day = calendar.monthrange(YEAR, month)[1]

    transaction_date = date(
        YEAR,
        month,
        rng.randint(1, last_day),
    )

    low_cents, high_cents = AMOUNT_CENTS[category]
    amount_cents = rng.randint(low_cents, high_cents)

    # Apply a mild year-end uplift to selected expense categories.
    # This is a fictional modelling choice, not a financial benchmark.
    if month == 12 and category in {
        "Food",
        "Entertainment",
        "Other",
    }:
        amount_cents = int(
            (
                Decimal(amount_cents) * Decimal("1.10")
            ).quantize(
                Decimal("1"),
                rounding=ROUND_HALF_UP,
            )
        )

    amount = Decimal(amount_cents) / Decimal("100")

    return {
        "transaction_date": transaction_date.isoformat(),
        "description": rng.choice(DESCRIPTIONS[category]),
        "category": category,
        "amount": f"{amount:.2f}",
        "transaction_type": CATEGORY_TYPE[category],
    }


def generate_rows():
    """Generate exactly 1,000 deterministic synthetic transactions."""

    rng = random.Random(SEED)

    base_count, extra_month_count = divmod(
        EXPECTED_ROWS,
        12,
    )

    # Four months receive 84 transactions and eight receive 83.
    months_with_extra = set(
        rng.sample(
            range(1, 13),
            extra_month_count,
        )
    )

    rows = []

    for month in range(1, 13):
        monthly_count = base_count

        if month in months_with_extra:
            monthly_count += 1

        # Create one baseline salary and housing transaction each month.
        categories = [
            "Salary",
            "Housing",
        ]

        # Ensure that all remaining approved categories appear
        # at least once in the complete dataset.
        if month == 1:
            categories.extend(
                [
                    "Freelance",
                    "Utilities",
                    "Food",
                    "Transport",
                    "Insurance",
                    "Entertainment",
                    "Health",
                    "Other",
                ]
            )

        while len(categories) < monthly_count:
            categories.append(
                choose_weighted_category(rng)
            )

        rng.shuffle(categories)

        for category in categories:
            rows.append(
                make_transaction(
                    rng,
                    month,
                    category,
                )
            )

    # Sort transactions chronologically before assigning stable IDs.
    rows.sort(
        key=lambda row: (
            row["transaction_date"],
            row["category"],
            row["description"],
        )
    )

    for number, row in enumerate(rows, start=1):
        row["transaction_id"] = f"TXN{number:04d}"

    return rows


def read_csv(path):
    """Read the generated CSV and verify its column structure."""

    with path.open(
        "r",
        newline="",
        encoding="utf-8",
    ) as csv_file:
        reader = csv.DictReader(csv_file)

        if reader.fieldnames != FIELDS:
            raise ValueError(
                f"CSV columns must be exactly {FIELDS}; "
                f"found {reader.fieldnames}."
            )

        return list(reader)


def validate_rows(rows):
    """Validate the generated or saved transaction records."""

    errors = []
    checks = []

    def check(condition, message):
        checks.append(message)

        if not condition:
            errors.append(message)

    check(
        len(rows) == EXPECTED_ROWS,
        f"exactly {EXPECTED_ROWS} data rows",
    )

    transaction_ids = [
        row.get("transaction_id", "")
        for row in rows
    ]

    check(
        len(transaction_ids) == EXPECTED_ROWS
        and len(set(transaction_ids)) == EXPECTED_ROWS,
        f"exactly {EXPECTED_ROWS} unique transaction IDs",
    )

    parsed_dates = []
    date_parse_ok = True

    for row in rows:
        try:
            parsed_dates.append(
                date.fromisoformat(
                    row["transaction_date"]
                )
            )
        except (KeyError, TypeError, ValueError):
            date_parse_ok = False
            break

    check(
        date_parse_ok,
        "all transaction dates are valid ISO dates",
    )

    if date_parse_ok:
        check(
            all(
                day.year == YEAR
                and date(YEAR, 1, 1)
                <= day
                <= date(YEAR, 12, 31)
                for day in parsed_dates
            ),
            "all dates fall between 2025-01-01 and 2025-12-31",
        )

        check(
            {
                day.month
                for day in parsed_dates
            }
            == set(range(1, 13)),
            "transactions are present in every month",
        )
    else:
        check(
            False,
            "dates fall in 2025 and cover every month",
        )

    required_fields_ok = all(
        all(
            row.get(field) is not None
            and str(row[field]).strip()
            for field in FIELDS
        )
        for row in rows
    )

    check(
        required_fields_ok,
        "no blank required fields",
    )

    amount_ok = True

    for row in rows:
        try:
            amount = Decimal(row["amount"])

            if (
                not amount.is_finite()
                or amount <= 0
                or amount
                != amount.quantize(
                    Decimal("0.01")
                )
            ):
                amount_ok = False
                break

        except (
            KeyError,
            TypeError,
            ValueError,
            ArithmeticError,
        ):
            amount_ok = False
            break

    check(
        amount_ok,
        "all amounts are positive and rounded to two decimal places",
    )

    types_ok = all(
        row.get("transaction_type")
        in {"Income", "Expense"}
        for row in rows
    )

    check(
        types_ok,
        "transaction_type contains only Income or Expense",
    )

    categories_ok = all(
        row.get("category") in CATEGORIES
        for row in rows
    )

    check(
        categories_ok,
        "categories are limited to the approved list",
    )

    mapping_ok = all(
        row.get("transaction_type")
        == CATEGORY_TYPE.get(
            row.get("category")
        )
        for row in rows
    )

    check(
        mapping_ok,
        (
            "Salary and Freelance are Income, and all other "
            "approved categories are Expense"
        ),
    )

    descriptions_ok = all(
        row.get("description")
        in DESCRIPTIONS.get(
            row.get("category"),
            [],
        )
        for row in rows
    )

    check(
        descriptions_ok,
        (
            "descriptions use only generic approved text "
            "with no personal or sensitive information"
        ),
    )

    # Confirm exactly one salary and one housing transaction per month.
    monthly_baseline_ok = True

    for month in range(1, 13):
        monthly_rows = [
            row
            for row in rows
            if date.fromisoformat(
                row["transaction_date"]
            ).month
            == month
        ]

        salary_count = sum(
            row["category"] == "Salary"
            for row in monthly_rows
        )

        housing_count = sum(
            row["category"] == "Housing"
            for row in monthly_rows
        )

        if salary_count != 1 or housing_count != 1:
            monthly_baseline_ok = False
            break

    check(
        monthly_baseline_ok,
        (
            "every month contains exactly one Salary "
            "and one Housing transaction"
        ),
    )

    if errors:
        raise ValueError(
            "Dataset validation failed: "
            + "; ".join(errors)
        )

    return checks


def main():
    """Generate, validate and save the synthetic CSV."""

    repository_root = Path(__file__).resolve().parents[1]

    output_path = (
        repository_root
        / "data"
        / "synthetic_transactions.csv"
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    temporary_path = None

    try:
        rows = generate_rows()

        # Validate the records before writing the CSV.
        validate_rows(rows)

        # Write to a temporary file first.
        with tempfile.NamedTemporaryFile(
            mode="w",
            newline="",
            encoding="utf-8",
            dir=output_path.parent,
            prefix=".synthetic_transactions_",
            suffix=".tmp",
            delete=False,
        ) as temporary_file:
            temporary_path = Path(
                temporary_file.name
            )

            writer = csv.DictWriter(
                temporary_file,
                fieldnames=FIELDS,
            )

            writer.writeheader()
            writer.writerows(rows)

        # Read and validate the serialised CSV before replacing
        # the final output file.
        saved_rows = read_csv(
            temporary_path
        )

        checks = validate_rows(
            saved_rows
        )

        os.replace(
            temporary_path,
            output_path,
        )

        temporary_path = None

    except (OSError, ValueError) as error:
        if temporary_path is not None:
            temporary_path.unlink(
                missing_ok=True
            )

        raise SystemExit(
            "ERROR: Could not generate a valid dataset. "
            f"{error}"
        )

    print(
        "Validation passed: "
        f"{output_path.relative_to(repository_root)}"
    )

    print(
        f"Rows: {len(saved_rows)} | "
        "Unique IDs: "
        f"{len({row['transaction_id'] for row in saved_rows})}"
    )

    print("Checks passed:")

    for description in checks:
        print(f"- {description}")


if __name__ == "__main__":
    main()
