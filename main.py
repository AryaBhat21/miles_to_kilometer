from tkinter import *

from play import calculate
def miles_to_km():
    miles = float(miles_input.get())
    km = miles * 1.689
    km_result.config(text = f"{km}")

window = Tk()
window.title("Milos to kilometer")
# window.minsize(width=600, height= 300)
window.config(padx=20, pady=20)

miles_input = Entry()
miles_input.grid(column=1, row=0)

miles_label = Label(text="Miles")
miles_label.grid(column=2,row=0)

equal_label = Label(text= "is equal to ")
equal_label.grid(column=0,row=1)

km_result=Label(text= " ")
km_result.grid(column=1,row=1)

km_label = Label(text = "km")
km_label.grid(column=2, row=1)


calc_button = Button(text="Calculate", command=miles_to_km)
calc_button.grid(column=1,row=2)






































window.mainloop()