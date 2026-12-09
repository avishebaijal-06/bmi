from tkinter import *
from tkinter.ttk import *
w,h=500,500
page=Tk()
page.title("bmi calculator")
page.geometry(f"{w}x{h}")

page.configure(bg="pink")
Label(page,text="bmi calculator",font="calibera 20 bold").place(x=180, y=30)
Label(page,text="enter weight",font="calibera 15 bold").place(x=40, y=80)
Label(page,text="enter height",font="calibera 15 bold").place(x=40, y=110)
weight=Entry(page,font="calibera 15 bold",width=5)
weight.place(x=200,y=80)
height=Entry(page,font="calibera 15 bold",width=5)
height.place(x=200,y=110)
wu=["kg","pounds","g"]
hu=["meters","inches""cms","feet"]
weightvar=StringVar()
wunit=Combobox(page,values=wu,font="calibera 15 bold",width=10)
wunit.place(x=350,y=80)
wunit.current(0)

page.mainloop()
