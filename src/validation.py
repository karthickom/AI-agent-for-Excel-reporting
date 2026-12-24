
import pandas as pd


def validate_records(df):

    df = df.copy()

    issues = [[] for _ in range(len(df))]

    required_columns = [
        "date",
        "location",
        "product",
        "quantity",
        "unit_price"
    ]

    # Check missing values
    for column in required_columns:

        missing = df[column].isna()

        for index in range(len(df)):
            if missing.iloc[index]:
                issues[index].append(
                    f"Missing {column}"
                )

    # Validate dates
    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    for index in range(len(df)):
        if pd.isna(df["date"].iloc[index]):
            issues[index].append("Invalid date")

    # Validate numerical values
    for column in ["quantity", "unit_price"]:

        original = df[column].copy()

        df[column] = pd.to_numeric(
            original,
            errors="coerce"
        )

        for index in range(len(df)):

            if pd.notna(original.iloc[index]):
                if pd.isna(df[column].iloc[index]):
                    issues[index].append(
                        f"Invalid numeric value: {column}"
                    )

    # Validate quantity
    for index in range(len(df)):

        quantity = df["quantity"].iloc[index]

        if pd.notna(quantity) and quantity <= 0:
            issues[index].append(
                "Quantity must be greater than zero"
            )

    # Validate price
    for index in range(len(df)):

        price = df["unit_price"].iloc[index]

        if pd.notna(price) and price < 0:
            issues[index].append(
                "Unit price cannot be negative"
            )

    df["validation_errors"] = [
        "; ".join(row)
        for row in issues
    ]

    df["status"] = [
        "INVALID" if row else "VALID"
        for row in issues
    ]

    return df
