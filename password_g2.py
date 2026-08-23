import tkinter as tk
import random
import string

def generate_password():
    try:
        length = int(entry_length.get())
        characters = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(characters) for _ in range(length))
        entry_result.delete(0, tk.END)
        entry_result.insert(0, password)
    except ValueError:
        entry_result.delete(0, tk.END)
        entry_result.insert(0, "❌ أدخل رقم صحيح")

def copy_password():
    password = entry_result.get()
    if password:
        window.clipboard_clear()
        window.clipboard_append(password)
        window.update()
        lbl_status.config(text="✅ تم النسخ إلى الحافظة")
    else:
        lbl_status.config(text="⚠️ لا توجد كلمة مرور للنسخ")

# نافذة
window = tk.Tk()
window.title("🔑 مولد كلمات المرور")
window.geometry("400x250")

# طول كلمة المرور
label_length = tk.Label(window, text="طول كلمة المرور:")
label_length.pack(pady=5)

entry_length = tk.Entry(window)
entry_length.pack(pady=5)

# زر التوليد
btn_generate = tk.Button(window, text="توليد كلمة مرور", command=generate_password)
btn_generate.pack(pady=10)

# خانة النتيجة
entry_result = tk.Entry(window, width=40)
entry_result.pack(pady=5)

# زر النسخ
btn_copy = tk.Button(window, text="📋 نسخ", command=copy_password)
btn_copy.pack(pady=10)

# رسالة حالة
lbl_status = tk.Label(window, text="", fg="green")
lbl_status.pack()

window.mainloop()
