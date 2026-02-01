from tkinter import *

def convert_length():
    try:
        inches = float(entry_inches.get())
        centimeters = inches * 2.54
        result_label.config(text=f"{centimeters:.2f} cm")
    
root=tK()
root.title("lenght converter")
root.geomentry("400x400")

label_inches = tk.Label(root,text="Inches:")
label_inches.pack

entry_inches = tk.Entry(root)
entry_inches.pack

convert_button=tk.Button(root, text="Convert to CM", command=convert_length)
convert_button.pack

result_label = tk.Label(root, text="Result: 0.00 cm",)
result_label.pack