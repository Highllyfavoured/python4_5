# CONTACT SAVER
import csv
from pathlib import Path

workspace = Path("Task_11")
csv_file = workspace / "contact.csv"

#Write data to Csv file
with open(csv_file, "a", newline="", encoding="utf-8") as f:
     writer = csv.writer(f)
     
# Create Contact details data
while True:
    name = input("Enter your name")
    age = int(input("Enter your age"))
    phone_number = input("Enter your 11 phone number digits")
    if phone_number.isdigit() and len(phone_number) == 11:
        print("number saved:", phone_number)
    else:
        print("Invalid number! please enter the correct one")
    track = input("please enter your track")

    contact = [
        ["Name", "Age", "Phone number", "Track"]
        [name, age, phone_number, track]
    ]

# Save in csv file
    writer.writerows(contact)
    print("saved successfully")
# Ask if they want
