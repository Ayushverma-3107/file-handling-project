FILENAME = "students.txt"

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")
    marks = input("Enter Marks: ")

    with open(FILENAME, "a") as file:
        file.write(f"{roll},{name},{branch},{marks}\n")

    print(" Student record added successfully!\n")


def view_students():
    try:
        with open(FILENAME, "r") as file:
            data = file.readlines()
            if not data:
                print("⚠ No records found.\n")
                return

            print("\n--- Student Records ---")
            for line in data:
                roll, name, branch, marks = line.strip().split(",")
                print(f"Roll: {roll}, Name: {name}, Branch: {branch}, Marks: {marks}")
            print()
    except FileNotFoundError:
        print("⚠ File not found.\n")


def search_student():
    roll_no = input("Enter Roll Number to search: ")
    found = False

    with open(FILENAME, "r") as file:
        for line in file:
            roll, name, branch, marks = line.strip().split(",")
            if roll == roll_no:
                print("\n Student Found")
                print(f"Roll: {roll}")
                print(f"Name: {name}")
                print(f"Branch: {branch}")
                print(f"Marks: {marks}\n")
                found = True
                break

    if not found:
        print("Student not found.\n")


def delete_student():
    roll_no = input("Enter Roll Number to delete: ")
    lines = []
    found = False

    with open(FILENAME, "r") as file:
        lines = file.readlines()

    with open(FILENAME, "w") as file:
        for line in lines:
            roll = line.split(",")[0]
            if roll != roll_no:
                file.write(line)
            else:
                found = True

    if found:
        print("🗑 Student record deleted successfully!\n")
    else:
        print("Student not found.\n")


def update_student():
    roll_no = input("Enter Roll Number to update: ")
    lines = []
    found = False

    with open(FILENAME, "r") as file:
        lines = file.readlines()

    with open(FILENAME, "w") as file:
        for line in lines:
            roll, name, branch, marks = line.strip().split(",")
            if roll == roll_no:
                print("Enter new details:")
                name = input("New Name: ")
                branch = input("New Branch: ")
                marks = input("New Marks: ")
                file.write(f"{roll},{name},{branch},{marks}\n")
                found = True
            else:
                file.write(line)

    if found:
        print("✏ Student record updated successfully!\n")
    else:
        print("Student not found.\n")


def main():
    while True:
        print("===== Student Record Management =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print(" Exiting program. Bye!")
            break
        else:
            print("Invalid choice!\n")


main()
