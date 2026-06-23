from tkinter import *
from tkinter import messagebox
w=Tk()
w.title("form")
w.geometry("700x500")
def sub():
    a=cb.get()
    b=cb1.get()
    c=cb2.get()
    data=f"{a}\n{b}\n{c}"
    messagebox.showinfo("details",data)
l1=Label(w,text="Day",font=("times",15))
l1.place(x=40,y=30)
l2=Label(w,text="Month",font=("times",15))
l2.place(x=200,y=30)
l3=Label(w,text="Year",font=("times",15))
l3.place(x=400,y=30)

cb=Spinbox(w,from_=1,to=30,width=20,state="readonly")
cb.place(x=30,y=60)
cb1=Spinbox(w,from_=1,to=12,width=20,state="readonly")
cb1.place(x=200,y=60)
cb2=Spinbox(w,from_=1990,to=2025,width=20,state="readonly")
cb2.place(x=400,y=60)

btn1=Button(w,text="Submit",font=('times',15),bg='blue',fg='white',command=sub)
btn1.place(x=150,y=150)
btn2=Button(w,text='cancel',font=("times",15),bg='red',fg='white')
btn2.place(x=300,y=150)
w.mainloop()

