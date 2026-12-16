from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox 
w,h=500,500
page=Tk()
page.title("bmi calculator")
page.geometry(f"{w}x{h}")

page.configure(bg="pink")

def calculate():
    w=weight.get()
    h=float(height.get())
    print (type(w))
    w=float(w)
    weightunit=wunit.get()
    heightunit=hunit.get()
    if weightunit=="g":
        w=w/1000
    elif weightunit=="pounds":
        w=w*0.453592
    if heightunit=="feet":
        h=h*0.3048
    elif heightunit=="inches":
        h=h*0.0254
    elif heightunit=="cms":
        h=h*0.01
    bmi=w/(h*h)
    messagebox.showinfo("Your BMI",f"{bmi}")


Label(page,text="bmi calculator",font="calibera 20 bold").place(x=180, y=30)
Label(page,text="enter weight",font="calibera 15 bold").place(x=40, y=80)
Label(page,text="enter height",font="calibera 15 bold").place(x=40, y=110)
weight=Entry(page,font="calibera 15 bold",width=5)
weight.place(x=200,y=80)
height=Entry(page,font="calibera 15 bold",width=5)
height.place(x=200,y=110)
wu=["kg","pounds","g"]
hu=["meters","inches","cms","feet"]
weightvar=StringVar()
wunit=Combobox(page,values=wu,font="calibera 15 bold",width=10)
wunit.place(x=350,y=80)
wunit.current(0)


heightvar=StringVar()
hunit=Combobox(page,values=hu,font="calibera 15 bold",width=10)
hunit.place(x=350,y=110)
hunit.current(0) 

Button(page, text="Calculate BMI", command=calculate).place(x=200,y=160)

page.mainloop()
