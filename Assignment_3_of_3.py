# Exam Timetable Generator

courses = []
students = {}
timetable = {
    "Monday Morning": [],
    "Monday Afternoon": [],
    "Tuesday Morning": [],
    "Tuesday Afternoon": []
}

def add_course(course):
    if course not in courses:
        courses.append(course)
        print(f"Course {course} added.")
    else:
        print("Course already exists.")

def register_student(name, course_list):
    students[name] = course_list
    print(f"Student {name} registered for {course_list}.")

def detect_conflicts():
    conflicts = []
    for student, course_list in students.items():
        for i in range(len(course_list)):
            for j in range(i+1, len(course_list)):
                conflicts.append((course_list[i], course_list[j]))
    print("\n--- Conflicts ---")
    for c in conflicts:
        print(f"{c[0]} ↔ {c[1]}")
    return conflicts

def generate_timetable():
    conflicts = detect_conflicts()
    assigned = set()
    slots = list(timetable.keys())
    slot_index = 0

    for course in courses:
        placed = False
        while not placed and slot_index < len(slots):
            slot = slots[slot_index]
            # Check if course conflicts with any already in slot
            conflict_found = False
            for existing in timetable[slot]:
                if (course, existing) in conflicts or (existing, course) in conflicts:
                    conflict_found = True
                    break
            if not conflict_found:
                timetable[slot].append(course)
                placed = True
            else:
                slot_index += 1

    print("\n--- Timetable Generated ---")
    view_timetable()

def view_timetable():
    print("\n--- Timetable ---")
    for slot, course_list in timetable.items():
        print(slot)
        for c in course_list:
            print(" ", c)

# Main loop
while True:
    print("\n--- Exam Timetable Generator ---")
    print("1. Add Course")
    print("2. Register Student")
    print("3. Generate Timetable")
    print("4. View Timetable")
    print("5. Detect Conflicts")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        course = input("Enter course code: ")
        add_course(course)
    elif choice == "2":
        name = input("Enter student name: ")
        course_list = input("Enter courses (comma separated): ").split(",")
        register_student(name, [c.strip() for c in course_list])
    elif choice == "3":
        generate_timetable()
    elif choice == "4":
        view_timetable()
    elif choice == "5":
        detect_conflicts()
    elif choice == "6":
        print("Exiting system. Goodbye!")
        break
    else:
        print("Invalid choice.")
