from tkinter import *

window = Tk()
window.title("My First GUI Program ")
window.minsize(width=500, height=300)

#label
my_label = Label(text="I am a label",font=("Arial",24,"bold"))
my_label.pack()

#adv arguments: we can always give default values when they r mostly usedd n directly call
#by empty parenthesis howvr to chnage we can rewrite it like b=5


#unlimited positional arguments:
#def add(*args): #args can be changed but * v imp , this makes function to have any numebr of arguments
#    for n in args:
#       print(n)

#** operator many keyword arg

my_label["text"] = "New Text"
my_label.config(text="New Text")


#button

def button_clicked():
    print("I got clicked")
    new_text = input.get()
    my_label.config(text=new_text)



button = Button(text="Click me", command=button_clicked) #name of func not callig
button.pack()

#entry
input = Entry(width = 10)
input.pack()


#learnt about text - many lines





window.mainloop()

