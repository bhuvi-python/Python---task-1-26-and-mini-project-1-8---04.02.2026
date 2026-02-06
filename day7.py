# # # #Mini Project 1: Student Grade Tracker
# # # # Initialize an empty list to store student data
# # # students = []

# # # # Function to add a student
# # # def add_student(name, grade):
# # #     students.append([name, grade])
# # #     print(f"Student {name} with grade {grade} added!")

# # # # Function to update a student's grade
# # # def update_grade(name, new_grade):
# # #     for student in students:
# # #         if student[0] == name:
# # #             student[1] = new_grade
# # #             print(f"Grade for {name} updated to {new_grade}")
# # #             return
# # #     print("Student not found!")

# # # # Function to remove a student
# # # def remove_student(name):
# # #     global students
# # #     students = [student for student in students if student[0] != name]
# # #     print(f"Student {name} removed!")

# # # # Function to display all students
# # # def display_students():
# # #     if not students:
# # #         print("\nNo students found.")
# # #         return

# # #     print("\nStudent List:")
# # #     for student in students:
# # #         print(f"{student[0]}: {student[1]}")

# # # # Menu-driven program
# # # while True:
# # #     print("\n1. Add Student")
# # #     print("2. Update Grade")
# # #     print("3. Remove Student")
# # #     print("4. Display Students")
# # #     print("5. Exit")

# # #     choice = int(input("Enter your choice: "))

# # #     if choice == 1:
# # #         name = input("Enter student name: ")
# # #         grade = input("Enter grade: ")
# # #         add_student(name, grade)

# # #     elif choice == 2:
# # #         name = input("Enter student name: ")
# # #         new_grade = input("Enter new grade: ")
# # #         update_grade(name, new_grade)

# # #     elif choice == 3:
# # #         name = input("Enter student name to remove: ")
# # #         remove_student(name)

# # #     elif choice == 4:
# # #         display_students()

# # #     elif choice == 5:
# # #         print("Exiting program...")
# # #         break

# # #     else:
# # #         print("Invalid choice! Please try again.")

# # #Mini Project - 2   To-Do List Manager
# # # Initialize an empty to-do list
# # todo_list = []

# # # Function to add a task
# # def add_task(task):
# #     todo_list.append(task)
# #     print(f"Task '{task}' added successfully!")

# # # Function to remove a task
# # def remove_task(task):
# #     if task in todo_list:
# #         todo_list.remove(task)
# #         print(f"Task '{task}' removed successfully!")
# #     else:
# #         print("Task not found!")

# # # Function to display tasks
# # def display_tasks():
# #     if not todo_list:
# #         print("\nNo tasks to show!")
# #     else:
# #         print("\nTo-Do List:")
# #         for index, task in enumerate(todo_list, start=1):
# #             print(f"{index}. {task}")

# # # Menu-driven program
# # while True:
# #     print("\n--- To-Do List Manager ---")
# #     print("1. Add Task")
# #     print("2. Remove Task")
# #     print("3. View Tasks")
# #     print("4. Exit")

# #     choice = int(input("Enter your choice: "))

# #     if choice == 1:
# #         task = input("Enter task: ")
# #         add_task(task)

# #     elif choice == 2:
# #         task = input("Enter task to remove: ")
# #         remove_task(task)

# #     elif choice == 3:
# #         display_tasks()

# #     elif choice == 4:
# #         print("Exiting program...")
# #         break

# #     else:
# #         print("Invalid choice! Please try again.")


# #Mini Project 3: Student Grades Management (Using Tuples)
# # Tuple storing student names and their grades
# # students = ("Alice", "Bob", "Charlie", "David")
# # grades = (85, 92, 78, 90)

# # # 1. View all student grades
# # print("========== Student Grades ==========")
# # for i in range(len(students)):
# #     print(f"{students[i]}: {grades[i]}")

# # # 2. Highest, Lowest, and Average Grade
# # print("\n========== Grade Statistics ==========")
# # print("Highest Grade:", max(grades))
# # print("Lowest Grade:", min(grades))
# # print("Average Grade:", sum(grades) / len(grades))

# # # 3. Access a student's grade using index
# # student_name = "Charlie"
# # index = students.index(student_name)
# # print(f"\nGrade of {student_name}: {grades[index]}")



# #Mini Project 4: Inventory Management System using Tuples
# # Inventory Tuple (Item Name, Price)
# # 


# #Mini Project 5: Student Management System (Using Lists)
# # Student Management System using Lists

# students = []

# while True:
#     print("\n1. Add Student")
#     print("2. Remove Student")
#     print("3. Update Student Name")
#     print("4. Show All Students")
#     print("5. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         name = input("Enter Student Name: ")
#         students.append(name)
#         print("Student added successfully!")

#     elif choice == "2":
#         name = input("Enter Student Name to Remove: ")
#         if name in students:
#             students.remove(name)
#             print("Student removed successfully!")
#         else:
#             print("Student not found!")

#     elif choice == "3":
#         old_name = input("Enter Student Name to Update: ")
#         if old_name in students:
#             new_name = input("Enter New Student Name: ")
#             index = students.index(old_name)
#             students[index] = new_name
#             print("Student name updated successfully!")
#         else:
#             print("Student not found!")

#     elif choice == "4":
#         print("Student List:", students)

#     elif choice == "5":
#         print("Exiting program...")
#         break

#     else:
#         print("Invalid choice! Please try again.")

#Mini Project 2: Shopping Cart System
 # Initialize empty shopping cart
# cart = []

# # Function to add product
# def add_product(name, price):
#     cart.append([name, price])
#     print("Product added successfully!")

# # Function to remove product by name
# def remove_product(name):
#     for item in cart:
#         if item[0].lower() == name.lower():
#             cart.remove(item)
#             print("Product removed successfully!")
#             return
#     print("Product not found!")

# # Function to view cart
# def view_cart():
#     if not cart:
#         print("\nYour cart is empty!")
#         return

#     total_price = 0
#     print("\nShopping Cart:")
#     for item in cart:
#         print(f"Product: {item[0]} | Price: {item[1]}")
#         total_price += item[1]

#     print(f"\nTotal Items: {len(cart)}")
#     print(f"Total Price: {total_price}")

# # Menu-driven program
# while True:
#     print("\n1. Add Product")
#     print("2. Remove Product")
#     print("3. View Cart")
#     print("4. Checkout")

#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         name = input("Enter Product Name: ")
#         price = int(input("Enter Price: "))
#         add_product(name, price)

#     elif choice == 2:
#         name = input("Enter Product Name to Remove: ")
#         remove_product(name)

#     elif choice == 3:
#         view_cart()

#     elif choice == 4:
#         print("\nCheckout completed. Thank you for shopping!")
#         break

#     else:
#         print("Invalid choice! Please try again.")



#Mini Project 7 : Student Marks Analyzer using Tuples
        # Creating a tuple with marks of 5 subjects
marks = (85, 90, 78, 88, 92)

print("========== Student Marks ==========")
print("Marks:", marks)

# Calculating total, highest, lowest, and average marks
total = sum(marks)
highest = max(marks)
lowest = min(marks)
average = total / len(marks)

print("\n========== Marks Analysis ==========")
print("Total Marks:", total)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", average)

# Converting tuple to list to modify marks
marks_list = list(marks)
marks_list[2] = 80   # Modifying one subject mark

# Converting back to tuple
marks = tuple(marks_list)

print("\n========== Updated Marks ==========")
print("Updated Marks Tuple:", marks)

#Mini Project 8 : Shopping Cart System using Tuples
# Initial shopping cart tuple
cart = ("Laptop", "Mouse", "Keyboard", "Mouse", "Monitor")

# Function to view all products
def view_cart():
    if not cart:
        print("\nCart is empty!")
    else:
        print("\nProducts in Cart:")
        for item in cart:
            print("-", item)

# Menu-driven program
while True:
    print("\n--- Shopping Cart Menu (Using Tuples) ---")
    print("1. View Cart")
    print("2. Add Product")
    print("3. Remove Product")
    print("4. Count Product")
    print("5. View First Three Products")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # View Cart
    if choice == 1:
        view_cart()

    # Add Product
    elif choice == 2:
        product = input("Enter product to add: ")
        cart_list = list(cart)      # Convert tuple to list
        cart_list.append(product)   # Add product
        cart = tuple(cart_list)     # Convert back to tuple
        print("Product added successfully!")

    # Remove Product
    elif choice == 3:
        product = input("Enter product to remove: ")
        cart_list = list(cart)
        if product in cart_list:
            cart_list.remove(product)
            cart = tuple(cart_list)
            print("Product removed successfully!")
        else:
            print("Product not found in cart!")

    # Count Product
    elif choice == 4:
        product = input("Enter product name to count: ")
        print(f"{product} appears {cart.count(product)} time(s) in the cart")

    # Tuple Slicing
    elif choice == 5:
        print("\nFirst Three Products:")
        print(cart[:3])

    # Exit
    elif choice == 6:
        print("Exiting Shopping Cart System...")
        break

    else:
        print("Invalid choice! Please try again.")
