import os
import tkinter as tk
from tkinter import filedialog, messagebox

class FileExplorer:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple File Explorer")
        self.root.geometry("600x400")

        # Current directory label
        self.label = tk.Label(root, text="No folder selected", anchor="w")
        self.label.pack(fill="x")

        # Listbox to show files/folders
        self.listbox = tk.Listbox(root)
        self.listbox.pack(fill="both", expand=True)
        self.listbox.bind("<Double-1>", self.open_item)

        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(fill="x")

        self.open_btn = tk.Button(btn_frame, text="Open Folder", command=self.open_folder)
        self.open_btn.pack(side="left", padx=5, pady=5)

        self.back_btn = tk.Button(btn_frame, text="Back", command=self.go_back)
        self.back_btn.pack(side="left", padx=5, pady=5)

        # Store current directory
        self.current_dir = ""

    def open_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.current_dir = folder
            self.show_files()

    def show_files(self):
        self.listbox.delete(0, tk.END)
        self.label.config(text=self.current_dir)

        try:
            files = os.listdir(self.current_dir)
            for f in files:
                self.listbox.insert(tk.END, f)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def open_item(self, event):
        selection = self.listbox.curselection()
        if not selection:
            return
        filename = self.listbox.get(selection[0])
        path = os.path.join(self.current_dir, filename)

        if os.path.isdir(path):
            self.current_dir = path
            self.show_files()
        else:
            try:
                os.startfile(path)
            except AttributeError:
            
                try:
                    os.system(f'xdg-open "{path}"')
                except Exception as e:
                    messagebox.showerror("Error", str(e))

    def go_back(self):
        if self.current_dir:
            parent = os.path.dirname(self.current_dir)
            if parent and parent != self.current_dir:
                self.current_dir = parent
                self.show_files()

if __name__ == "__main__":
    root = tk.Tk()
    app = FileExplorer(root)
    root.mainloop()
