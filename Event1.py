# Import necessary ibraries 
from tkinter import * 
from tkinter import messagebox 

# Setup Tkinter window 
root = Tk()
root.geometry("200x200")

# Function for Displaying warning Message 
# This will be called once the button is clicked 
# messagebox.showwarning("Warning Name", "Text to be displayed")
def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found.")

# Adding Button Widgetto window 
button = Button(root, text="Scan for virus", command=msg)
button.place(x=40, y=80)

# Entering main event loop
root.mainloop()
