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


class AddSupplierPage:
    def __init__(self, root):
        self.root = root
        if not self.root.page3_open:
            self.root.page1_open = True
            self.add_supp = Toplevel(root)
            self.add_supp.config(bg='#032B44')
            self.add_supp.title("Add supplier")
            self.add_supp.geometry('500x500')
            self.add_supplier = Label(self.add_supp, text="Add supplier", font=('Helvetica', 16, 'bold'), bg='#032B44', fg='white')
            self.add_supplier.place(relx=0.5, rely=0.08, anchor='center')

            self.add_supp.protocol("WM_DELETE_WINDOW", self.on_close1)

            # Labelling
            self.supp_name = Label(self.add_supp, text="supplier name", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')
            self.supp_phone = Label(self.add_supp, text="supplier phone", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')
            
            # Creating Entries
            self.supp_name_entry = Entry(self.add_supp)
            self.supp_phone_entry = Entry(self.add_supp)
            
            # Creating submit button
            self.submit_b = Button(self.add_supp, text="submit", command=self.fill_check)

            # Placing entries and buttons
            self.supp_name.place(relx=0.33, rely=0.2, anchor='center')
            self.supp_name_entry.place(relx=0.66, rely=0.2, anchor='center')
            self.supp_phone.place(relx=0.33, rely=0.32, anchor='center')
            self.supp_phone_entry.place(relx=0.66, rely=0.32, anchor='center')
            self.submit_b.place(relx=0.5, rely=0.43, anchor='center')

            #customization
            self.supp_name_entry.config(width= 25)
            self.supp_phone_entry.config(width= 25)

    # Checks if all the boxes have been filled
    def fill_check(self):
        entries = [self.supp_name_entry, self.supp_phone_entry]
        if any(entry.get() == "" for entry in entries):
            messagebox.showwarning("Warning", message="You have not filled all the boxes.")
        else:
            self.sqlconnector()
            messagebox.showinfo("Inventory Management Sys", message="supplier added vroson")
    def sqlconnector(self):
        supp_name = self.supp_name_entry.get()
        supp_phone= self.supp_phone_entry.get()
        mycursor.execute(f"select supplier_name from supplier")
        myresult = mycursor.fetchall()
        Supplier_names = [item[0] for item in myresult]
        if supp_name in Supplier_names:
            messagebox.showerror("Error", message="supplier already exists")
        else:
            mycursor.execute(f"INSERT INTO supplier (supplier_name, phone) values( '{supp_name}', {int(supp_phone)})")
            mydb.commit()
            mycursor.execute("SELECT * FROM supplier")
            print(mycursor.fetchall())

    def on_close1(self):
        self.root.page1_open = False
        self.add_supp.destroy()

