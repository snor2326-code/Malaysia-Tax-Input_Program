import os
import pandas as pd


def register(user_id, ic):
    user_id = str(user_id).strip()
    ic = str(ic).strip()

    if not user_id:
        print("User ID cannot be empty.")
        return False

    if len(ic) != 12 or not ic.isdigit():
        print("IC must be exactly 12 digits.")
        return False

    try:
        users = pd.read_csv("users.csv", dtype=str)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        users = pd.DataFrame(columns=["User ID", "IC"])

    if user_id in users["User ID"].values:
        print("User ID already exists.")
        return False

    user_list = [user_id, ic]
    user_dict = {"User ID": user_list[0], "IC": user_list[1]}
    new_user = pd.DataFrame([user_dict])
    users = pd.concat([users, new_user], ignore_index=True)
    users.to_csv("users.csv", index=False)

    print("File saved at:", os.path.abspath("users.csv"))
    print("Registration successful!")
    return True


def login(user_id, password):
    try:
        users = pd.read_csv("users.csv", dtype=str)
    except FileNotFoundError:
        print("No registered users found.")
        return False

    user_row = users[users["User ID"] == user_id]
    if user_row.empty:
        print("User ID not found.")
        return False

    correct_password = user_row.iloc[0]["IC"][-4:]
    if password == correct_password:
        return True
    else:
        print("Incorrect password.")
        return False


def calculate_tax(income, relief):
    chargeable = max(0, income - relief)

    if chargeable <= 5000:
        tax = 0
    elif chargeable <= 20000:
        tax = (chargeable - 5000) * 0.01
    elif chargeable <= 35000:
        tax = 150 + (chargeable - 20000) * 0.03
    elif chargeable <= 50000:
        tax = 600 + (chargeable - 35000) * 0.06
    elif chargeable <= 70000:
        tax = 1500 + (chargeable - 50000) * 0.11
    elif chargeable <= 100000:
        tax = 3700 + (chargeable - 70000) * 0.19
    elif chargeable <= 400000:
        tax = 9400 + (chargeable - 100000) * 0.25
    elif chargeable <= 600000:
        tax = 84400 + (chargeable - 400000) * 0.26
    elif chargeable <= 2000000:
        tax = 136400 + (chargeable - 600000) * 0.28
    else:
        tax = 528400 + (chargeable - 2000000) * 0.30

    rebate = 400 if chargeable <= 35000 else 0
    final_tax = max(0, tax - rebate)

    return chargeable, tax, rebate, final_tax


def get_amount(message):
    while True:
        try:
            amount = float(input(message))
            if amount < 0:
                print("Please enter a valid non-negative amount.")
            else:
                return amount
        except ValueError:
            print("Invalid input. Please enter a number.")


def save_tax(user_id, income, relief, chargeable, tax, rebate, final_tax, test_id=""):
    tax_list = [
        user_id,
        test_id,
        2026,
        f"{income:.2f}",
        f"{relief:.2f}",
        f"{chargeable:.2f}",
        f"{tax:.2f}",
        f"{rebate:.2f}",
        f"{final_tax:.2f}"
    ]

    tax_dict = {
        "User ID": tax_list[0],
        "Test Case ID": tax_list[1],
        "Year of Assessment": tax_list[2],
        "Annual Income": tax_list[3],
        "Total Tax Relief": tax_list[4],
        "Chargeable Income": tax_list[5],
        "Tax Before Rebate": tax_list[6],
        "Tax Rebate": tax_list[7],
        "Final Tax Payable": tax_list[8],
    }

    new_record = pd.DataFrame([tax_dict])

    try:
        records = pd.read_csv("tax_records.csv", dtype=str, keep_default_na=False)
        records = pd.concat([records, new_record], ignore_index=True)
    except FileNotFoundError:
        records = new_record

    records.to_csv("tax_records.csv", index=False)
    print("Tax record saved successfully!")
    print("File saved at:", os.path.abspath("tax_records.csv"))


def retrieve_records(user_id):
    try:
        records = pd.read_csv("tax_records.csv", dtype=str, keep_default_na=False)
    except FileNotFoundError:
        print("No tax records found.")
        return

    user_records = records[records["User ID"] == user_id]

    if user_records.empty:
        print("No tax records found for this user.")
    else:
        print("\n====== YOUR TAX RECORDS ======")
        print(user_records.to_string(index=False))


def run_test_cases(user_id):
    test_cases = [
        ["T01", 9000, 9000],
        ["T02", 40000, 9000],
        ["T03", 65000, 14000],
        ["T04", 120000, 18000],
        ["T05", 83000, 12000],
    ]

    print("\n===== RUNNING TEST CASES =====")

    for test_case in test_cases:
        test_id = test_case[0]
        income = test_case[1]
        relief = test_case[2]

        chargeable, tax, rebate, final_tax = calculate_tax(income, relief)

        print(f"\n----- Test Case {test_id} -----")
        print(f"Annual Income: RM {income:.2f}")
        print(f"Total Tax Relief: RM {relief:.2f}")
        print(f"Chargeable Income: RM {chargeable:.2f}")
        print(f"Tax Before Rebate: RM {tax:.2f}")
        print(f"Tax Rebate: RM {rebate:.2f}")
        print(f"Final Tax Payable: RM {final_tax:.2f}")

        save_tax(user_id, income, relief, chargeable, tax, rebate, final_tax, test_id)

    print("\nAll test cases completed!")
