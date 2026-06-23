from cProfile import label
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import mysql.connector
w=Tk()
w.title("form")
w.geometry("800x700")


def sub():
    Name=ent1.get()
    age=ent2.get()
    Gender=ent3.get()
    City=ent4.get()
    State=ent5.get()
    messagebox.showinfo("details",'Inserted Sucessfully')
def clear():
    ent1.delete(0,END)
    ent2.delete(0,END)
    ent3.delete(0,END)
    ent4.delete(0,END)
    ent5.delete(0,END)
l=Label(w,text="Registerform",font=("times",20,"bold"),bg="black",fg='white')
l.pack(fill='x')
l1=Label(w,text="Name:",font=("times",20))
l1.place(x=50,y=100)
l2=Label(w,text="age:",font=("times",20))
l2.place(x=50,y=200)
l3=Label(w,text="Gender:",font=("times",20))
l3.place(x=50,y=300)
l4=Label(w,text="City:",font=("times",20))
l4.place(x=50,y=400)
l5=Label(w,text="State:",font=("times",20))
l5.place(x=50,y=500)
ent1=Entry(w,width=15,font=("times",20))
ent1.place(x=150,y=100)
ent2=Entry(w,width=15,font=("times",20))
ent2.place(x=150,y=200)
ent3=Entry(w,width=15,font=("times",20))
ent3.place(x=150,y=300)
ent4=Entry(w,width=15,font=("times",20))
ent4.place(x=150,y=400)
ent5=Entry(w,width=15,font=("times",20))
ent5.place(x=150,y=500)

btn1=Button(w,text="submit",font=("times",20),bg='blue',fg='white',command=sub)
btn1.place(x=50,y=600)
btn2=Button(w,text='cancel',font=("times",20),bg='red',fg='white',command=clear)
btn2.place(x=200,y=600)
w.mainloop()