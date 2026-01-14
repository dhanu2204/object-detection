
from tkinter import *
from PIL import ImageTk, Image
import tkinter as tk
import os

app = Tk()
app.title("Welcome")
app.geometry('1550x850')

img=Image.open("bg.jpg")
img=img.resize((1550,850))
bg=ImageTk.PhotoImage(img)
a=tk.Label(app,image=bg)
a.place(x=0,y=0)

# Add image
label = Label(app, image=bg)
label.place(x = 0,y = 0)

# Add text
label2 = Label(app, text = "VISION AID",bg="#3db7bf",
               font=("Times New Roman", 24))

label2.pack(pady = 50)


def button1():
    os.system('python detect.py')
    



def Submit():
    pass
    
b1=tk.Button(app,text="OBJECTDETECTION",command=button1,bg="#3db7bf",activebackground="#c21d54",fg="black",font=('Arial',16),height=2,width=20)
b1.place(x=700,y=400)


app.mainloop()

