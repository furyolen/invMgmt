from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
from tkinter import ttk
import matplotlib.pyplot as  plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd

#page imports
import supplier
import transactionhistory
import addProduct

#for transactions 
from datetime import datetime

######## SQL CONNECTION ###########
mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="nigesh",
        database = 'inventory')
mycursor = mydb.cursor()
mycursor.execute("USE inventory")

mycursor.execute("show tables")
tables = mycursor.fetchall()
formattedTables = []
for i in tables:
    formattedTables.append(i[0])
print(formattedTables)
actual_tables = ["product", "supplier", "transactions", "purchase_order"]
for i in actual_tables:
    if i not in formattedTables:
        match i:
            case "product":
                mycursor.execute("CREATE TABLE product (id INT AUTO_INCREMENT PRIMARY KEY, product_name VARCHAR(20), prod_tag int(5), prod_price int(10), prod_quantity int(30))")
            case "supplier":
                mycursor.execute("create table supplier(supplier_id int auto_increment, supplier_name varchar(30), phone int(10), primary key(supplier_id))")
                mycursor.execute("create table supplied_by(supplier_id int, product_id int, foreign key(supplier_id) references supplier(supplier_id), foreign key(product_id) references product(id))")
            case "transactions":
                mycursor.execute("create table transactions(transaction_id int auto_increment, product_id int, transaction_type varchar(20), quantity int, t_date date, primary key(transaction_id), foreign key(product_id) references product(id))")
            case "purchase_order":
                mycursor.execute("create table purchase_order(p_id int auto_increment, supplier_id int, p_date date, total decimal(8,2), status varchar(15), primary key(p_id), foreign key(supplier_id) references supplier(supplier_id))")                



######### MAIN PAGE ################

root = Tk()
root.config(bg='#032B44')
root.geometry('700x500')
root.title("Inventory Management System")
logo = ImageTk.PhotoImage(Image.open("billi.png").resize((175, 175)))
img = Label(image= logo, bg='#032B44')
img.place(relx = 0.22, rely =0.44, anchor= 'center')
name_ = Label(root, text = "InvenEase", font =("Aber Mono Bold", 19), bg='#032B44', fg='white')
name_.place(relx = 0.225, rely = 0.765, anchor = 'center')

font1 = ('Helvetica', 16, 'bold')
font2 = ("Helvetica", 13, 'bold')

root.page1_open = False
root.page2_open = False
root.page3_open = False
root.page3_open = False

def exitb():
    req = messagebox.askquestion(title= 'InvenEase', message= "are you sure you want to exit?")
    if req == 'yes':
        root.destroy()

pr_title = Label(root, text="Inventory Management system", font=font1, bg='#032B44', fg='white')
pr_title.place(relx=0.655, rely=0.05, anchor='center')
exitb = Button(root, text= "Exit", command= exitb, padx= 10, pady = 10, borderwidth= 5)
exitb.place(anchor='center', relx= 0.65, rely = 0.85)

## inventory page command ##
def open_inv_page():
    inv = InvPage(root)
    return inv

curr_inv = Button(root, text="Current inventory", font=font2, command=open_inv_page, padx=40, pady=10, borderwidth=5, bg='#032B44', fg='white')
curr_inv.place(relx=0.65, rely=0.23, anchor='center')

#add product page command 
def open_add_pr_page():
    inv = addProduct.AddPrPage(root)
    return inv

pr_page = Button(root, text="Add New Product", font=font2, command=open_add_pr_page, padx=40, pady=10, borderwidth=5, bg='#032B44', fg='white')
pr_page.place(relx=0.65, rely=0.39, anchor='center')

def open_add_supp():
    asp = supplier.AddSupplierPage(root)
    return asp

add_supp = Button(root, text="Add Supplier", font=font2, command= open_add_supp, padx=40, pady=10, borderwidth=5, bg='#032B44', fg='white')
add_supp.place(relx=0.65, rely=0.55, anchor='center')

def open_transac_hist():
    pap = transactionhistory.TransactionHistoryPage(root)
    return pap

pr_analy = Button(root, text="Product Search", font=font2, command= open_transac_hist, padx=40, pady=10, borderwidth=5, bg='#032B44', fg='white')
pr_analy.place(relx=0.65, rely=0.7, anchor='center')


######################### CURRENT INVENTORY PAGE #################
class InvPage:
    def __init__(self, root):
        self.root = root
        if not self.root.page2_open:
            self.root.page2_open = True

            # creating a new window 

            self.cur_inv = Toplevel(root)
            self.cur_inv.config(bg='#032B44')
            self.cur_inv.title("Current Inventory")
            self.cur_inv.geometry('500x500')
            self.cur_inv2 = Label(self.cur_inv, text="Current Inventory", bg='#032B44', fg='white', font=font1)
            self.cur_inv2.place(relx=0.5, rely=0.04, anchor='center')

            #only allowing one instance to open at a time
            self.cur_inv.protocol("WM_DELETE_WINDOW", self.on_close)

            #creating a frame for the pie chart
            self.cur_inv.frame = Frame(self.cur_inv, bg='#032B44')
            self.cur_inv.frame.place(relwidth = 1, relheight = 0.7, rely = 0.1)

            self.replotb = Button(self.cur_inv, text = "Plot Data", command= self.plot, bg='#032B44', fg='white')
            self.replotb.place(relx = 0.5, rely = 0.85, anchor= 'center')

    def plot(self):
        
        #getting the values from the SQL database and inserting them into lists
        mycursor.execute("SELECT product_name FROM product")
        pname = mycursor.fetchall()
        self.plist =[]
        for i in pname:
            self.plist.append(i[0])

        print(f"the list of product_names is {self.plist}")
        mycursor.execute("SELECT prod_quantity FROM product")
        pquan = mycursor.fetchall()
        self.pquan_list = []
        for n in pquan:
            self.pquan_list.append(n[0])


        #figure for the plot and its axes subplots has a default of 1:1 square grid
        fig, self.ax = plt.subplots()
        Canvas = FigureCanvasTkAgg(fig, master = self.cur_inv.frame)
        
        self.ax.clear()

        self.ax.pie(self.pquan_list, labels=self.plist, autopct="%.2f%%")
        self.ax.set_title('Current Inventory')
        Canvas.draw()
        Canvas.get_tk_widget().pack(fill= "x")
   

    def on_close(self):
        self.root.page2_open = False
        self.cur_inv.destroy()




query = "SELECT * FROM product"
mycursor.execute(query)
dat = mycursor.fetchall()
df = pd.DataFrame(dat, columns=['id', 'product_name', 'tag', 'price', 'quantity'])

ex_file = "something.csv"
df.to_csv(ex_file, index=False)
print(f"Data exported successfully ")

root.mainloop()