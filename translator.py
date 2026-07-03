import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator

def translate_text():
    text = input_text.get("1.0", tk.END).strip()
    target_lang = lang_combobox.get().lower()
    
    try:
        # Translate the text
        translated = GoogleTranslator(source='auto', target=target_lang).translate(text)
        
        # Update output
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
    except Exception as e:
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, f"Error: {e}")

# GUI Setup
root = tk.Tk()
root.title("CodeAlpha Language Translator")

input_text = tk.Text(root, height=10, width=40)
input_text.pack(pady=10)

# Language selection (Simplified list)
languages = ['english', 'spanish', 'french', 'german', 'hindi']
lang_combobox = ttk.Combobox(root, values=languages)
lang_combobox.set("english")
lang_combobox.pack()

translate_btn = tk.Button(root, text="Translate", command=translate_text)
translate_btn.pack(pady=10)

output_text = tk.Text(root, height=10, width=40)
output_text.pack(pady=10)

root.mainloop()