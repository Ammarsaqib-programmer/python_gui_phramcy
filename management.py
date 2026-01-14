from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk
from tkinter import messagebox
from fpdf import FPDF
import subprocess
import sqlite3

# ================== DATABASE HELPERS ==================== #
DB_NAME = "pharmacy.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def initialize_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS pharma (
        Ref TEXT PRIMARY KEY,
        MedName TEXT
    )
    """)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS pharmacy (
        Ref_no TEXT PRIMARY KEY,
        cmpName TEXT,
        TypeMed TEXT,
        Issuedate TEXT,
        Expdate TEXT,
        Sideeffect TEXT,
        warning TEXT,
        dosage TEXT,
        Price TEXT,
        product TEXT,
        Uses TEXT,
        MedName TEXT,
        LotNo TEXT
    )
    """)
    conn.commit()
    conn.close()

# ================== PHARMACY MANAGEMENT SYSTEM ================== #
class PharmacyManagementSystem:
    def __init__(self, root):
        initialize_db()  # Initialize database & tables

        self.root = root
        self.root.title("Arain Pharmacy Management System")
        self.root.geometry("1920x1080+0+0")

        # ---------------- VARIABLES ----------------- #
        self.addmed_var = StringVar()
        self.refMed_var = StringVar()
        self.ref_var = StringVar()
        self.cmpName_var = StringVar()
        self.typeMed_var = StringVar()
        self.medName_var = StringVar()
        self.lot_var = StringVar()
        self.issuedate_var = StringVar()
        self.expdate_var = StringVar()
        self.uses_var = StringVar()
        self.sideEffect_var = StringVar()
        self.warning_var = StringVar()
        self.dosage_var = StringVar()
        self.price_var = StringVar()
        self.product_var = StringVar()
        self.search_var = StringVar()
        self.searchTxt_var = StringVar()

        # ---------------- TITLE ----------------- #
        lbltitle = Label(self.root, text="Arain \nPHARMACY MANAGEMENT SYSTEM",
                         bd=15, relief=RIDGE, bg='black', fg="gold",
                         font=("times new roman", 50, "bold"), padx=2, pady=4)
        lbltitle.pack(side=TOP, fill=X)

        # ---------------- DATA FRAME ----------------- #
        DataFrame = Frame(self.root, bd=15, relief=RIDGE, bg="lightgreen", padx=20)
        DataFrame.place(x=0, y=190, width=1540, height=400)

        DataFrameLeft = LabelFrame(DataFrame, bd=10, relief=RIDGE, padx=20, bg="lightgreen",
                                   text="Medicine Information", fg="darkgreen", font=("times new roman", 25, "bold"))
        DataFrameLeft.place(x=-10, y=5, width=850, height=350)

        DataFrameRight = LabelFrame(DataFrame, bd=10, relief=RIDGE, bg="lightgreen", padx=20,
                                    text="Medicine Add Department", fg="darkgreen", font=("times new roman", 25, "bold"))
        DataFrameRight.place(x=855, y=5, width=625, height=350)

        # ---------------- BUTTON FRAME ----------------- #
        ButtonFrame = Frame(self.root, bd=10, relief=RIDGE, bg="lightgreen", padx=20)
        ButtonFrame.place(x=0, y=520, width=1530, height=65)

        btnAddData = Button(ButtonFrame, command=self.add_data, text="Medicine Add",
                            font=("arial", 15, "bold"), width=13, bg="darkgreen", fg="white")
        btnAddData.place(x=-18, y=0)

        btnUpdateMed = Button(ButtonFrame, text="Update", command=self.Update,
                              font=("arial", 15, "bold"), bg="orange", fg="white")
        btnUpdateMed.place(x=155, y=0)

        btnDeleteMed = Button(ButtonFrame, text="Delete", command=self.delete,
                              font=("arial", 15, "bold"), padx=20, bg="red", fg="white")
        btnDeleteMed.place(x=250, y=0)

        btnRestMed = Button(ButtonFrame, text="Reset", command=self.reset,
                            font=("arial", 15, "bold"), bg="blue", fg="white")
        btnRestMed.place(x=375, y=0)

        btnPDFMed = Button(ButtonFrame, text="Invoice", font=("arial", 15, "bold"),
                           bg="green", fg="white", command=self.fun1)
        btnPDFMed.place(x=450, y=0)

        lblSearch = Label(ButtonFrame, font=("arial", 17, "bold"),
                          text="Search By", padx=2, pady=5, bg="black", fg="gold")
        lblSearch.place(x=635, y=0)

        btnRefreshMed = Button(ButtonFrame, text="Refresh", font=("arial", 15, "bold"),
                               command=self.refresh_page, bg="orangered", fg="white")
        btnRefreshMed.place(x=540, y=0)

        search_combo = ttk.Combobox(ButtonFrame, textvariable=self.search_var, width=10,
                                    font=("arial", 23, "bold"), state="readonly")
        search_combo["values"] = ["Ref_no", "MedName", "LotNo"]
        search_combo.current(0)
        search_combo.place(x=760, y=0)

        txtSearch = Entry(ButtonFrame, textvariable=self.searchTxt_var, bd=3, relief=RIDGE,
                          width=15, font=("times new roman", 23, "bold"))
        txtSearch.place(x=955, y=0)

        searchBtn = Button(ButtonFrame, text="Search", command=self.search_data,
                           font=("arial", 15, "bold"), padx=2, pady=2, width=12, bg="orchid", fg="white")
        searchBtn.place(x=1215, y=0)

        showAll = Button(ButtonFrame, text="Show All", command=self.fetch_data,
                         font=("arial", 15, "bold"), pady=2, width=8, bg="lime", fg="white")
        showAll.place(x=1380, y=0)

        # ---------------- LEFT DATAFRAME ----------------- #
        lblMedicineName = Label(DataFrameLeft, font=("arial", 12, "bold"),
                                bg="lightgreen", fg="red", text="Reference Number:", padx=2, pady=6)
        lblMedicineName.place(x=-10, y=-7)

        conn = get_connection()
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT Ref FROM pharma")
        row = my_cursor.fetchall()
        conn.close()

        ref_combo = ttk.Combobox(DataFrameLeft, textvariable=self.ref_var, width=27,
                                 font=("arial", 12, "bold"), state="readonly")
        ref_combo["values"] = [r[0] for r in row] if row else []
        if row: ref_combo.current(0)
        ref_combo.place(x=150, y=0)

        lblCmpName = Label(DataFrameLeft, font=("arial", 12, "bold"),
                           text="Company Name:", bg="lightgreen", fg="red", padx=2, pady=6)
        lblCmpName.place(x=-10, y=25)
        txtCmpName = Entry(DataFrameLeft, textvariable=self.cmpName_var, font=("arial", 13, "bold"),
                           bg="white", bd=2, relief=RIDGE, width=29)
        txtCmpName.place(x=150, y=30)

        lblTypeofMedicine = Label(DataFrameLeft, font=("arial", 12, "bold"),
                                  text="Type Of Medicine:", fg="red", bg="lightgreen", padx=2, pady=6)
        lblTypeofMedicine.place(x=-10, y=57)
        comTypeofMedicine = ttk.Combobox(DataFrameLeft, textvariable=self.typeMed_var,
                                        state="readonly", font=("arial", 12, "bold"), width=27)
        comTypeofMedicine['value'] = ("--SELECT--", "Tablet", "Syrup", "Liquid", "Capsules",
                                      "Topical Medicines", "Drops", "Inhales", "Injection", "Syringes")
        comTypeofMedicine.current(0)
        comTypeofMedicine.place(x=150, y=62)

        lblMedicineName = Label(DataFrameLeft, font=("arial", 12, "bold"),
                                text="Medicine Name:", fg="red", bg="lightgreen", padx=2, pady=6)
        lblMedicineName.place(x=-10, y=91)

        conn = get_connection()
        my_cursor = conn.cursor()
        my_cursor.execute("SELECT MedName FROM pharma")
        med = my_cursor.fetchall()
        conn.close()

        comMedicineName = ttk.Combobox(DataFrameLeft, textvariable=self.medName_var,
                                       state="readonly", font=("arial", 12, "bold"), width=27)
        comMedicineName['value'] = [m[0] for m in med] if med else []
        if med: comMedicineName.current(0)
        comMedicineName.place(x=150, y=95)

        # ---------------- MORE LEFT ENTRY ----------------- #
        # Issue Date, Expiry Date, LotNo, Uses, SideEffect, Precautions, Dosage, Price, Quantity
        entries = [
            ("Issue Date:", self.issuedate_var, 156),
            ("Expiry Date:", self.expdate_var, 190),
            ("Lot Number:", self.lot_var, 123),
            ("Uses:", self.uses_var, 219),
            ("Side-Effects:", self.sideEffect_var, 0, 535, 0),
            ("Precaution &\nWarnings:", self.warning_var, 25, 535, 35),
            ("Dosage:", self.dosage_var, 70, 535, 75),
            ("Price:", self.price_var, 100, 535, 110),
            ("Product \n Quantity:", self.product_var, 130, 535, 150)
        ]
        for entry in entries:
            text, var, y = entry[0], entry[1], entry[2]
            x_entry = entry[3] if len(entry) > 3 else 150
            y_entry = entry[4] if len(entry) > 4 else y + 4
            lbl = Label(DataFrameLeft, text=text, font=("arial", 12, "bold"), bg="lightgreen", fg="red")
            lbl.place(x=425 if x_entry != 150 else -10, y=y)
            txt = Entry(DataFrameLeft, textvariable=var, font=("arial", 13, "bold"), bg="white", bd=2, relief=RIDGE, width=29)
            txt.place(x=x_entry, y=y_entry)

        # ---------------- TABLE FRAME ----------------- #
        Table_frame = Frame(self.root, bd=15, relief=RIDGE)
        Table_frame.place(x=0, y=590, width=1535, height=245)

        scroll_x = ttk.Scrollbar(Table_frame, orient=HORIZONTAL)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y = ttk.Scrollbar(Table_frame, orient=VERTICAL)
        scroll_y.pack(side=RIGHT, fill=Y)

        self.medicine_table = ttk.Treeview(Table_frame,
                                           columns=("Reference No", "Company Name", "Type of Medicine", "Issue Date",
                                                    "Expiry Date", "Side Effect", "Precautions and Warnings",
                                                    "Dosage", "Price", "Product Quantity", "Uses", "Name", "Lot.No"),
                                           xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.config(command=self.medicine_table.xview)
        scroll_y.config(command=self.medicine_table.yview)

        for col in self.medicine_table["columns"]:
            self.medicine_table.heading(col, text=col)
            self.medicine_table.column(col, width=100)

        self.medicine_table["show"] = "headings"
        self.medicine_table.pack(fill=BOTH, expand=1)
        self.medicine_table.bind("<ButtonRelease-1>", self.get_cursor)
        self.fetch_data()

    # ================== SIDE TABLE METHODS ================== #
    def AddMed(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT OR REPLACE INTO pharma (Ref, MedName) VALUES (?, ?)",
                    (self.refMed_var.get(), self.addmed_var.get()))
        conn.commit()
        conn.close()
        self.fetch_dataMed()
        messagebox.showinfo("Success", "Medicine has been Added!")

    def fetch_dataMed(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM pharma")
        rows = cur.fetchall()
        self.medicine_stable.delete(*self.medicine_stable.get_children())
        for row in rows:
            self.medicine_stable.insert("", END, values=row)
        conn.close()

    def Medget_cursor(self, event=""):
        cursor_row = self.medicine_stable.focus()
        content = self.medicine_stable.item(cursor_row)
        row = content["values"]
        self.refMed_var.set(row[0])
        self.addmed_var.set(row[1])

    def UpdateMed(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("UPDATE pharma SET MedName=? WHERE Ref=?",
                    (self.addmed_var.get(), self.refMed_var.get()))
        conn.commit()
        conn.close()
        self.fetch_dataMed()
        messagebox.showinfo("Success", "Medicine Updated")

    def DeleteMed(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM pharma WHERE Ref=?", (self.refMed_var.get(),))
        conn.commit()
        conn.close()
        self.fetch_dataMed()

    def ClearMed(self):
        self.refMed_var.set("")
        self.addmed_var.set("")

    # ================== MAIN TABLE METHODS ================== #
    def add_data(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT OR REPLACE INTO pharmacy VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            self.ref_var.get(),
            self.cmpName_var.get(),
            self.typeMed_var.get(),
            self.issuedate_var.get(),
            self.expdate_var.get(),
            self.sideEffect_var.get(),
            self.warning_var.get(),
            self.dosage_var.get(),
            self.price_var.get(),
            self.product_var.get(),
            self.uses_var.get(),
            self.medName_var.get(),
            self.lot_var.get()
        ))
        conn.commit()
        conn.close()
        self.fetch_data()
        messagebox.showinfo("Success", "Data Inserted")

    def fetch_data(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM pharmacy")
        rows = cur.fetchall()
        self.medicine_table.delete(*self.medicine_table.get_children())
        for row in rows:
            self.medicine_table.insert("", END, values=row)
        conn.close()

    def get_cursor(self, event=""):
        cursor_row = self.medicine_table.focus()
        content = self.medicine_table.item(cursor_row)
        row = content["values"]
        self.ref_var.set(row[0])
        self.cmpName_var.set(row[1])
        self.typeMed_var.set(row[2])
        self.issuedate_var.set(row[3])
        self.expdate_var.set(row[4])
        self.sideEffect_var.set(row[5])
        self.warning_var.set(row[6])
        self.dosage_var.set(row[7])
        self.price_var.set(row[8])
        self.product_var.set(row[9])
        self.uses_var.set(row[10])
        self.medName_var.set(row[11])
        self.lot_var.set(row[12])

    def Update(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            UPDATE pharmacy SET
                cmpName=?, TypeMed=?, Issuedate=?, Expdate=?, Sideeffect=?,
                warning=?, dosage=?, Price=?, product=?, Uses=?, MedName=?, LotNo=?
            WHERE Ref_no=?
        """, (
            self.cmpName_var.get(),
            self.typeMed_var.get(),
            self.issuedate_var.get(),
            self.expdate_var.get(),
            self.sideEffect_var.get(),
            self.warning_var.get(),
            self.dosage_var.get(),
            self.price_var.get(),
            self.product_var.get(),
            self.uses_var.get(),
            self.medName_var.get(),
            self.lot_var.get(),
            self.ref_var.get()
        ))
        conn.commit()
        conn.close()
        self.fetch_data()
        messagebox.showinfo("Updated", "Record Updated")

    def delete(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM pharmacy WHERE Ref_no=?", (self.ref_var.get(),))
        conn.commit()
        conn.close()
        self.fetch_data()

    def reset(self):
        self.ref_var.set("")
        self.cmpName_var.set("")
        self.typeMed_var.set("")
        self.issuedate_var.set("")
        self.expdate_var.set("")
        self.sideEffect_var.set("")
        self.warning_var.set("")
        self.dosage_var.set("")
        self.price_var.set("")
        self.product_var.set("")
        self.uses_var.set("")
        self.medName_var.set("")
        self.lot_var.set("")

    def search_data(self):
        conn = get_connection()
        cur = conn.cursor()
        query = f"SELECT * FROM pharmacy WHERE {self.search_var.get()} LIKE ?"
        cur.execute(query, ('%' + self.searchTxt_var.get() + '%',))
        rows = cur.fetchall()
        self.medicine_table.delete(*self.medicine_table.get_children())
        for row in rows:
            self.medicine_table.insert("", END, values=row)
        conn.close()

    def refresh_page(self):
        self.root.destroy()
        new_root = Tk()
        new_obj = PharmacyManagementSystem(new_root)
        new_root.mainloop()

    def fun1(self):
        subprocess.Popen(["python", r"invoice.py"])


if __name__ == "__main__":
    root = Tk()
    obj = PharmacyManagementSystem(root)
    root.mainloop()
