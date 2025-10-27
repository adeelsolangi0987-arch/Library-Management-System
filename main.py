from StudentManagementSystem import StudentManagementSystem, Course, Student

def main():
    sms = StudentManagementSystem()

    while True:
        print("\n Student Management System ")
        print("1. View All Courses")
        print("2. Add Course")
        print("3. Search Course by Name")
        print("4. Register Student")
        print("5. Enroll in Course")
        print("6. Drop Course")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            sms.list_courses()

        elif choice == '2':
            course_id = int(input("Enter Course ID: "))
            name = input("Enter Course Name: ")
            instructor = input("Enter Instructor Name: ")
            capacity = int(input("Enter Capacity: "))
            sms.add_course(Course(course_id, name, instructor, capacity))

        elif choice == '3':
            name = input("Enter Course Name to Search: ")
            results = sms.search_course_by_name(name)
            if results:
                for course in results:
                    course.display_course_info()
            else:
                print("No matching courses found.")

        elif choice == '4':
            student_id = int(input("Enter Student ID: "))
            name = input("Enter Student Name: ")
            sms.register_student(Student(student_id, name))

        elif choice == '5':
            student_id = int(input("Enter Student ID: "))
            course_id = int(input("Enter Course ID to Enroll: "))
            sms.enroll_course(student_id, course_id)

        elif choice == '6':
            student_id = int(input("Enter Student ID: "))
            course_id = int(input("Enter Course ID to Drop: "))
            sms.drop_course(student_id, course_id)

        elif choice == '7':
            print("Exiting... All data saved permanently.")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()