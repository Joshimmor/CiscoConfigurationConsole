import tkinter as tk
class ConnectionChoice:
    root = None
    connection_choice = None
    connection_choices = ['Console Connection', 'SSH Connection']
    def __init__(self,root):
        self.root= root

        self.root.geometry('200x200')
        self.connection_choice = tk.StringVar()
        self.connection_choice.set("Console Connection")
        connection_label = tk.Label(root,text="Connection Type:").pack()

        hostname_entry = tk.OptionMenu(root,self.connection_choice , *self.connection_choices)
        hostname_entry.pack(pady=10)
        self.connection_string_frame = tk.Frame(self.root)
        self.connection_string_frame.pack()

        button = tk.Button(root, text="Next", command=self.show_selection)
        button.pack(pady=10)  
    # Button function
    def show_selection(self):
        print("Selected switch:", self.connection_choice.get())
        if self.connection_choice.get() == 'SSH Connection':
            self.show_connection_string()
    def show_connection_string(self):
        connection_string = tk.StringVar()
        
        connection_string_label = tk.Label(self.connection_string_frame,text="Connection String").grid(row=0)
        connection_string_entry = tk.Entry(self.connection_string_frame,textvariable=connection_string).grid(row=1)
  