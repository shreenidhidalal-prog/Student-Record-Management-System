import csv
import os

FILE_NAME = "students.csv"


# Add student
def add_student():
    student_id = input("Enter student ID: ")
    student_name = input("Enter student name: ")
    student_age = input("Enter student age: ")
    student_course = input("Enter student course: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            student_id,
            student_name,
            student_age,
            student_course
        ])

    print("Student added successfully!")


# View students
def view_students():
    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                print(row)

    except FileNotFoundError:
        print("Student file not found.")


# Search student
def search_student():
    student_id = input("Enter student ID to search: ")

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if row[0] == student_id:
                print("Student found:", row)
                return

    print("Student not found.")


# Update student
def update_student():
    student_id = input("Enter student ID to update: ")

    with open(FILE_NAME, "r", newline="") as file:
        rows = list(csv.reader(file))

    for row in rows[1:]:
        if row[0] == student_id:
            row[1] = input("Enter new name: ")
            row[2] = input("Enter new age: ")
            row[3] = input("Enter new course: ")

            with open(FILE_NAME, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(rows)

            print("Student updated successfully!")
            return

    print("Student not found.")


# Delete student
def delete_student():
    student_id = input("Enter student ID to delete: ")

    with open(FILE_NAME, "r", newline="") as file:
        rows = list(csv.reader(file))

    updated_rows = [
        row for row in rows
        if row[0] != student_id
    ]

    if len(updated_rows) == len(rows):
        print("Student not found.")
        return

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(updated_rows)

    print("Student deleted successfully!")


# Main menu
def main():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Age", "Course"])

    while True:
        print("\n--- STUDENT RECORD MANAGEMENT ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student()
            elif choice == 2:
                view_students()
            elif choice == 3:
                search_student()
            elif choice == 4:
                update_student()
            elif choice == 5:
                delete_student()
            elif choice == 6:
                print("Thank you!")
                break
            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a number.")

        except FileNotFoundError:
            print("Student file not found.")

        finally:
            print("Operation completed.")


if __name__ == "__main__":
    main()