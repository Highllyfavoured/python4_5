# main.py, project entry point
# main.py

import data
import utils

# Add some students
data.add_student("Paul", "AI Engineering")
data.add_student("Blessing", "AI Development")

# print formatted student records
for i in data.get_sudents():
    print(utils.format_student(s))