import sqlite3

DB_NAME = "pharmacy.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def initialize_db():
    conn = get_connection()
    cur = conn.cursor()

    # pharma table for medicine reference
    cur.execute("""
    CREATE TABLE IF NOT EXISTS pharma (
        Ref TEXT PRIMARY KEY,
        MedName TEXT
    )
    """)

    # main pharmacy table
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
        Price REAL,
        product INTEGER,
        Uses TEXT,
        MedName TEXT,
        LotNo TEXT
    )
    """)

    conn.commit()
    conn.close()

def add_medicine(ref_no, med_name, company, med_type, issue_date, exp_date,
                 side_effect, warning, dosage, price, product_qty, uses, lot_no):
    conn = get_connection()
    cur = conn.cursor()
    try:
        # Add to pharma table
        cur.execute("INSERT OR IGNORE INTO pharma (Ref, MedName) VALUES (?, ?)",
                    (ref_no, med_name))
        # Add to pharmacy table
        cur.execute("""
        INSERT OR IGNORE INTO pharmacy 
        (Ref_no, cmpName, TypeMed, Issuedate, Expdate, Sideeffect, warning, 
         dosage, Price, product, Uses, MedName, LotNo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (ref_no, company, med_type, issue_date, exp_date,
              side_effect, warning, dosage, price, product_qty, uses, med_name, lot_no))
        conn.commit()
        print(f"Medicine {med_name} added successfully!")
    except sqlite3.IntegrityError as e:
        print(f"Error adding {med_name}: {str(e)}")
    finally:
        conn.close()


# -----------------------------
# Initialize DB
# -----------------------------
initialize_db()

# -----------------------------
# Add multiple common Pakistani medicines
# -----------------------------
medicines = [
    ("REF001", "Paracetamol", "Getz Pharma", "Tablet", "2026-01-14", "2028-01-14", "Nausea", "Take after meals", "500mg", 10.5, 100, "Fever, Pain", "LOT123"),
    ("REF002", "Amoxicillin", "Sami Pharmaceuticals", "Capsules", "2026-01-14", "2027-01-14", "Diarrhea", "Complete full course", "250mg", 20, 50, "Bacterial Infections", "LOT124"),
    ("REF003", "Ibuprofen", "Hilton Pharma", "Tablet", "2026-01-14", "2028-01-14", "Stomach Pain", "Take with water", "400mg", 15, 75, "Pain, Inflammation", "LOT125"),
    ("REF004", "Cetirizine", "GlaxoSmithKline", "Tablet", "2026-01-14", "2028-01-14", "Drowsiness", "Avoid driving", "10mg", 12, 60, "Allergy", "LOT126"),
    ("REF005", "Azithromycin", "Martin Dow", "Tablet", "2026-01-14", "2027-01-14", "Diarrhea, Nausea", "Take with food", "500mg", 25, 40, "Bacterial Infections", "LOT127"),
    ("REF006", "Omeprazole", "Sami Pharmaceuticals", "Capsules", "2026-01-14", "2028-01-14", "Headache", "Take before meal", "20mg", 18, 70, "Acid Reflux", "LOT128"),
    ("REF007", "Metformin", "Getz Pharma", "Tablet", "2026-01-14", "2028-01-14", "Nausea, Vomiting", "Take with meals", "500mg", 22, 120, "Diabetes", "LOT129"),
    ("REF008", "Diclofenac", "Hilton Pharma", "Tablet", "2026-01-14", "2027-01-14", "Stomach Pain", "Take with food", "50mg", 14, 80, "Pain, Inflammation", "LOT130"),
    ("REF009", "Levocetirizine", "GlaxoSmithKline", "Tablet", "2026-01-14", "2028-01-14", "Drowsiness", "Avoid alcohol", "5mg", 16, 90, "Allergy", "LOT131"),
    ("REF010", "Cefixime", "Sami Pharmaceuticals", "Capsules", "2026-01-14", "2027-01-14", "Diarrhea", "Take after meals", "200mg", 30, 50, "Bacterial Infections", "LOT132")
]

for med in medicines:
    add_medicine(*med)
