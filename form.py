from cProfile import label
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
w=Tk()
w.title("form")
w.geometry("1000x700")
def sub():
    a=ent1.get()
    b=ent2.get()
    c=ent3.get()
    data=f"{a}\n{b}\n{c}"
    messagebox.showinfo("details",data)
    if gender.get() == 1:
        e=ch1.cget('text')
    messagebox.showinfo("details",e)
    if gender.get() == 2:
        f = ch1.cget('text')
    messagebox.showinfo("details", f)
    value=[]
    if c1.cget()==1:
        o=d1.cget('text')
        value.append(o)
    if c2.cget()==1:
        p=d2.cget('text')
        value.append(p)
    if c3.cget()==1:
        s=d3.cget('text')
        value.append(s)
    messagebox.showinfo("details",value)
    h=y.get()
    messagebox.showinfo("details",h)
    a1 = cb.get()
    b1 = cb1.get()
    c11 = cb2.get()
    data1 = f"{a1}\n{b1}\n{c11}"
    messagebox.showinfo("details", data1)


def clear():
    ent1.delete(0,END)
    ent2.delete(0,END)
    ent3.delete(0,END)

l=Label(w,text="Registerform",font=("times",20,"bold"),bg="black",fg='white')
l.pack(fill='x')
l1=Label(w,text="Name:",font=("times",20))
l1.place(x=50,y=100)
l2=Label(w,text="age:",font=("times",20))
l2.place(x=50,y=150)
l3=Label(w,text="Gender:",font=("times",20))
l3.place(x=50,y=200)
gender=IntVar()
ch1=Radiobutton(w,text="Male",font=('times',15),variable=gender,value=1)
ch1.place(x=150,y=200)
ch2=Radiobutton(w,text="Female",font=('times',15),variable=gender,value=2)
ch2.place(x=250,y=200)
l4=Label(w,text="Phone:",font=("times",20))
l4.place(x=50,y=250)
l5=Label(w,text="Language:",font=("times",20))
l5.place(x=50,y=300)
c1=IntVar()
c2=IntVar()
c3=IntVar()
d1=Checkbutton(w,text='Tamil',font=('times',15),onvalue=1,offvalue=0,variable=c1)
d1.place(x=175,y=300)
d2=Checkbutton(w,text='English',font=('times',15),onvalue=1,offvalue=0,variable=c2)
d2.place(x=275,y=300)
d3=Checkbutton(w,text='Telugu',font=('times',15),onvalue=1,offvalue=0,variable=c3)
d3.place(x=375,y=300)
l6=Label(w,text="DOB:",font=("times",15))
l6.place(x=50,y=350)

cb=Spinbox(w,from_=1,to=30,width=20,state="readonly")
cb.place(x=150,y=350)
cb1=Spinbox(w,from_=1,to=12,width=20,state="readonly")
cb1.place(x=300,y=350)
cb2=Spinbox(w,from_=1990,to=2025,width=20,state="readonly")
cb2.place(x=450,y=350)
l6=Label(w,text="Courses:",font=("times",20))
l6.place(x=50,y=400)
y=ttk.Combobox(w,width=20,font=("times",20),state="readonly")
y.place(x=150,y=400)
y['values']=('C','C++','Python','Java')

ent1=Entry(w,width=15,font=("times",20))
ent1.place(x=150,y=100)
ent2=Entry(w,width=15,font=("times",20))
ent2.place(x=150,y=150)
ent3=Entry(w,width=15,font=("times",20))
ent3.place(x=150,y=250)


btn1=Button(w,text="submit",font=("times",20),bg='blue',fg='white',command=sub)
btn1.place(x=50,y=500)
btn2=Button(w,text='cancel',font=("times",20),bg='red',fg='white',command=clear)
btn2.place(x=200,y=500)
w.mainloop()