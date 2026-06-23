from cProfile import label
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk

w=Tk()
w.geometry("1000x700")
w.title("Movie Ticket booking System")
l=Label(w,text="🎬 Book My Show ",font=("times",20,"bold"),bg="light yellow",fg='black')
l.pack(fill='x')
note=ttk.Notebook(w)
note.pack()
frame1=Frame(note,width=1000,height=700,bg='skyblue')
frame2=Frame(note,width=1000,height=700,bg='white')

note.add(frame1,text="Ticket Booking")
note.add(frame2,text="Bill Summary")

screen_width=w.winfo_screenwidth()
screen_height=w.winfo_screenheight()

image_path=r"C:\Users\Anushya Kumari K\Downloads\images (4).jfif"
image=Image.open(image_path)
image=image.resize((screen_width, screen_height))
bg_image=ImageTk.PhotoImage(image)

bg_label=Label(frame1,image=bg_image)
bg_label.place(x=0,y=0)

movie=Label(frame1,text="Movie Name:",font=("times",15))
movie.place(x=300,y=100)
ent=ttk.Combobox(frame1,width=15,font=("times",15),state="readonly")
ent.place(x=450,y=100)
movies={"Leo": 150, "Jailer": 120, "KGF 2": 200, "Vikram": 180, "Kaidhi":150, "Thalaiva Thalaivi":120, "Beast":150, "vettaiyan":250}
ent['values']=list(movies.keys())

seat=Label(frame1,text="Seat Type:",font=("times",15))
seat.place(x=300,y=150)
ent1=ttk.Combobox(frame1,width=15,font=("times",15),state="readonly")
ent1.place(x=450,y=150)
seat_types = {"Normal": 1.0, "Premium": 1.5, "VIP": 2.0}
ent1['values']=values=list(seat_types.keys())


tickets=Label(frame1,text="No.of.tickets:",font=("times",15))
tickets.place(x=300,y=200)
a=Spinbox(frame1,from_=1,to=100,width=20,state="readonly",bd=5)
a.place(x=450,y=200)

bill_label = Label(frame2,text="",justify="left",anchor="nw",width=50,
                   font=("times", 18), bg='white')
bill_label.pack(pady=50)

def book_ticket():
    name=ent.get()
    seat=ent1.get()
    tickets=int(a.get())

    price_per_ticket=movies[name]*seat_types[seat]
    total_amt=price_per_ticket*tickets

    summary=(
        f" BILL SUMMARY\n\n"
        f"Movie:{name}\n"
        f"Seat Type:{seat}\n"
        f"No. of Tickets:{tickets}\n"
        f"Price per Ticket:₹{round(price_per_ticket, 2)}\n"
        f"TOTAL AMOUNT:₹{round(total_amt, 2)}\n\n"
        f"Thank You for Booking! 🍿"
    )

    bill_label.config(text=summary)

    note.select(frame2)


btn1=Button(frame1,text="Book Ticket",font=("times",20),
              bg='green',fg='white',command=book_ticket)
btn1.place(x=370, y=350)

w.mainloop()
