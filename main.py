import functions as fn

while True:
    print("\n================================")
    print(" MALAYSIAN TAX INPUT PROGRAM")
    print(" Year of Assessment 2026")
    print("================================")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\n===== REGISTRATION =====")
        user_id = input("Enter User ID: ").strip()
        ic = input("Enter 12-digit IC number: ")

        fn.register(user_id, ic)

    elif choice == "2":

        print("\n===== LOGIN =====")
        user_id = input("Enter User ID: ").strip()
        password = input("Enter password: ")

        if fn.login(user_id, password):

            print("Login successful!")
            print("Welcome,", user_id)

            while True:

                print("\n===== TAX MENU =====")
                print("1. Calculate Tax")
                print("2. Retrieve Tax Records")
                print("3. Run Test Cases")
                print("4. Logout")

                tax_choice = input("Enter your choice: ")

                if tax_choice == "1":

                    print("\n===== TAX CALCULATION =====")

                    income = fn.get_amount("Enter Annual Income (RM): ")
                    relief = fn.get_amount("Enter Total Tax Relief (RM): ")

                    chargeable, tax, rebate, final_tax = fn.calculate_tax(income, relief)

                    print("\n===== TAX RESULT =====")
                    print(f"Annual Income: RM {income:.2f}")
                    print(f"Total Tax Relief: RM {relief:.2f}")
                    print(f"Chargeable Income: RM {chargeable:.2f}")
                    print(f"Tax Before Rebate: RM {tax:.2f}")
                    print(f"Tax Rebate: RM {rebate:.2f}")
                    print(f"Final Tax Payable: RM {final_tax:.2f}")

                    fn.save_tax(user_id,income,relief,
                                chargeable,tax,rebate,final_tax)

                elif tax_choice == "2":
                    fn.retrieve_records(user_id)

                elif tax_choice == "3":
                    fn.run_test_cases(user_id)

                elif tax_choice == "4":
                    print("Logout successful!")
                    break

                else:
                    print("Invalid choice. Try again.")

        else:
            print("Incorrect User ID or password.")

    elif choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice. Try again.")