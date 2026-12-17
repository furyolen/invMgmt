from tkinter import ttk
from tkinter import *
from tkinter import messagebox
import mysql.connector
from datetime import datetime

mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="nigesh",
        database = 'inventory')
mycursor = mydb.cursor()
mycursor.execute("USE inventory")

class AddPrPage:
    def __init__(self, root):
        self.root = root
        if not self.root.page1_open:
            self.root.page1_open = True
            self.add_pr = Toplevel(root)
            self.add_pr.config(bg='#032B44')
            self.add_pr.title("Add Product")
            self.add_pr.geometry('500x500')
            self.add_pr2 = Label(self.add_pr, text="Add Product", font=('Helvetica', 16, 'bold'), bg='#032B44', fg='white')
            self.add_pr2.place(relx=0.5, rely=0.08, anchor='center')

            self.add_pr.protocol("WM_DELETE_WINDOW", self.on_close1)

            # Labelling
            self.pr_name = Label(self.add_pr, text="product name", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')
            self.pr_tag = Label(self.add_pr, text="product tag", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')
            self.pr_quant =Label(self.add_pr, text="product quantity", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')
            self.pr_price =Label(self.add_pr, text="product price", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')
            self.pr_supplier =Label(self.add_pr, text="Supplier name", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')

            # Creating Entries
            self.pr_name1 = Entry(self.add_pr)
            self.pr_tag1 = Entry(self.add_pr)
            self.pr_quant1 = Entry(self.add_pr)
            self.pr_price1 = Entry(self.add_pr)
            self.clicked = StringVar()
            self.clicked.set("select supplier")
            mycursor.execute("SELECT supplier_name FROM supplier")
            names = mycursor.fetchall()
            options = [i[0] for i in names]
            self.drop = OptionMenu(self.add_pr, self.clicked, *options)
            
            
            

            # Creating submit button
            self.submit_b = Button(self.add_pr, text="submit", command=self.fill_check)

            # Placing entries and buttons
            self.pr_name.place(relx=0.22, rely=0.2, anchor='center')
            self.pr_tag.place(relx=0.22, rely=0.26, anchor='center')
            self.pr_price.place(relx=0.22, rely=0.32, anchor='center')
            self.pr_quant.place(relx=0.20, rely=0.38, anchor='center')
            self.pr_name1.place(relx=0.55, rely=0.2, anchor='center')
            self.pr_tag1.place(relx=0.55, rely=0.26, anchor='center')
            self.pr_price1.place(relx=0.55, rely=0.32, anchor='center')
            self.pr_quant1.place(relx=0.55, rely=0.38, anchor='center')
            self.drop.place(relx = 0.55, rely = 0.46, anchor= 'center')
            self.pr_supplier.place(relx=0.20, rely=0.46, anchor='center')
            self.submit_b.place(relx=0.5, rely=0.6, anchor='center')
            

            #customization
            self.pr_name1.config(width= 25)
            self.pr_quant1.config(width= 25)
            self.pr_price1.config(width= 25)
            self.pr_tag1.config(width= 25)
            self.drop.config(width = 20, borderwidth= 2,height= 1)

    # Checks if all the boxes have been filled
    def fill_check(self):
        entries = [self.pr_name1, self.pr_tag1, self.pr_quant1, self.pr_price1, self.clicked]
        if any(entry.get() == "" for entry in entries):
            messagebox.showwarning("Warning", message="You have not filled all the boxes.")
        else:
            self.sqlconnector()
            messagebox.showinfo("Inventory Management Sys", message="Data Successfully submitted!")
    def sqlconnector(self):
        pname = self.pr_name1.get()
        ptag = self.pr_tag1.get()
        pprice = self.pr_price1.get()
        pquant = self.pr_quant1.get()
        supplier = self.clicked.get()

        mycursor.execute("select p.product_name, s.supplier_name from supplied_by sb join product p on sb.product_id = p.id join supplier s on sb.supplier_id = s.supplier_id")
        myresult = mycursor.fetchall()

        if (pname, supplier) in myresult:
            messagebox.showerror("Error", message="Product already exists")
            mycursor.execute(f"update product p join supplied_by sb on p.id = sb.product_id join supplier s on sb.supplier_id = s.supplier_id set p.prod_quantity = {pquant} where p.product_name = '{pname}' and s.supplier_name = '{supplier}'")
            mycursor.execute(f"select p.id from product p join supplied_by sb on p.id = sb.product_id join supplier s on sb.supplier_id = s.supplier_id where p.product_name = '{pname}' and s.supplier_name = '{supplier}'")
            product_id = mycursor.fetchone()[0]
            mycursor.execute(f"insert into transactions (product_id, transaction_type, quantity, t_date) values({product_id}, 'updation', {pquant}, '{datetime.today().strftime('%Y-%m-%d')}')")
            mydb.commit()
        else:
            mycursor.execute(f"insert into product (product_name, prod_tag, prod_price, prod_quantity) values('{pname}', {int(ptag)}, {int(pprice)}, {int(pquant)})")
            mycursor.execute("select max(id) from product")
            product_id = mycursor.fetchone()[0]
            mycursor.execute(f"insert into transactions (product_id, transaction_type, quantity, t_date) values({product_id}, 'addition', {pquant}, '{datetime.today().strftime('%Y-%m-%d')}')")
            mycursor.execute(f"select supplier_id from supplier where supplier_name = '{supplier}'")
            supp_id = mycursor.fetchone()[0]
            mycursor.execute(f"insert into supplied_by values({supp_id}, {product_id})")
            mydb.commit()
            mycursor.execute("select * from product")
            print(mycursor.fetchall())

    def on_close1(self):
        self.root.page1_open = False
        self.add_pr.destroy()
