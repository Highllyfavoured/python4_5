from pathlib import Path
import json
import shutil
from file_ops import load_applications,save_applications,upload_cv


print("\tHAFAMA SCHOOL")
print("📚 Teacher Application Portal")
print("motto: through Jesus'Christ, we build role models")

applications = load_applications()

while True:
    print("\nEnter teacher details (or type 'exit' to quit):")
    name = input("Full Name: ")
    if name.lower() == "exit":
        print("✅ Application process ended.")
        break

    age = input("Age: ")
    email = input("Email: ")
    phone = input("Phone Number: ")
    subject = input("Subject Specialization: ")
    level = input("Preferred School Level (Primary/Secondary): ")
    experience = input("Years of Teaching Experience: ")
    cv_path = input("Path to CV file (e.g., C:/Users/Name/Documents/cv.pdf): ")

    try:
        saved_cv = upload_cv(cv_path, name)
        teacher = {
            "Name": name,
            "Age": age,
            "Email": email,
            "Phone": phone,
            "Subject": subject,
            "Level": level,
            "Experience": experience,
            "CV File": saved_cv
        }
        applications.append(teacher)
        save_applications(applications)
        print("✅ Application and CV saved successfully!")
    except Exception as e:
        print(f"❌ Error: {e}")