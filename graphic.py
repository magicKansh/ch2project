'''
Name: Ekansh Simgekar
Date: 10/20/25
Program: Full Price Calc
Extra: Used a dictionary type to save all 50 US states and assigned them their state tax percentage
'''
from tkinter import *
import tkinter as tk
from tkinter import ttk

def get_entry_value():
    objects = entry.get()
    state = selected_option.get().lower()
    price = entry3.get()
    tip = entry4.get()
    print(objects, state, price, tip)

root = Tk()
root.title("Sales Calculator")
root.geometry("600x550")


label = Label(root, text="Welcome to a total sales calculator!")
label.pack(pady=10) 

entry = tk.Entry(root, width=50)
entry.pack(pady=10)
entry.insert(0, "What are you buying? ")

options = {
    "States",
    "Alabama", 
    "Alaska",
    "Arizona",
    "Arkansas",
    "California",
    "Colorado",
    "Connecticut",
    "Delaware", 
    "Florida",
    "Georgia",
    "Hawaii",
    "Idaho",
    "Illinois",
    "Indiana",
    "Iowa",
    "Kansas",
    "Kentucky",
    "Louisiana",
    "Maine",
    "Maryland",
    "Massachusetts",
    "Michigan",
    "Minnesota",
    "Mississippi",
    "Missouri",
    "Montana",  
    "Nebraska",
    "Nevada",
    "New Hampshire", 
    "New Jersey",
    "New Mexico",
    "New York",
    "North Carolina",
    "North Dakota",
    "Ohio",
    "Oklahoma",
    "Oregon",  
    "Pennsylvania",
    "Rhode Island",
    "South Carolina",
    "South Dakota",
    "Tennessee",
    "Texas",
    "Utah",
    "Vermont",
    "Virginia",
    "Washington",
    "West Virginia",
    "Wisconsin",
    "Wyoming",
}
options.sort()
    

dropdown = ttk.Combobox(root, values=items, state="readonly")
dropdown.set("Select an item")  # Set default placeholder
dropdown.pack(pady=20)


option_menu = tk.OptionMenu(root, selected_option, *options)
option_menu.pack(pady=20)


entry3 = tk.Entry(root, width=50)
entry3.pack(pady=10)
entry3.insert(0, "What is the price of your object? ")


entry4 = tk.Entry(root, width=50)
entry4.pack(pady=10)
entry4.insert(0, "How much do you want to tip? ")

button = tk.Button(root, text="Submit All", command=get_entry_value)
button.pack(pady=5)



root.mainloop()
