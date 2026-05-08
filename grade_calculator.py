# Student-Grade-Calaculator
A student grade calculator built with Python
import json
import os

FILE = "grades.json"

def load_grades():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return {}

def save_grades(grades):
    with open(FILE, "w") as f:
        json.dump(grades, f, indent=4)

def get_grade(percentage):
    if percentage >= 90:
        return "A+ 🌟"
    elif percentage >= 80:
        return "A ⭐"
    elif percentage >= 70:
        return "B 👍"
    elif percentage >= 60:
        return "C 😊"
    elif percentage >= 50:
        return "D 😐"
    else:
        return "F ❌"

def add_student(grades):
    name = input("Enter student name: ")
    grades[name] = {}
    num_subjects = int(input("How many subjects? "))
    
    for i in range(num_subjects):
        subject = input(f"Enter subject {i+1} name: ")
        marks = float(input(f"Enter marks for {subject} (out of 100): "))
        grades[name][subject] = marks
    
    save_grades(grades)
    print(f"✅ {name}'s grades saved!")

def view_result(grades):
    if not grades:
        print("❌ No students found!")
        return
    
    name = input("Enter student name: ")
    
    if name not in grades:
        print("❌ Student not found!")
        return
    
    subjects = grades[name]
    total = sum(subjects.values())
    percentage = total / len(subjects)
    grade = get_grade(percentage)
    
    print(f"\n======= RESULT FOR {name.upper()} =======")
    for subject, marks in subjects.items():
        print(f"📚 {subject}: {marks}/100")
    print(f"\n📊 Total Marks: {total}/{len(subjects)*100}")
    print(f"📈 Percentage: {percentage:.2f}%")
    print(f"🏆 Grade: {grade}")
    print("=" * 40)

def view_all(grades):
    if not grades:
        print("❌ No students found!")
        return
    
    print("\n======= ALL STUDENTS =======")
    for name, subjects in grades.items():
        total = sum(subjects.values())
        percentage = total / len(subjects)
        grade = get_grade(percentage)
        print(f"👤 {name} — {percentage:.2f}% — {grade}")
    print("============================")

def delete_student(grades):
    view_all(grades)
    if not grades:
        return
    name = input("Enter student name to delete: ")
    if name in grades:
        del grades[name]
        save_grades(grades)
        print(f"🗑️ {name} deleted!")
    else:
        print("❌ Student not found!")

def topper(grades):
    if not grades:
        print("❌ No students found!")
        return
    
    top_name = max(grades, key=lambda n: 
                   sum(grades[n].values()) / len(grades[n]))
    percentage = sum(grades[top_name].values()) / len(grades[top_name])
    
    print(f"\n🏆 TOPPER: {top_name} with {percentage:.2f}%")

def main():
    grades = load_grades()
    while True:
        print("\n=== STUDENT GRADE CALCULATOR ===")
        print("1. ➕ Add Student")
        print("2. 📊 View Student Result")
        print("3. 👥 View All Students")
        print("4. 🏆 View Topper")
        print("5. 🗑️  Delete Student")
        print("6. 🚪 Exit")
        print("================================")
        
        choice = input("Enter choice (1-6): ")
        
        if choice == "1":
            add_student(grades)
        elif choice == "2":
            view_result(grades)
        elif choice == "3":
            view_all(grades)
        elif choice == "4":
            topper(grades)
        elif choice == "5":
            delete_student(grades)
        elif choice == "6":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice!")

main()
