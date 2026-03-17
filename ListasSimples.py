import customtkinter as ctk
from tkinter import messagebox

class TaskNode:
    def __init__(self, description, priority):
        self.description = description
        self.priority = priority
        self.next = None

class ToDoList:
    def __init__(self):
        self.head = None

    def add_task_manual(self, description, priority):
        new_node = TaskNode(description, priority)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

    def get_tasks_report(self):
        report = ""
        current = self.head
        count = 1
        while current is not None:
            report += f"{count}. [{current.priority.upper()}] - {current.description}\n"
            current = current.next
            count += 1
        return report if report != "" else "No hay tareas en la lista."

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("UCC - Taller Listas Simples con Prioridad")
        self.geometry("500x650")
        self.engine = ToDoList()

        ctk.set_appearance_mode("dark")
        
        self.label = ctk.CTkLabel(self, text="GESTOR DE TAREAS", font=("Arial", 20, "bold"))
        self.label.pack(pady=20)
        
        self.entry = ctk.CTkEntry(self, placeholder_text="Nueva actividad...", width=350)
        self.entry.pack(pady=10)

        self.priority_menu = ctk.CTkOptionMenu(self, values=["Baja", "Media", "Alta"], width=350)
        self.priority_menu.pack(pady=10)
        self.priority_menu.set("Media")

        self.btn = ctk.CTkButton(self, text="Insertar TArea", command=self.process_input, fg_color="#1f6aa5")
        self.btn.pack(pady=15)

        self.textbox = ctk.CTkTextbox(self, width=400, height=300, font=("Consolas", 12))
        self.textbox.pack(pady=20)
        self.textbox.configure(state="disabled")

    def process_input(self):
        data = self.entry.get()
        priority = self.priority_menu.get()
        
        if data.strip():
            self.engine.add_task_manual(data, priority)
            self.entry.delete(0, 'end')
            self.refresh_view()
        else:
            messagebox.showwarning("Error", "Debe ingresar una descripción.")

    def refresh_view(self):
        self.textbox.configure(state="normal")
        self.textbox.delete("1.0", "end")
        content = self.engine.get_tasks_report()
        self.textbox.insert("end", content)
        self.textbox.configure(state="disabled")

if __name__ == "__main__":
    app = App()
    app.mainloop()