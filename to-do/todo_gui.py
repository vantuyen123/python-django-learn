import tkinter as tk
from tkinter import messagebox, font
import json
import os
from settings import Colors, Fonts, DATA_FILE


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ứng dụng TO-DO List")
        self.root.geometry("450x600")
        self.root.configure(bg=Colors.bg)
        self.root.resizable(False, False)

        # Custom Fonts
        self.header_font = Fonts.header
        self.button_font = Fonts.button
        self.task_font = Fonts.task

        # --- HEADER ---
        self.header_frame = tk.Frame(root, bg=Colors.header, height=100)
        self.header_frame.pack(fill=tk.X)
        
        self.header_label = tk.Label(
            self.header_frame, 
            text="Danh sách công việc", 
            font=self.header_font, 
            bg=Colors.header, 
            fg="white", 
            pady=30
        )
        self.header_label.pack()

        # --- INPUT SECTION ---
        self.content_frame = tk.Frame(root, bg=Colors.bg, padx=20, pady=20)
        self.content_frame.pack(fill=tk.BOTH, expand=True)

        self.input_label = tk.Label(self.content_frame, text="Thêm công việc mới:", font=("Helvetica", 10, "bold"), bg=Colors.bg, fg="#7F8C8D")
        self.input_label.pack(anchor="w", pady=(0, 5))

        self.entry_frame = tk.Frame(self.content_frame, bg=Colors.bg)
        self.entry_frame.pack(fill=tk.X, pady=(0, 20))

        self.task_entry = tk.Entry(
            self.entry_frame, 
            font=self.task_font, 
            bg="white", 
            fg=Colors.text, 
            relief="flat", 
            highlightthickness=1, 
            highlightbackground=Colors.entry_border,
            highlightcolor=Colors.header,
            insertbackground=Colors.header
        )
        self.task_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8, padx=(0, 10))
        self.task_entry.bind('<Return>', lambda event: self.add_task())

        self.add_button = tk.Button(
            self.entry_frame, 
            text="THÊM", 
            command=self.add_task, 
            bg=Colors.btn_add, 
            fg="black", 
            font=self.button_font, 
            relief="flat", 
            padx=15,
            cursor="hand2",
            activebackground="#219150",
            activeforeground="black"
        )
        self.add_button.pack(side=tk.RIGHT)

        # --- LIST SECTION ---
        self.list_label = tk.Label(self.content_frame, text="Việc cần làm hôm nay:", font=("Helvetica", 10, "bold"), bg=Colors.bg, fg="#7F8C8D")
        self.list_label.pack(anchor="w", pady=(0, 5))

        self.listbox_container = tk.Frame(self.content_frame, bg="white", highlightthickness=1, highlightbackground=Colors.entry_border)
        self.listbox_container.pack(fill=tk.BOTH, expand=True)

        self.scrollbar = tk.Scrollbar(self.listbox_container)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tasks_listbox = tk.Listbox(
            self.listbox_container, 
            font=self.task_font, 
            bg="white", 
            fg=Colors.text, 
            borderwidth=0, 
            highlightthickness=0, 
            selectbackground="#D2E3FC", 
            selectforeground="#1A73E8",
            yscrollcommand=self.scrollbar.set,
            activestyle="none"
        )
        self.tasks_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.scrollbar.config(command=self.tasks_listbox.yview)

        # --- FOOTER ACTIONS ---
        self.footer_frame = tk.Frame(self.content_frame, bg=Colors.bg)
        self.footer_frame.pack(fill=tk.X, pady=(20, 0))

        self.delete_selected_btn = tk.Button(
            self.footer_frame, 
            text="XÓA VIỆC CHỌN", 
            command=self.delete_selected_task, 
            bg=Colors.btn_delete, 
            fg="black", 
            font=self.button_font, 
            relief="flat", 
            padx=10,
            cursor="hand2",
            activebackground="#D44644",
            activeforeground="black"
        )
        self.delete_selected_btn.pack(side=tk.LEFT)

        self.clear_all_btn = tk.Button(
            self.footer_frame, 
            text="XÓA TẤT CẢ", 
            command=self.clear_all, 
            bg="#7F8C8D", 
            fg="black", 
            font=self.button_font, 
            relief="flat", 
            padx=10,
            cursor="hand2",
            activebackground="#636E72",
            activeforeground="black"
        )
        self.clear_all_btn.pack(side=tk.RIGHT)
        self.load_task()

    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            self.tasks_listbox.insert(tk.END, f" •  {task}")
            self.task_entry.delete(0, tk.END)
            self.save_tasks()
        else:
            messagebox.showwarning("Thông báo", "Vui lòng nhập nội dung công việc!")

    def delete_selected_task(self):
        try:
            selected_task_index = self.tasks_listbox.curselection()[0]
            self.tasks_listbox.delete(selected_task_index)
            self.save_tasks()
        except IndexError:
            messagebox.showwarning("Thông báo", "Vui lòng chọn một công việc để xóa!")

    def clear_all(self):
        if self.tasks_listbox.size() == 0:
            return
        if messagebox.askyesno("Xác nhận", "Bạn có chắc chắn muốn xóa toàn bộ danh sách không?"):
            self.tasks_listbox.delete(0, tk.END)
            self.save_tasks()

    def save_tasks(self):
        tasks = self.tasks_listbox.get(0, tk.END)
        with open(DATA_FILE,"w",encoding="utf-8") as f:
            json.dump(list(tasks),f,ensure_ascii=False,indent=4)
    
    def load_task(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE,"r",encoding="utf-8") as f:
                try:
                    tasks = json.load(f)
                    for task in tasks:
                        self.tasks_listbox.insert(tk.END,task)
                except json.JSONDecodeError:
                    pass

                

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()