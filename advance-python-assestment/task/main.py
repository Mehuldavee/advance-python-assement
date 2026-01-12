import tkinter as tk
from tkinter import messagebox
import sqlite3
import database
from billing import calculate, save_invoice
from reports import search

database.create_tables()

def add_customer():
    name = cname.get()
    phone = cphone.get()
    conn = sqlite3.connect("repairmate.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO customers(name,phone) VALUES(?,?)",(name,phone))
    conn.commit()
    conn.close()
    messagebox.showinfo("Success","Customer Added")

def add_device():
    cid = custid.get()
    model = dmodel.get()
    issue = dissue.get()
    tech = dtech.get()
    conn = sqlite3.connect("repairmate.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO devices(customer_id,model,issue,technician,status) VALUES(?,?,?,?,?)",
                (cid,model,issue,tech,"Pending"))
    conn.commit()
    conn.close()
    messagebox.showinfo("Success","Device Added")

def make_bill():
    try:
        parts = float(parts_entry.get())
        service = float(service_entry.get())
        name = bill_name.get()
        total = calculate(parts,service)
        save_invoice(name,total)
        messagebox.showinfo("Bill",f"Total Amount = ₹{total}")
    except Exception as e:
        messagebox.showerror("Error",str(e))

def regex_search():
    p = pattern.get()
    result = search(p)
    text.delete("1.0",tk.END)
    for r in result:
        text.insert(tk.END,str(r)+"\n")

root = tk.Tk()
root.title("RepairMate")

tk.Label(root,text="Customer Name").grid(row=0,column=0)
cname = tk.Entry(root)
cname.grid(row=0,column=1)

tk.Label(root,text="Phone").grid(row=1,column=0)
cphone = tk.Entry(root)
cphone.grid(row=1,column=1)

tk.Button(root,text="Add Customer",command=add_customer).grid(row=2,column=1)

tk.Label(root,text="Customer ID").grid(row=3,column=0)
custid = tk.Entry(root)
custid.grid(row=3,column=1)

tk.Label(root,text="Device Model").grid(row=4,column=0)
dmodel = tk.Entry(root)
dmodel.grid(row=4,column=1)

tk.Label(root,text="Issue").grid(row=5,column=0)
dissue = tk.Entry(root)
dissue.grid(row=5,column=1)

tk.Label(root,text="Technician").grid(row=6,column=0)
dtech = tk.Entry(root)
dtech.grid(row=6,column=1)

tk.Button(root,text="Add Device",command=add_device).grid(row=7,column=1)

tk.Label(root,text="Parts Cost").grid(row=8,column=0)
parts_entry = tk.Entry(root)
parts_entry.grid(row=8,column=1)

tk.Label(root,text="Service Charge").grid(row=9,column=0)
service_entry = tk.Entry(root)
service_entry.grid(row=9,column=1)

tk.Label(root,text="Customer Name").grid(row=10,column=0)
bill_name = tk.Entry(root)
bill_name.grid(row=10,column=1)

tk.Button(root,text="Generate Bill",command=make_bill).grid(row=11,column=1)

tk.Label(root,text="Regex Pattern").grid(row=12,column=0)
pattern = tk.Entry(root)
pattern.grid(row=12,column=1)

tk.Button(root,text="Search",command=regex_search).grid(row=13,column=1)

text = tk.Text(root,height=10,width=50)
text.grid(row=14,column=0,columnspan=2)

root.mainloop()
import tkinter as tk
from tkinter import messagebox
import sqlite3
import database
from billing import calculate, save_invoice
from reports import search

database.create_tables()

def add_customer():
    name = cname.get()
    phone = cphone.get()
    conn = sqlite3.connect("repairmate.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO customers(name,phone) VALUES(?,?)",(name,phone))
    conn.commit()
    conn.close()
    messagebox.showinfo("Success","Customer Added")

def add_device():
    cid = custid.get()
    model = dmodel.get()
    issue = dissue.get()
    tech = dtech.get()
    conn = sqlite3.connect("repairmate.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO devices(customer_id,model,issue,technician,status) VALUES(?,?,?,?,?)",
                (cid,model,issue,tech,"Pending"))
    conn.commit()
    conn.close()
    messagebox.showinfo("Success","Device Added")

def make_bill():
    try:
        parts = float(parts_entry.get())
        service = float(service_entry.get())
        name = bill_name.get()
        total = calculate(parts,service)
        save_invoice(name,total)
        messagebox.showinfo("Bill",f"Total Amount = ₹{total}")
    except Exception as e:
        messagebox.showerror("Error",str(e))

def regex_search():
    p = pattern.get()
    result = search(p)
    text.delete("1.0",tk.END)
    for r in result:
        text.insert(tk.END,str(r)+"\n")

root = tk.Tk()
root.title("RepairMate")

tk.Label(root,text="Customer Name").grid(row=0,column=0)
cname = tk.Entry(root)
cname.grid(row=0,column=1)

tk.Label(root,text="Phone").grid(row=1,column=0)
cphone = tk.Entry(root)
cphone.grid(row=1,column=1)

tk.Button(root,text="Add Customer",command=add_customer).grid(row=2,column=1)

tk.Label(root,text="Customer ID").grid(row=3,column=0)
custid = tk.Entry(root)
custid.grid(row=3,column=1)

tk.Label(root,text="Device Model").grid(row=4,column=0)
dmodel = tk.Entry(root)
dmodel.grid(row=4,column=1)

tk.Label(root,text="Issue").grid(row=5,column=0)
dissue = tk.Entry(root)
dissue.grid(row=5,column=1)

tk.Label(root,text="Technician").grid(row=6,column=0)
dtech = tk.Entry(root)
dtech.grid(row=6,column=1)

tk.Button(root,text="Add Device",command=add_device).grid(row=7,column=1)

tk.Label(root,text="Parts Cost").grid(row=8,column=0)
parts_entry = tk.Entry(root)
parts_entry.grid(row=8,column=1)

tk.Label(root,text="Service Charge").grid(row=9,column=0)
service_entry = tk.Entry(root)
service_entry.grid(row=9,column=1)

tk.Label(root,text="Customer Name").grid(row=10,column=0)
bill_name = tk.Entry(root)
bill_name.grid(row=10,column=1)

tk.Button(root,text="Generate Bill",command=make_bill).grid(row=11,column=1)

tk.Label(root,text="Regex Pattern").grid(row=12,column=0)
pattern = tk.Entry(root)
pattern.grid(row=12,column=1)

tk.Button(root,text="Search",command=regex_search).grid(row=13,column=1)

text = tk.Text(root,height=10,width=50)
text.grid(row=14,column=0,columnspan=2)

root.mainloop()
