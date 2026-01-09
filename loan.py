from tkinter import *
from tkinter import ttk, messagebox
import pymysql

class cus1:
    def __init__(self, root):
        self.root = root
        self.root.title("Loan Management System")
        self.root.geometry('1350x720+0+0')

        # ===== Title =====
        title = Label(
            self.root,
            text="Loan Management System",
            font=("times new roman", 38, "bold"),
            bg="yellow", fg="red"
        )
        title.pack(side=TOP, fill=X)

        # ===== Variables =====
        self.loanId = StringVar()
        self.name = StringVar()
        self.mob = StringVar()
        self.aadhar = StringVar()
        self.add = StringVar()
        self.pin = StringVar()
        self.amount = StringVar()
        self.mpay = StringVar()
        self.tpay = StringVar()
        self.rate = StringVar()
        self.year = StringVar()

        # ===== Form Frame =====
        detail_frame = Frame(self.root, bd=4, relief=RIDGE, bg="lightblue")
        detail_frame.place(x=10, y=100, width=430, height=620)

        labels = [
            ("Loan Id", self.loanId),
            ("Full Name", self.name),
            ("Mobile No.", self.mob),
            ("Aadhar No.", self.aadhar),
            ("Address", self.add),
            ("Pin Code", self.pin),
            ("Amount of loan", self.amount),
            ("Number of years", self.year),
            ("Interest Rate", self.rate),
            ("Monthly Payment", self.mpay),
            ("Total Payment", self.tpay)
        ]

        for i, (txt, var) in enumerate(labels):
            Label(detail_frame, text=txt, font=("times new roman", 14, "bold")).grid(
                row=i, column=0, padx=10, pady=5, sticky="w")
            Entry(detail_frame, textvariable=var, font=("times new roman", 14)).grid(
                row=i, column=1, padx=10, pady=5)

        # ===== Table Frame =====
        table_frame = Frame(self.root, bd=4, relief=RIDGE)
        table_frame.place(x=455, y=80, width=860, height=500)

        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        self.employee_table = ttk.Treeview(
            table_frame,
            columns=('loan_id','name','mob','aadhar','address','pin','amount','year','rate','m_payment','t_payment'),
            yscrollcommand=scroll_y.set,
            show='headings'
        )
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.employee_table.yview)

        headings = [
            ("loan_id","Loan Id"),
            ("name","Name"),
            ("mob","Mobile"),
            ("aadhar","Aadhar"),
            ("address","Address"),
            ("pin","Pin Code"),
            ("amount","Amount"),
            ("year","Years"),
            ("rate","Rate"),
            ("m_payment","Monthly Payment"),
            ("t_payment","Total Payment")
        ]
        for col, head in headings:
            self.employee_table.heading(col, text=head)
            self.employee_table.column(col, width=120)

        self.employee_table.pack(fill=BOTH, expand=1)
        self.employee_table.bind("<ButtonRelease-1>", self.get_cursor)

        # ===== Buttons =====
        btn_frame = Frame(self.root, bd=4, relief=RIDGE)
        btn_frame.place(x=455, y=610, width=860, height=80)

        Button(btn_frame, text="Add Record", width=15, command=self.addrecord).grid(row=0, column=0, padx=5)
        Button(btn_frame, text="Update", width=15, command=self.updaterecord).grid(row=0, column=1, padx=5)
        Button(btn_frame, text="Delete", width=15, command=self.deleterecord).grid(row=0, column=2, padx=5)
        Button(btn_frame, text="Reset", width=15, command=self.resetdata).grid(row=0, column=3, padx=5)
        Button(btn_frame, text="Exit", width=15, command=root.quit).grid(row=0, column=4, padx=5)

        self.fetch()

    # ===== Add Record =====
    def addrecord(self):
        if self.loanId.get() == "":
            messagebox.showerror("Error", "Loan ID is required")
            return

        try:
            amt = float(self.amount.get())
            yrs = float(self.year.get())
            r = float(self.rate.get())
            total = amt + (amt * r * yrs)/100
            monthly = total / (yrs * 12)
            self.mpay.set(f"{monthly:.2f}")
            self.tpay.set(f"{total:.2f}")
        except:
            messagebox.showerror("Error", "Invalid number for amount/year/rate")
            return

        try:
            conn = pymysql.connect(host="localhost", user="root", password="Dcj@2927", database="cus1")
            cur = conn.cursor()
            cur.execute("SELECT Loan_id FROM loan WHERE Loan_id=%s", (self.loanId.get(),))
            if cur.fetchone():
                messagebox.showerror("Error", "Loan ID already exists")
                conn.close()
                return

            cur.execute("""
                INSERT INTO loan
                (Loan_id, Name, Mobile_Number, Aadhar_Number, Address, Pin_Code, Amount, Year, Rate, Monthly_Payment, Total_Payment)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (
                self.loanId.get(), self.name.get(), self.mob.get(), self.aadhar.get(),
                self.add.get(), self.pin.get(), self.amount.get(), self.year.get(),
                self.rate.get(), self.mpay.get(), self.tpay.get()
            ))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Record added")
            self.fetch()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    # ===== Fetch Records =====
    def fetch(self):
        for item in self.employee_table.get_children():
            self.employee_table.delete(item)
        try:
            conn = pymysql.connect(host="localhost", user="root", password="Dcj@2927", database="cus1")
            cur = conn.cursor()
            cur.execute("""
                SELECT Loan_id, Name, Mobile_Number, Aadhar_Number, Address, Pin_Code, Amount, Year, Rate, Monthly_Payment, Total_Payment 
                FROM loan
            """)
            rows = cur.fetchall()
            for row in rows:
                self.employee_table.insert("", END, values=row)
            conn.close()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    # ===== Fill form on row select =====
    def get_cursor(self, event):
        selected = self.employee_table.focus()
        data = self.employee_table.item(selected, "values")
        if data:
            self.loanId.set(data[0])
            self.name.set(data[1])
            self.mob.set(data[2])
            self.aadhar.set(data[3])
            self.add.set(data[4])
            self.pin.set(data[5])
            self.amount.set(data[6])
            self.year.set(data[7])
            self.rate.set(data[8])
            self.mpay.set(data[9])
            self.tpay.set(data[10])

    # ===== Update Record =====
    def updaterecord(self):
        try:
            conn = pymysql.connect(host="localhost", user="root", password="Dcj@2927", database="cus1")
            cur = conn.cursor()
            cur.execute("""
                UPDATE loan SET
                Name=%s, Mobile_Number=%s, Aadhar_Number=%s, Address=%s, Pin_Code=%s,
                Amount=%s, Year=%s, Rate=%s, Monthly_Payment=%s, Total_Payment=%s
                WHERE Loan_id=%s
            """, (
                self.name.get(), self.mob.get(), self.aadhar.get(), self.add.get(), self.pin.get(),
                self.amount.get(), self.year.get(), self.rate.get(), self.mpay.get(), self.tpay.get(),
                self.loanId.get()
            ))
            conn.commit()
            conn.close()
            self.fetch()
            messagebox.showinfo("Success", "Record updated")
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    # ===== Delete Record =====
    def deleterecord(self):
        try:
            conn = pymysql.connect(host="localhost", user="root", password="Dcj@2927", database="cus1")
            cur = conn.cursor()
            cur.execute("DELETE FROM loan WHERE Loan_id=%s", (self.loanId.get(),))
            conn.commit()
            conn.close()
            self.fetch()
            messagebox.showinfo("Deleted", "Record removed")
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    # ===== Reset Form =====
    def resetdata(self):
        self.loanId.set("")
        self.name.set("")
        self.mob.set("")
        self.aadhar.set("")
        self.add.set("")
        self.pin.set("")
        self.amount.set("")
        self.mpay.set("")
        self.tpay.set("")
        self.rate.set("")
        self.year.set("")

# ===== Main =====
root = Tk()
obj = cus1(root)
root.mainloop()
