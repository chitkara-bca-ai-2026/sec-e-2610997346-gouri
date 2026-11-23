import os

def initialize_records(filename):
    if not os.path.exists(filename):
        sample_data = (
            "Alice,85\n"
            "Bob,92\n"
            "Charlie,78\n"
        )
        with open(filename, "w", encoding="utf-8") as file:
            file.write(sample_data)

def store_student(filename, name, marks):
    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"{name},{marks}\n")
    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")

def display_and_calculate_average(filename):
    if not os.path.exists(filename):
        print(f"Error: '{filename}' not found.")
        return

    records = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line and "," in line:
                parts = line.split(",")
                name = parts[0].strip()
                marks = int(parts[1].strip())
                records.append((name, marks))

    print("\n" + "-" * 42)
    print("           STUDENT MARKS LEDGER")
    print("-" * 42)
    print(f"{'No.':<5} {'Student Name':<20} {'Marks Obtained'}")
    print("-" * 42)

    total_marks = 0
    for idx, (name, marks) in enumerate(records, start=1):
        print(f"{idx:<5} {name:<20} {marks}")
        total_marks += marks

    student_count = len(records)
    class_average = total_marks / student_count if student_count > 0 else 0.0

    print("-" * 42)
    print(f"Total Students : {student_count}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {class_average:.2f}")
    print("-" * 42)

def main():
    filename = "student_marks.txt"
    initialize_records(filename)

    print("-" * 42)
    print("    STUDENT MARKS & AVERAGE CALCULATOR")
    print("-" * 42)

    while True:
        print("\nSelect an operation:")
        print("1. Display Records & Class Average")
        print("2. Add & Store Student Marks")
        print("3. Exit")

        choice = input("\nEnter choice (1-3): ").strip()

        if choice == "1":
            display_and_calculate_average(filename)

        elif choice == "2":
            name = input("Enter Student Name: ").strip()
            try:
                marks = int(input("Enter Marks (0-100): ").strip())
                if 0 <= marks <= 100:
                    store_student(filename, name, marks)
                else:
                    print("[ERROR] Marks must be between 0 and 100.")
            except ValueError:
                print("[ERROR] Invalid input. Please enter numeric marks.")

        elif choice == "3":
            print("Thank you for using Student Marks & Average Calculator. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
