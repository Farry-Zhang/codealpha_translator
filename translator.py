# ==============================
# Language Translation Tool
# ==============================
from tkinter import *
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES

# 创建窗口
root = Tk()
root.title("Language Translation Tool")
root.geometry("600x400")
root.resizable(False, False)

# 翻译器实例
translator = Translator()

# ----------------------------
# 函数定义
# ----------------------------
def translate_text():
    try:
        src_lang = src_lang_combo.get()
        dest_lang = dest_lang_combo.get()
        input_text = text_input.get("1.0", END).strip()
        
        if not input_text:
            messagebox.showwarning("Warning", "Please enter text to translate.")
            return
        
        # 翻译
        translated = translator.translate(input_text, src=src_lang, dest=dest_lang)
        text_output.delete("1.0", END)
        text_output.insert(END, translated.text)
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed: {e}")

def copy_to_clipboard():
    output_text = text_output.get("1.0", END).strip()
    root.clipboard_clear()
    root.clipboard_append(output_text)
    messagebox.showinfo("Copied", "Translated text copied to clipboard!")

# ----------------------------
# 界面布局
# ----------------------------
Label(root, text="Enter text:", font=("Arial", 12)).pack(pady=5)
text_input = Text(root, height=5, width=70)
text_input.pack()

# 语言选择栏
frame = Frame(root)
frame.pack(pady=10)

Label(frame, text="From:").grid(row=0, column=0, padx=5)
src_lang_combo = ttk.Combobox(frame, values=list(LANGUAGES.keys()), width=15)
src_lang_combo.set("en")
src_lang_combo.grid(row=0, column=1, padx=5)

Label(frame, text="To:").grid(row=0, column=2, padx=5)
dest_lang_combo = ttk.Combobox(frame, values=list(LANGUAGES.keys()), width=15)
dest_lang_combo.set("zh-cn")
dest_lang_combo.grid(row=0, column=3, padx=5)

Button(root, text="Translate", command=translate_text, bg="#4CAF50", fg="white", width=15).pack(pady=10)

Label(root, text="Translated text:", font=("Arial", 12)).pack()
text_output = Text(root, height=5, width=70)
text_output.pack()

Button(root, text="Copy Result", command=copy_to_clipboard, bg="#2196F3", fg="white", width=15).pack(pady=5)

root.mainloop()
