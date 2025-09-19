import json
from pathlib import Path
import shutil

DATA_FILE = "teacher_applications.json"
CV_FOLDER = Path("uploaded_cvs")
CV_FOLDER.mkdir(exist_ok=True)


# Save the data to a JSON file
def save_applications(applications):
  with open(DATA_FILE, "w", encoding="utf-8") as f:
    json.dump(applications, f, indent=4)  # indent=4 makes it pretty and readable

print("teacher data saved to JSON file!")

# Now read it back
def load_applications():
    if Path(DATA_FILE).exists():
      with open(DATA_FILE, "r", encoding="utf-8") as f:
       return json.load(f)
    return

def upload_cv(cv_path, teacher_name):
    if Path(cv_path).exists():
        ext = Path(cv_path).suffix
        new_name = f"{teacher_name(' ', '_')}_CV{ext}"
        dest_path = CV_FOLDER / new_name
        shutil.copy(cv_path, dest_path)
        return str(dest_path)
    else:
        raise FileNotFoundError("CV file not found.")
