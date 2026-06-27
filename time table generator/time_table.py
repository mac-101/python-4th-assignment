# Global data storage - Starts completely empty for your terminal inputs
courses_list = []
students = {}

# Available exam time slots
slots = [
    "Monday Morning",
    "Monday Afternoon",
    "Tuesday Morning",
    "Tuesday Afternoon"
]

def add_course():
    print("\n--- 1. Add New Course ---")
    course = input("Enter course code (e.g., MTH101): ").strip().upper()
    
    if not course:
        print(" Course code cannot be empty.")
        return
        
    if course in courses_list:
        print(f" Course {course} already exists.")
    else:
        courses_list.append(course)
        print(f" Course {course} successfully added to the system!")

def register_students():
    print("\n--- 2. Register Student & Courses ---")
    if not courses_list:
        print(" Error: Please add courses using Option 1 before registering students!")
        return

    name = input("Enter student name: ").strip()
    if not name:
        print(" Name cannot be empty.")
        return

    print(f"\nAvailable courses in system: {', '.join(courses_list)}")
    student_courses = []
    
    # Loop to collect multiple courses for this student
    while True:
        c = input(f"Enter a course code for {name} (or type 'done' to finish): ").strip().upper()
        if c == 'DONE' or c == '':
            break
            
        if c in courses_list:
            if c not in student_courses:
                student_courses.append(c)
                print(f"   -> Added {c}")
            else:
                print("    You already added this course for this student.")
        else:
            print(f"    '{c}' doesn't exist in the system. Add it via Option 1 first.")
    
    # Save student data if they actually picked courses
    if student_courses:
        students[name] = student_courses
        print(f"\n Successfully registered {name} for: {', '.join(student_courses)}")
    else:
        print(" No valid courses were entered. Registration cancelled.")

def detect_conflicts():
    """
    Compares student selections to find which courses share the same students.
    """
    conflicts = {course: set() for course in courses_list}
    
    for student, course_list in students.items():
        # Compare every course with every other course the student takes
        for i in range(len(course_list)):
            for j in range(i + 1, len(course_list)):
                c1 = course_list[i]
                c2 = course_list[j]
                if c1 in conflicts and c2 in conflicts:
                    conflicts[c1].add(c2)
                    conflicts[c2].add(c1)
    return conflicts

def show_conflicts_report():
    print("\n--- 5. Conflict Detection Report ---")
    if not students:
        print("ℹ️ No students registered yet. No conflicts to analyze.")
        return
        
    conflicts = detect_conflicts()
    displayed_pairs = set()
    found = False
    
    for course, clash_set in conflicts.items():
        for clashing_course in clash_set:
            # Sort to prevent printing both (A vs B) and (B vs A)
            pair = tuple(sorted([course, clashing_course]))
            if pair not in displayed_pairs:
                displayed_pairs.add(pair)
                print(f"💥 Conflict: {pair[0]} ↔ {pair[1]} (Shared students)")
                found = True
                
    if not found:
        print("✅ Clean Record! No conflicting courses found among current registrations.")

def generate_timetable():
    conflicts = detect_conflicts()
    timetable = {slot: [] for slot in slots}
    
    # Assign each course to the first available non-clashing slot
    for course in courses_list:
        assigned = False
        for slot in slots:
            clash = False
            for scheduled_course in timetable[slot]:
                if scheduled_course in conflicts[course]:
                    clash = True
                    break
            
            if not clash:
                timetable[slot].append(course)
                assigned = True
                break
        
        if not assigned:
            print(f"⚠️ Warning: Could not find a clash-free slot for {course}. Out of time slots!")
            
    return timetable

def view_timetable(timetable):
    print("\n======= Timetable Report =======")
    if not timetable:
        print("ℹ️ Timetable is empty. Please generate it using Option 3 first.")
        return
        
    for slot, courses in timetable.items():
        print(f"\n📌 {slot}")
        print("=" * (len(slot) + 3))
        if courses:
            for course in courses:
                print(f"  • {course}")
        else:
            print("  [No Exams Scheduled]")
    print("\n================================")

def main():
    current_timetable = {}
    while True:
        print("\n======= Automated Exam Timetable Generator =======")
        print("1. Add Course")
        print("2. Register Student")
        print("3. Generate Timetable")
        print("4. View Timetable")
        print("5. Detect Conflicts")
        print("6. Exit")
        print("==================================================")
        
        choice = input("Select an option (1-6): ").strip()
        
        if choice == "1":
            add_course()
        elif choice == "2":
            register_students()
        elif choice == "3":
            current_timetable = generate_timetable()
            print("\n⚙️ Timetable engine complete! Select Option 4 to view it.")
        elif choice == "4":
            view_timetable(current_timetable)
        elif choice == "5":
            show_conflicts_report()
        elif choice == "6":
            print("\nExiting program. Happy scheduling!")
            break
        else:
            print("❌ Invalid choice. Please select a number between 1 and 6.")

if __name__ == "__main__":
    main()