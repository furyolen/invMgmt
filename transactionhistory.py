from tkinter import ttk
from tkinter import *
from tkinter import messagebox
import mysql.connector

mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="nigesh",
        database = 'inventory')
mycursor = mydb.cursor()
mycursor.execute("USE inventory")

class TransactionHistoryPage:
    def __init__(self, root):
        self.root = root
        if not self.root.page3_open:
            self.root.page3_open = True
            self.transaction_history = Toplevel(root)
            self.transaction_history.config(bg='#032B44')
            self.transaction_history.title("transaction history")
            self.transaction_history.geometry('500x500')
            self.pro_analysis2 = Label(self.transaction_history, text="transaction history", bg='#032B44', fg='white', font=('Helvetica', 16, 'bold'))
            self.pro_analysis2.place(relx=0.5, rely=0.04, anchor='center')

            self.transaction_history.protocol("WM_DELETE_WINDOW", self.on_close)

            tree = ttk.Treeview(self.transaction_history)
            tree["columns"] = ("column1", "column2", "column3", "column4")
            tree.heading("#0", text="id")
            tree.heading("column1", text="product id")
            tree.heading("column2", text="type")
            tree.heading("column3", text="quantity")
            tree.heading("column4", text="date")
            tree.column("#0", width=10)
            tree.column("column1", width=35)
            tree.column("column2", width=45)
            tree.column("column3", width=45)
            tree.column("column4", width=45)

            tree.pack(fill='x', expand= True)

            def get_pr():
                mycursor.execute(f"SELECT * FROM transactions")
                prs = mycursor.fetchall()

                for item in tree.get_children():
                    tree.delete(item)

                if prs:
                    for pr in prs:
                        tree.insert("", "end", text=pr[0], values=(pr[1], pr[2], pr[3], pr[4]))

            self.sub1 = Button(self.transaction_history, text="Get History", command=get_pr, bg='#032B44', fg='white')
            self.sub1.place(relx=0.5, rely=0.15, anchor='center')        
        
    def on_close(self):
        self.root.page3_open = False
        self.transaction_history.destroy()