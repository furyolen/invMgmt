from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
from tkinter import ttk
import matplotlib.pyplot as  plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd



######## SQL CONNECTION ###########

mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database = 'inventory')
mycursor = mydb.cursor()
mycursor.execute("USE inventory")
# mycursor.execute("CREATE TABLE product (id INT AUTO_INCREMENT PRIMARY KEY, product_name VARCHAR(20), prod_tag int(5), prod_price int(10), prod_quantity int(30))")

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

def exitb():
    req = messagebox.askquestion(title= 'InvenEase', message= "are you sure you want to exit?")
    if req == 'yes':
        root.destroy()

pr_title = Label(root, text="Inventory Management system", font=font1, bg='#032B44', fg='white')
pr_title.place(relx=0.655, rely=0.05, anchor='center')
exitb = Button(root, text= "Exit", command= exitb, padx= 10, pady = 10, borderwidth= 5)
exitb.place(anchor='center', relx= 0.65, rely = 0.75)

## inventory page command ##
def open_inv_page():
    inv = InvPage(root)
    return inv

curr_inv = Button(root, text="Current inventory", font=font2, command=open_inv_page, padx=40, pady=10, borderwidth=5, bg='#032B44', fg='white')
curr_inv.place(relx=0.65, rely=0.23, anchor='center')

#add product page command 
def open_add_pr_page():
    inv = AddPrPage(root)
    return inv

pr_page = Button(root, text="Add New Product", font=font2, command=open_add_pr_page, padx=40, pady=10, borderwidth=5, bg='#032B44', fg='white')
pr_page.place(relx=0.65, rely=0.39, anchor='center')

def open_pr_analysis():
    pap = ProductSearchPage(root)
    return pap

pr_analy = Button(root, text="Product Search", font=font2, command= open_pr_analysis, padx=40, pady=10, borderwidth=5, bg='#032B44', fg='white')
pr_analy.place(relx=0.65, rely=0.555, anchor='center')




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



############### ADD PRODUCT PAGE #########################
class AddPrPage:
    def __init__(self, root):
        self.root = root
        if not self.root.page1_open:
            self.root.page1_open = True
            self.add_pr = Toplevel(root)
            self.add_pr.config(bg='#032B44')
            self.add_pr.title("Add Product")
            self.add_pr.geometry('500x500')
            self.add_pr2 = Label(self.add_pr, text="Add Product", font=font1, bg='#032B44', fg='white')
            self.add_pr2.place(relx=0.5, rely=0.08, anchor='center')

            self.add_pr.protocol("WM_DELETE_WINDOW", self.on_close1)

            # Labelling
            self.pr_name = Label(self.add_pr, text="product name", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')
            self.pr_tag = Label(self.add_pr, text="product tag", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')
            self.pr_quant =Label(self.add_pr, text="product quantity", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')
            self.pr_price =Label(self.add_pr, text="product price", font= ('Aber Mono', 10, 'bold'), bg='#032B44', fg='white')

            # Creating Entries
            self.pr_name1 = Entry(self.add_pr)
            self.pr_tag1 = Entry(self.add_pr)
            self.pr_quant1 = Entry(self.add_pr)
            self.pr_price1 = Entry(self.add_pr)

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
            self.submit_b.place(relx=0.5, rely=0.5, anchor='center')

            #customization
            self.pr_name1.config(width= 25)
            self.pr_quant1.config(width= 25)
            self.pr_price1.config(width= 25)
            self.pr_tag1.config(width= 25)

    # Checks if all the boxes have been filled
    def fill_check(self):
        entries = [self.pr_name1, self.pr_tag1, self.pr_quant1, self.pr_price1]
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
        mycursor.execute(f"select product_name from product")
        myresult = mycursor.fetchall()
        product_names = [item[0] for item in myresult]
        if pname in product_names:
            messagebox.showerror("Error", message="Product already exists")
            mycursor.execute(f"UPDATE product SET prod_quantity = {pquant} where product_name = '{pname}'")
            mydb.commit()
        else:
            mycursor.execute(f"INSERT INTO product (product_name, prod_tag, prod_price, prod_quantity) VALUES( '{pname}', '{int(ptag)}', '{int(pprice)}', '{int(pquant)}')")
            mydb.commit()
            mycursor.execute("SELECT * FROM product")
            print(mycursor.fetchall())

    def on_close1(self):
        self.root.page1_open = False
        self.add_pr.destroy()



############## PRODUCT ANALYSIS #########################
class ProductSearchPage:
    def __init__(self, root):
        self.root = root
        if not self.root.page3_open:
            self.root.page3_open = True
            self.pro_analysis = Toplevel(root)
            self.pro_analysis.config(bg='#032B44')
            self.pro_analysis.title("Product Search")
            self.pro_analysis.geometry('500x500')
            self.pro_analysis2 = Label(self.pro_analysis, text="Product Search", bg='#032B44', fg='white', font=font1)
            self.pro_analysis2.place(relx=0.5, rely=0.04, anchor='center')

            self.pro_analysis.protocol("WM_DELETE_WINDOW", self.on_close)

            #DROPDOWN MENU 
            clicked = StringVar()
            mycursor.execute("SELECT product_name FROM product")
            names = mycursor.fetchall()
            options = [i[0] for i in names]

            tree = ttk.Treeview(self.pro_analysis)
            tree["columns"] = ("column1", "column2", "column3", "column4")
            tree.heading("#0", text="id")
            tree.heading("column1", text="Name")
            tree.heading("column2", text="Tag")
            tree.heading("column3", text="Price")
            tree.heading("column4", text="Quantity")
            tree.column("#0", width=10)
            tree.column("column1", width=10)
            tree.column("column2", width=10)
            tree.column("column3", width=10)
            tree.column("column4", width=10)

            tree.pack(fill='x', expand= True)

            def get_pr():
                e = clicked.get()
                mycursor.execute(f"SELECT * FROM product WHERE product_name = '{e}'")
                pr = mycursor.fetchone()
                *values, pr1= pr
                print(pr1)
                if pr:
                    tree.delete(*tree.get_children())
                    tree.insert("", "end", text = [0], values=(pr[1], pr[2], pr[3], pr[4]))
                else:
                    messagebox.showerror(message= "Product not found")


            self.sub1 = Button(self.pro_analysis, text="Search", command=get_pr, bg='#032B44', fg='white')
            self.sub1.place(relx=0.8, rely=0.15, anchor='center')
            

            drop = OptionMenu(self.pro_analysis, clicked, *options)
            drop.config(width = 20, borderwidth= 5,height= 1)
            drop.place(relx = 0.5, rely = 0.15, anchor= 'center')


    def search_product(self):
        search_query = self.searchbar.get()
        print(search_query)
        
    def on_close(self):
        self.root.page3_open = False
        self.pro_analysis.destroy()

# Create a new Excel workbook
query = "SELECT * FROM product"
mycursor.execute(query)
dat = mycursor.fetchall()
df = pd.DataFrame(dat, columns=['id', 'product_name', 'tag', 'price', 'quantity'])

ex_file = "something.csv"
df.to_csv(ex_file, index=False)
print(f"Data exported successfully ")


root.mainloop()