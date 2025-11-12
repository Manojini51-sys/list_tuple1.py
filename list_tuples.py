students=[]#list to store(name,grade)
while True:
    print("\n1. add student")
    print("2. view all students")
    print("3. calculate average grade")
    print("4. exit")
    choice=input("enter your choice: ")

    if choice == '1':
        name = input("enter student name: ")
        grade = float(input("enter grade: "))
        students.append((name, grade))#store as tuple
        print("Student added sucessfully!")
    elif choice == '2':
        print("\n---Student list---")
        for s in students:
            print(f"Name: {s[0]}, grade: {s[1]}")
    elif choice=='3':
        if len(students) == 0:
            print("No students to calculate average.")
        else:
            total=0
            for s in students:
                total += s[1]
            average = total / len(students)
            print(f"average grade: {average:.2f}")
    elif choice =='4':
        print("existing program. Good bye!")
        break
    else:
        print("invalid choice! Please try again.")

    
