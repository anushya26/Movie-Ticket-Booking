import mysql.connector
c=mysql.connector.connect(host="localhost",user="root",password="",database="college")
cursor=c.cursor()

print("1. Insert Student")
print("2. Update Student Name")
print("3. Delete Student")
choice = int(input("Enter your choice: "))

if choice == 1:
    reg = int(input("Enter Registration No: "))
    name = input("Enter Student Name: ")
    dept = input("Enter Department: ")
    q = "insert into student(Register_no, name, dept) values (%s,%s,%s)"
    cursor.execute(q, (reg, name, dept))
    c.commit()
    print("Inserted Successfully!")


elif choice == 2:
    reg = int(input("Enter Register No to Update: "))
    dept = input("Enter Department: ")
    q = "update student set dept=%s where Register_no=%s"
    cursor.execute(q, (dept, reg))
    c.commit()
    print("Updated Successfully!")


elif choice == 3:
    reg = int(input("Enter Register No to Delete: "))
    q = "delete from student where Register_no=%s"
    cursor.execute(q, (reg,))
    c.commit()
    print("Deleted Successfully!")

else:
    print("Exit")

c.close()
