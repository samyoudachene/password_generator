import tkinter as tk
import string
import random


def generate_password():
    try:
        length = int(entry_length.get())
        characters = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(characters) for _ in range(length))
        entry_result.delete(0,tk.END)             # to delete the old txt 
        entry_result.insert(0,password)           # and print the new when we click generate 
        
    except:
        entry_result.delete(0,tk.END)
        entry_result.insert(0,"Enter a correct number!")
        
        
        
window = tk.Tk()
window.title("🔑 مولد كلمات المرور")
window.geometry("400x200")

label_length = tk.Label(window, text="طول كلمة المرور:")
label_length.pack(pady=5)

entry_length = tk.Entry(window)
entry_length.pack(pady=5)

btn_generate = tk.Button(window, text="توليد كلمة مرور", command=generate_password)
btn_generate.pack(pady=10)

entry_result = tk.Entry(window, width=40)
entry_result.pack(pady=5)

window.mainloop()    
    