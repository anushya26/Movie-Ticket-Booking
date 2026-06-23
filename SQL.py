import mysql.connector
regno=int(input("Enter your registration no."))
name=input("Enter your name")
dept=input("Enter your department")
c=mysql.connector.connect(host="localhost",user="root",password="",database="college")
cursor=c.cursor()
q='insert into student(Register_no,name,dept)values(%s,%s,%s) '
cursor.execute(q,(regno,name,dept))
c.commit()

