amount = float(input("Enter the amount :"))
denomination = int(input("Enter the denomination: "))
no_amount_notes = amount // denomination
print(f"Number of notes: {int(no_amount_notes)}")
remaining_amount = amount % denomination
print(f"Remaining amount: {remaining_amount:.2f}")
