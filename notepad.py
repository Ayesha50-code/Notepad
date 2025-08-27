import tkinter as tk
from tkinter import filedialog, messagebox

# Create main window
root = tk.Tk()
root.title("Simple Notepad")
root.geometry("600x400")

# Text area
text_area = tk.Text(root, wrap="word", font=("Arial", 12))
text_area.pack(expand=1, fill="both")

# Function to open a file
def open_file():
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if file_path:
        try:
            with open(file_path, "r") as file:
                content = file.read()
            text_area.delete(1.0, tk.END)  # Clear text area
            text_area.insert(tk.END, content)  # Insert file content
            root.title(f"Simple Notepad - {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open file: {e}")

# Function to save a file
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if file_path:
        try:
            with open(file_path, "w") as file:
                file.write(text_area.get(1.0, tk.END))
            root.title(f"Simple Notepad - {file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file: {e}")

# Create a menu
menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menu_bar.add_cascade(label="File", menu=file_menu)

root.config(menu=menu_bar)

root.mainloop()
