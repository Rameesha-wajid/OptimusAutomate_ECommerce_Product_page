# aidflow_system.py
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import oracledb
from datetime import datetime
import re

# Database connection using oracledb
class DatabaseConnection:
    def __init__(self):
        self.connection = None
        self.cursor = None
        
    def connect(self, username, password):
        try:
            # Connect to Oracle Database using oracledb
            # Update these parameters with your Oracle connection details
            self.connection = oracledb.connect(
                user=ngo1,
                password=Password123,
                dsn="localhost:1521/ORCLPDB"  # Format: host:port/service_name
            )
            self.cursor = self.connection.cursor()
            return True
        except oracledb.Error as e:
            error_obj, = e.args
            messagebox.showerror("Connection Error", f"Failed to connect: {error_obj.message}")
            return False
    
    def disconnect(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()


# Login Window
class LoginWindow:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("AidFlow - Login")
        self.window.geometry("500x450")
        self.window.configure(bg='#2c3e50')
        self.db = DatabaseConnection()
        
        # Center the window
        self.window.eval('tk::PlaceWindow . center')
        
        # Main frame
        main_frame = tk.Frame(self.window, bg='#2c3e50')
        main_frame.pack(expand=True, fill='both')
        
        # Logo/Title
        title_label = tk.Label(main_frame, text="AidFlow", 
                               font=('Arial', 36, 'bold'),
                               fg='#ecf0f1', bg='#2c3e50')
        title_label.pack(pady=30)
        
        subtitle_label = tk.Label(main_frame, text="NGO Donation & Aid Distribution System",
                                  font=('Arial', 11), fg='#bdc3c7', bg='#2c3e50')
        subtitle_label.pack(pady=(0, 30))
        
        # Login frame
        login_frame = tk.Frame(main_frame, bg='#34495e', relief='raised', bd=2)
        login_frame.pack(pady=20, padx=40, fill='x')
        
        # Username
        tk.Label(login_frame, text="Email / CNIC", font=('Arial', 12),
                fg='#ecf0f1', bg='#34495e').grid(row=0, column=0, pady=10, padx=20, sticky='w')
        self.username_entry = tk.Entry(login_frame, font=('Arial', 12), width=25)
        self.username_entry.grid(row=0, column=1, pady=10, padx=20)
        
        # Password
        tk.Label(login_frame, text="Database Password", font=('Arial', 12),
                fg='#ecf0f1', bg='#34495e').grid(row=1, column=0, pady=10, padx=20, sticky='w')
        self.password_entry = tk.Entry(login_frame, font=('Arial', 12), width=25, show="*")
        self.password_entry.grid(row=1, column=1, pady=10, padx=20)
        
        # Role selection
        tk.Label(login_frame, text="Login As", font=('Arial', 12),
                fg='#ecf0f1', bg='#34495e').grid(row=2, column=0, pady=10, padx=20, sticky='w')
        self.role_var = tk.StringVar(value="Staff")
        role_combo = ttk.Combobox(login_frame, textvariable=self.role_var, 
                                   values=["Staff", "Donor", "Beneficiary"],
                                   state="readonly", width=22)
        role_combo.grid(row=2, column=1, pady=10, padx=20)
        
        # Info label
        info_label = tk.Label(login_frame, text="Note: Use your database credentials",
                              font=('Arial', 8), fg='#e74c3c', bg='#34495e')
        info_label.grid(row=3, column=0, columnspan=2, pady=5)
        
        # Login button
        login_btn = tk.Button(login_frame, text="Login", font=('Arial', 12, 'bold'),
                              bg='#27ae60', fg='white', command=self.login,
                              width=15, height=1)
        login_btn.grid(row=4, column=0, columnspan=2, pady=20)
        
        self.window.mainloop()
    
    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        role = self.role_var.get()
        
        if not username or not password:
            messagebox.showwarning("Warning", "Please enter username and password")
            return
        
        if self.db.connect(username, password):
            messagebox.showinfo("Success", "Login Successful!")
            self.window.destroy()
            
            if role == "Staff":
                StaffDashboard(self.db, username)
            elif role == "Donor":
                DonorDashboard(self.db, username)
            elif role == "Beneficiary":
                BeneficiaryDashboard(self.db, username)


# Staff Dashboard
class StaffDashboard:
    def __init__(self, db, username):
        self.db = db
        self.username = username
        self.window = tk.Tk()
        self.window.title("AidFlow - Staff Dashboard")
        self.window.geometry("1400x800")
        self.window.configure(bg='#ecf0f1')
        
        # Get staff details
        self.get_staff_details()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.window)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_beneficiary_tab()
        self.create_distribution_tab()
        self.create_donations_tab()
        self.create_campaigns_tab()
        self.create_verification_tab()
        self.create_reports_tab()
        
        self.window.mainloop()
    
    def get_staff_details(self):
        try:
            self.db.cursor.execute("""
                SELECT s.User_ID, s.Full_Name, sr.Role_Name, n.Name as NGO_Name
                FROM STAFF s
                JOIN STAFF_ROLE sr ON s.Role_ID = sr.Role_ID
                JOIN NGO n ON s.NGO_ID = n.NGO_ID
                WHERE s.Email = :email
            """, email=self.username)
            result = self.db.cursor.fetchone()
            if result:
                self.staff_id = result[0]
                self.staff_name = result[1]
                self.role = result[2]
                self.ngo_name = result[3]
        except oracledb.Error as e:
            print(f"Error: {e}")
    
    def create_dashboard_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Dashboard")
        
        # Welcome message
        welcome_frame = tk.Frame(tab, bg='#2c3e50')
        welcome_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(welcome_frame, text=f"Welcome, {self.staff_name}!",
                font=('Arial', 20, 'bold'), fg='white', bg='#2c3e50').pack(pady=10)
        tk.Label(welcome_frame, text=f"Role: {self.role} | NGO: {self.ngo_name}",
                font=('Arial', 12), fg='#ecf0f1', bg='#2c3e50').pack()
        
        # Stats frame
        stats_frame = tk.Frame(tab, bg='#ecf0f1')
        stats_frame.pack(fill='x', padx=20, pady=20)
        
        # Get statistics
        self.db.cursor.execute("""
            SELECT COUNT(*) FROM BENEFICIARY WHERE NGO_ID = 
            (SELECT NGO_ID FROM STAFF WHERE User_ID = :staff_id)
        """, staff_id=self.staff_id)
        beneficiary_count = self.db.cursor.fetchone()[0]
        
        self.db.cursor.execute("""
            SELECT COUNT(*) FROM DISTRIBUTION d
            JOIN CAMPAIGN c ON d.Campaign_ID = c.Campaign_ID
            WHERE c.NGO_ID = (SELECT NGO_ID FROM STAFF WHERE User_ID = :staff_id)
        """, staff_id=self.staff_id)
        distribution_count = self.db.cursor.fetchone()[0]
        
        self.db.cursor.execute("""
            SELECT NVL(SUM(d.Total_Amount), 0) FROM DONATION d
            JOIN DONATION_DETAIL dd ON d.Donation_ID = dd.Donation_ID
            JOIN CAMPAIGN c ON dd.Campaign_ID = c.Campaign_ID
            WHERE c.NGO_ID = (SELECT NGO_ID FROM STAFF WHERE User_ID = :staff_id)
        """, staff_id=self.staff_id)
        total_donations = self.db.cursor.fetchone()[0]
        
        # Display stats
        stats = [
            ("Total Beneficiaries", beneficiary_count),
            ("Total Distributions", distribution_count),
            ("Total Donations Received", f"Rs. {total_donations:,.2f}")
        ]
        
        for i, (label, value) in enumerate(stats):
            frame = tk.Frame(stats_frame, bg='white', relief='raised', bd=1)
            frame.grid(row=0, column=i, padx=20, pady=10, ipadx=30, ipady=20)
            tk.Label(frame, text=label, font=('Arial', 12), bg='white').pack()
            tk.Label(frame, text=str(value), font=('Arial', 24, 'bold'), 
                    fg='#27ae60', bg='white').pack()
    
    def create_beneficiary_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Beneficiary Management")
        
        # Form frame
        form_frame = tk.LabelFrame(tab, text="Register New Beneficiary", 
                                   font=('Arial', 12, 'bold'))
        form_frame.pack(fill='x', padx=20, pady=10)
        
        # Form fields
        fields = [
            ("Full Name:", "entry_name"),
            ("CNIC (XXXXX-XXXXXXX-X):", "entry_cnic"),
            ("Family Size:", "entry_family"),
            ("Address:", "entry_address"),
            ("Phone:", "entry_phone"),
            ("Bank Account:", "entry_bank"),
            ("Priority Score (0-100):", "entry_priority")
        ]
        
        self.bene_entries = {}
        
        for i, (label, key) in enumerate(fields):
            tk.Label(form_frame, text=label, font=('Arial', 10)).grid(row=i, column=0, 
                                                                       sticky='e', padx=10, pady=5)
            entry = tk.Entry(form_frame, width=30)
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.bene_entries[key] = entry
        
        # Category dropdown
        tk.Label(form_frame, text="Need Category:", font=('Arial', 10)).grid(row=7, column=0, 
                                                                              sticky='e', padx=10, pady=5)
        self.category_var = tk.StringVar()
        category_combo = ttk.Combobox(form_frame, textvariable=self.category_var, width=27)
        self.db.cursor.execute("SELECT Category_ID, Category_Name FROM NEED_CATEGORY")
        categories = self.db.cursor.fetchall()
        category_combo['values'] = [f"{cat[0]} - {cat[1]}" for cat in categories]
        category_combo.grid(row=7, column=1, padx=10, pady=5)
        
        # City dropdown
        tk.Label(form_frame, text="City:", font=('Arial', 10)).grid(row=8, column=0, 
                                                                     sticky='e', padx=10, pady=5)
        self.city_var = tk.StringVar()
        city_combo = ttk.Combobox(form_frame, textvariable=self.city_var, width=27)
        self.db.cursor.execute("""
            SELECT City_ID, City_Name, Province_Name 
            FROM CITY c JOIN PROVINCE p ON c.Province_ID = p.Province_ID
        """)
        cities = self.db.cursor.fetchall()
        city_combo['values'] = [f"{city[0]} - {city[1]}, {city[2]}" for city in cities]
        city_combo.grid(row=8, column=1, padx=10, pady=5)
        
        # Register button
        register_btn = tk.Button(form_frame, text="Register Beneficiary", 
                                 bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                                 command=self.register_beneficiary)
        register_btn.grid(row=9, column=0, columnspan=2, pady=20)
        
        # Beneficiary list
        list_frame = tk.LabelFrame(tab, text="Beneficiary List", 
                                   font=('Arial', 12, 'bold'))
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Treeview
        columns = ('ID', 'Name', 'CNIC', 'Category', 'City', 'Status', 'Priority')
        self.bene_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.bene_tree.heading(col, text=col)
            self.bene_tree.column(col, width=100)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.bene_tree.yview)
        self.bene_tree.configure(yscrollcommand=scrollbar.set)
        
        self.bene_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Refresh button
        refresh_btn = tk.Button(list_frame, text="Refresh List", 
                                command=self.refresh_beneficiaries)
        refresh_btn.pack(pady=10)
        
        self.refresh_beneficiaries()
    
    def register_beneficiary(self):
        try:
            # Get NGO_ID for staff
            self.db.cursor.execute("SELECT NGO_ID FROM STAFF WHERE User_ID = :sid", sid=self.staff_id)
            ngo_id = self.db.cursor.fetchone()[0]
            
            # Parse category and city
            category_text = self.category_var.get()
            category_id = int(category_text.split(' - ')[0]) if category_text else None
            
            city_text = self.city_var.get()
            city_id = int(city_text.split(' - ')[0]) if city_text else None
            
            # Call stored procedure
            out_id = self.db.cursor.var(oracledb.NUMBER)
            self.db.cursor.callproc("sp_register_beneficiary", [
                ngo_id, city_id, category_id,
                self.bene_entries["entry_name"].get(),
                self.bene_entries["entry_cnic"].get(),
                int(self.bene_entries["entry_family"].get() or 1),
                self.bene_entries["entry_address"].get(),
                self.bene_entries["entry_phone"].get(),
                self.bene_entries["entry_bank"].get(),
                float(self.bene_entries["entry_priority"].get() or 0),
                out_id
            ])
            self.db.connection.commit()
            messagebox.showinfo("Success", f"Beneficiary registered with ID: {out_id.getvalue()}")
            self.refresh_beneficiaries()
            self.clear_beneficiary_form()
        except oracledb.Error as e:
            error_obj, = e.args
            messagebox.showerror("Error", error_obj.message)
    
    def refresh_beneficiaries(self):
        # Clear existing items
        for item in self.bene_tree.get_children():
            self.bene_tree.delete(item)
        
        self.db.cursor.execute("""
            SELECT b.Beneficiary_ID, b.Full_Name, b.CNIC, 
                   nc.Category_Name, ci.City_Name, 
                   b.Verification_Status, b.Priority_Score
            FROM BENEFICIARY b
            JOIN NEED_CATEGORY nc ON b.Category_ID = nc.Category_ID
            JOIN CITY ci ON b.City_ID = ci.City_ID
            WHERE b.NGO_ID = (SELECT NGO_ID FROM STAFF WHERE User_ID = :sid)
            ORDER BY b.Priority_Score DESC
        """, sid=self.staff_id)
        
        for row in self.db.cursor.fetchall():
            self.bene_tree.insert('', 'end', values=row)
    
    def clear_beneficiary_form(self):
        for entry in self.bene_entries.values():
            entry.delete(0, tk.END)
        self.category_var.set('')
        self.city_var.set('')
    
    def create_distribution_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Aid Distribution")
        
        # Form frame
        form_frame = tk.LabelFrame(tab, text="Record New Distribution", 
                                   font=('Arial', 12, 'bold'))
        form_frame.pack(fill='x', padx=20, pady=10)
        
        # Distribution form
        fields = [
            ("Beneficiary ID:", "entry_bene_id"),
            ("Campaign ID:", "entry_camp_id"),
            ("Amount:", "entry_amount"),
            ("Distribution Type:", "entry_type"),
            ("Fund Source:", "entry_source")
        ]
        
        self.dist_entries = {}
        
        for i, (label, key) in enumerate(fields):
            tk.Label(form_frame, text=label, font=('Arial', 10)).grid(row=i, column=0, 
                                                                       sticky='e', padx=10, pady=5)
            entry = tk.Entry(form_frame, width=30)
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.dist_entries[key] = entry
        
        # Distribution type options
        dist_types = ['Cash', 'Food Package', 'Medical Supplies', 'Clothing', 'Education Kit', 'Bank Transfer']
        type_combo = ttk.Combobox(form_frame, textvariable=self.dist_entries["entry_type"], 
                                   values=dist_types, width=27)
        type_combo.grid(row=1, column=1, padx=10, pady=5)
        
        # Record button
        record_btn = tk.Button(form_frame, text="Record Distribution", 
                               bg='#3498db', fg='white', font=('Arial', 10, 'bold'),
                               command=self.record_distribution)
        record_btn.grid(row=5, column=0, columnspan=2, pady=20)
        
        # Distribution list
        list_frame = tk.LabelFrame(tab, text="Distribution Records", 
                                   font=('Arial', 12, 'bold'))
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Beneficiary', 'Campaign', 'Amount', 'Type', 'Status', 'Date')
        self.dist_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.dist_tree.heading(col, text=col)
            self.dist_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.dist_tree.yview)
        self.dist_tree.configure(yscrollcommand=scrollbar.set)
        
        self.dist_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        refresh_btn = tk.Button(list_frame, text="Refresh", 
                                command=self.refresh_distributions)
        refresh_btn.pack(pady=10)
        
        self.refresh_distributions()
    
    def record_distribution(self):
        try:
            self.db.cursor.execute("""
                INSERT INTO DISTRIBUTION (
                    Distribution_ID, Beneficiary_ID, Campaign_ID, Recorded_By,
                    Amount_Distributed, Distribution_Type, Fund_Source, Approval_Status
                ) VALUES (
                    seq_distribution.NEXTVAL, :bene_id, :camp_id, :staff_id,
                    :amount, :dist_type, :fund_source, 'Pending'
                )
            """, bene_id=int(self.dist_entries["entry_bene_id"].get()),
                camp_id=int(self.dist_entries["entry_camp_id"].get()),
                staff_id=self.staff_id,
                amount=float(self.dist_entries["entry_amount"].get()),
                dist_type=self.dist_entries["entry_type"].get(),
                fund_source=self.dist_entries["entry_source"].get())
            
            self.db.connection.commit()
            messagebox.showinfo("Success", "Distribution recorded successfully!")
            self.refresh_distributions()
            self.clear_distribution_form()
        except oracledb.Error as e:
            error_obj, = e.args
            messagebox.showerror("Error", error_obj.message)
    
    def refresh_distributions(self):
        for item in self.dist_tree.get_children():
            self.dist_tree.delete(item)
        
        self.db.cursor.execute("""
            SELECT d.Distribution_ID, b.Full_Name, c.Campaign_Name,
                   d.Amount_Distributed, d.Distribution_Type, d.Approval_Status,
                   TO_CHAR(d.Distribution_Date, 'YYYY-MM-DD')
            FROM DISTRIBUTION d
            JOIN BENEFICIARY b ON d.Beneficiary_ID = b.Beneficiary_ID
            JOIN CAMPAIGN c ON d.Campaign_ID = c.Campaign_ID
            WHERE b.NGO_ID = (SELECT NGO_ID FROM STAFF WHERE User_ID = :sid)
            ORDER BY d.Distribution_Date DESC
        """, sid=self.staff_id)
        
        for row in self.db.cursor.fetchall():
            self.dist_tree.insert('', 'end', values=row)
    
    def clear_distribution_form(self):
        for entry in self.dist_entries.values():
            entry.delete(0, tk.END)
    
    def create_donations_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Donations")
        
        # Donations list
        list_frame = tk.LabelFrame(tab, text="Recent Donations", 
                                   font=('Arial', 12, 'bold'))
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Donor', 'Amount', 'Date', 'Method', 'Allocation Type', 'Campaign')
        self.don_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.don_tree.heading(col, text=col)
            self.don_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.don_tree.yview)
        self.don_tree.configure(yscrollcommand=scrollbar.set)
        
        self.don_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        refresh_btn = tk.Button(list_frame, text="Refresh", 
                                command=self.refresh_donations)
        refresh_btn.pack(pady=10)
        
        self.refresh_donations()
    
    def refresh_donations(self):
        for item in self.don_tree.get_children():
            self.don_tree.delete(item)
        
        self.db.cursor.execute("""
            SELECT don.Donation_ID,
                   CASE WHEN d.Is_Anonymous = 'Y' THEN d.Anonymous_ID ELSE d.Full_Name END,
                   don.Total_Amount, TO_CHAR(don.Donation_Date, 'YYYY-MM-DD'),
                   don.Payment_Method, don.Allocation_Type, c.Campaign_Name
            FROM DONATION don
            JOIN DONOR d ON don.Donor_ID = d.Donor_ID
            JOIN DONATION_DETAIL dd ON don.Donation_ID = dd.Donation_ID
            JOIN CAMPAIGN c ON dd.Campaign_ID = c.Campaign_ID
            WHERE c.NGO_ID = (SELECT NGO_ID FROM STAFF WHERE User_ID = :sid)
            ORDER BY don.Donation_Date DESC
        """, sid=self.staff_id)
        
        for row in self.db.cursor.fetchall():
            self.don_tree.insert('', 'end', values=row)
    
    def create_campaigns_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Campaigns")
        
        # Campaign list
        list_frame = tk.LabelFrame(tab, text="Active Campaigns", 
                                   font=('Arial', 12, 'bold'))
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Name', 'Type', 'Target', 'Current', 'Status', 'Emergency', 'Manager')
        self.camp_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.camp_tree.heading(col, text=col)
            self.camp_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.camp_tree.yview)
        self.camp_tree.configure(yscrollcommand=scrollbar.set)
        
        self.camp_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        refresh_btn = tk.Button(list_frame, text="Refresh", 
                                command=self.refresh_campaigns)
        refresh_btn.pack(pady=10)
        
        self.refresh_campaigns()
    
    def refresh_campaigns(self):
        for item in self.camp_tree.get_children():
            self.camp_tree.delete(item)
        
        self.db.cursor.execute("""
            SELECT Campaign_ID, Campaign_Name, Campaign_Type,
                   Target_Amount, Current_Amount, Status,
                   Is_Emergency, 
                   (SELECT Full_Name FROM STAFF WHERE User_ID = Project_Manager_ID)
            FROM CAMPAIGN
            WHERE NGO_ID = (SELECT NGO_ID FROM STAFF WHERE User_ID = :sid)
            ORDER BY Is_Emergency DESC, Start_Date DESC
        """, sid=self.staff_id)
        
        for row in self.db.cursor.fetchall():
            self.camp_tree.insert('', 'end', values=row)
    
    def create_verification_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Verification")
        
        # Verification form
        form_frame = tk.LabelFrame(tab, text="Verify Beneficiary", 
                                   font=('Arial', 12, 'bold'))
        form_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(form_frame, text="Beneficiary ID:", font=('Arial', 10)).grid(row=0, column=0, 
                                                                               sticky='e', padx=10, pady=5)
        self.verify_bene_id = tk.Entry(form_frame, width=30)
        self.verify_bene_id.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Verification Method:", font=('Arial', 10)).grid(row=1, column=0, 
                                                                                    sticky='e', padx=10, pady=5)
        self.verify_method = ttk.Combobox(form_frame, values=['Phone Call', 'Field Visit', 'Document Review', 'Home Visit'], width=27)
        self.verify_method.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Outcome/Notes:", font=('Arial', 10)).grid(row=2, column=0, 
                                                                              sticky='e', padx=10, pady=5)
        self.verify_outcome = tk.Text(form_frame, height=3, width=30)
        self.verify_outcome.grid(row=2, column=1, padx=10, pady=5)
        
        tk.Label(form_frame, text="Is Verified?", font=('Arial', 10)).grid(row=3, column=0, 
                                                                            sticky='e', padx=10, pady=5)
        self.verify_status = ttk.Combobox(form_frame, values=['Y', 'N'], width=27)
        self.verify_status.grid(row=3, column=1, padx=10, pady=5)
        
        verify_btn = tk.Button(form_frame, text="Submit Verification", 
                               bg='#27ae60', fg='white', font=('Arial', 10, 'bold'),
                               command=self.submit_verification)
        verify_btn.grid(row=4, column=0, columnspan=2, pady=20)
        
        # Pending verifications list
        list_frame = tk.LabelFrame(tab, text="Pending Verifications", 
                                   font=('Arial', 12, 'bold'))
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Name', 'CNIC', 'Category', 'City', 'Priority')
        self.pending_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.pending_tree.heading(col, text=col)
            self.pending_tree.column(col, width=100)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.pending_tree.yview)
        self.pending_tree.configure(yscrollcommand=scrollbar.set)
        
        self.pending_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        refresh_btn = tk.Button(list_frame, text="Refresh", 
                                command=self.refresh_pending)
        refresh_btn.pack(pady=10)
        
        self.refresh_pending()
    
    def submit_verification(self):
        try:
            self.db.cursor.callproc("sp_verify_beneficiary", [
                int(self.verify_bene_id.get()),
                self.staff_id,
                self.verify_method.get(),
                self.verify_outcome.get("1.0", tk.END).strip(),
                None,
                self.verify_status.get()
            ])
            self.db.connection.commit()
            messagebox.showinfo("Success", "Verification recorded successfully!")
            self.refresh_pending()
            self.clear_verification_form()
        except oracledb.Error as e:
            error_obj, = e.args
            messagebox.showerror("Error", error_obj.message)
    
    def refresh_pending(self):
        for item in self.pending_tree.get_children():
            self.pending_tree.delete(item)
        
        self.db.cursor.execute("""
            SELECT b.Beneficiary_ID, b.Full_Name, b.CNIC,
                   nc.Category_Name, ci.City_Name, b.Priority_Score
            FROM BENEFICIARY b
            JOIN NEED_CATEGORY nc ON b.Category_ID = nc.Category_ID
            JOIN CITY ci ON b.City_ID = ci.City_ID
            WHERE b.Verification_Status = 'Pending'
            AND b.NGO_ID = (SELECT NGO_ID FROM STAFF WHERE User_ID = :sid)
            ORDER BY b.Priority_Score DESC
        """, sid=self.staff_id)
        
        for row in self.db.cursor.fetchall():
            self.pending_tree.insert('', 'end', values=row)
    
    def clear_verification_form(self):
        self.verify_bene_id.delete(0, tk.END)
        self.verify_method.set('')
        self.verify_outcome.delete("1.0", tk.END)
        self.verify_status.set('')
    
    def create_reports_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Reports")
        
        # Report buttons frame
        btn_frame = tk.Frame(tab, bg='#ecf0f1')
        btn_frame.pack(fill='x', padx=20, pady=10)
        
        reports = [
            ("Campaign Financial Summary", self.show_campaign_report),
            ("Donation Report", self.show_donation_report),
            ("Distribution Report", self.show_distribution_report),
            ("Beneficiary Summary", self.show_beneficiary_report),
            ("Top Donors", self.show_top_donors)
        ]
        
        for i, (name, command) in enumerate(reports):
            btn = tk.Button(btn_frame, text=name, command=command,
                           bg='#34495e', fg='white', font=('Arial', 10),
                           width=20, height=2)
            btn.grid(row=i//2, column=i%2, padx=10, pady=10)
        
        # Report display area
        self.report_text = scrolledtext.ScrolledText(tab, height=20, width=80,
                                                      font=('Courier', 10))
        self.report_text.pack(fill='both', expand=True, padx=20, pady=10)
    
    def show_campaign_report(self):
        self.report_text.delete("1.0", tk.END)
        self.db.cursor.execute("""
            SELECT * FROM vw_campaign_financial_summary
            WHERE NGO_Name = :ngo
        """, ngo=self.ngo_name)
        
        self.report_text.insert(tk.END, "="*80 + "\n")
        self.report_text.insert(tk.END, "CAMPAIGN FINANCIAL SUMMARY\n")
        self.report_text.insert(tk.END, "="*80 + "\n\n")
        
        headers = ['ID', 'Name', 'Target', 'Raised', 'Distributed', 'Remaining', 'Rate%']
        self.report_text.insert(tk.END, f"{headers[0]:<8} {headers[1]:<25} {headers[2]:<12} {headers[3]:<12} {headers[4]:<12} {headers[5]:<12} {headers[6]:<8}\n")
        self.report_text.insert(tk.END, "-"*80 + "\n")
        
        for row in self.db.cursor.fetchall():
            self.report_text.insert(tk.END, 
                f"{row[0]:<8} {row[1][:24]:<25} {row[4]:<12,.0f} {row[5]:<12,.0f} "
                f"{row[6]:<12,.0f} {row[7]:<12,.0f} {row[10]:<8.1f}\n")
    
    def show_donation_report(self):
        self.report_text.delete("1.0", tk.END)
        self.db.cursor.execute("""
            SELECT TO_CHAR(Donation_Date, 'YYYY-MM'), SUM(Total_Amount), COUNT(*)
            FROM DONATION d
            JOIN DONATION_DETAIL dd ON d.Donation_ID = dd.Donation_ID
            JOIN CAMPAIGN c ON dd.Campaign_ID = c.Campaign_ID
            WHERE c.NGO_ID = (SELECT NGO_ID FROM STAFF WHERE User_ID = :sid)
            GROUP BY TO_CHAR(Donation_Date, 'YYYY-MM')
            ORDER BY TO_CHAR(Donation_Date, 'YYYY-MM') DESC
        """, sid=self.staff_id)
        
        self.report_text.insert(tk.END, "="*80 + "\n")
        self.report_text.insert(tk.END, "MONTHLY DONATION REPORT\n")
        self.report_text.insert(tk.END, "="*80 + "\n\n")
        
        total = 0
        for row in self.db.cursor.fetchall():
            self.report_text.insert(tk.END, f"{row[0]}: Rs. {row[1]:,.2f} ({row[2]} donations)\n")
            total += row[1]
        
        self.report_text.insert(tk.END, "\n" + "-"*80 + "\n")
        self.report_text.insert(tk.END, f"TOTAL: Rs. {total:,.2f}\n")
    
    def show_distribution_report(self):
        self.report_text.delete("1.0", tk.END)
        self.db.cursor.execute("""
            SELECT c.Campaign_Name, COUNT(d.Distribution_ID), SUM(d.Amount_Distributed)
            FROM DISTRIBUTION d
            JOIN CAMPAIGN c ON d.Campaign_ID = c.Campaign_ID
            WHERE c.NGO_ID = (SELECT NGO_ID FROM STAFF WHERE User_ID = :sid)
            AND d.Approval_Status = 'Approved'
            GROUP BY c.Campaign_Name
        """, sid=self.staff_id)
        
        self.report_text.insert(tk.END, "="*80 + "\n")
        self.report_text.insert(tk.END, "DISTRIBUTION BY CAMPAIGN\n")
        self.report_text.insert(tk.END, "="*80 + "\n\n")
        
        for row in self.db.cursor.fetchall():
            self.report_text.insert(tk.END, f"{row[0]}:\n")
            self.report_text.insert(tk.END, f"  Distributions: {row[1]}\n")
            self.report_text.insert(tk.END, f"  Total Amount: Rs. {row[2]:,.2f}\n\n")
    
    def show_beneficiary_report(self):
        self.report_text.delete("1.0", tk.END)
        self.db.cursor.execute("""
            SELECT nc.Category_Name, COUNT(*), AVG(b.Priority_Score)
            FROM BENEFICIARY b
            JOIN NEED_CATEGORY nc ON b.Category_ID = nc.Category_ID
            WHERE b.NGO_ID = (SELECT NGO_ID FROM STAFF WHERE User_ID = :sid)
            GROUP BY nc.Category_Name
        """, sid=self.staff_id)
        
        self.report_text.insert(tk.END, "="*80 + "\n")
        self.report_text.insert(tk.END, "BENEFICIARY BY NEED CATEGORY\n")
        self.report_text.insert(tk.END, "="*80 + "\n\n")
        
        for row in self.db.cursor.fetchall():
            self.report_text.insert(tk.END, f"{row[0]}:\n")
            self.report_text.insert(tk.END, f"  Count: {row[1]}\n")
            self.report_text.insert(tk.END, f"  Avg Priority Score: {row[2]:.1f}\n\n")
    
    def show_top_donors(self):
        self.report_text.delete("1.0", tk.END)
        self.db.cursor.execute("""
            SELECT * FROM (
                SELECT CASE WHEN d.Is_Anonymous = 'Y' THEN d.Anonymous_ID ELSE d.Full_Name END,
                       SUM(don.Total_Amount)
                FROM DONOR d
                JOIN DONATION don ON d.Donor_ID = don.Donor_ID
                GROUP BY d.Donor_ID, d.Full_Name, d.Is_Anonymous, d.Anonymous_ID
                ORDER BY SUM(don.Total_Amount) DESC
            ) WHERE ROWNUM <= 10
        """)
        
        self.report_text.insert(tk.END, "="*80 + "\n")
        self.report_text.insert(tk.END, "TOP 10 DONORS\n")
        self.report_text.insert(tk.END, "="*80 + "\n\n")
        
        rank = 1
        for row in self.db.cursor.fetchall():
            self.report_text.insert(tk.END, f"{rank}. {row[0]}: Rs. {row[1]:,.2f}\n")
            rank += 1


# Donor Dashboard
class DonorDashboard:
    def __init__(self, db, username):
        self.db = db
        self.username = username
        self.window = tk.Tk()
        self.window.title("AidFlow - Donor Dashboard")
        self.window.geometry("1200x700")
        self.window.configure(bg='#ecf0f1')
        
        # Get donor details
        self.get_donor_details()
        
        # Create notebook
        self.notebook = ttk.Notebook(self.window)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_make_donation_tab()
        self.create_my_donations_tab()
        self.create_campaigns_tab()
        self.create_sponsorships_tab()
        
        self.window.mainloop()
    
    def get_donor_details(self):
        try:
            self.db.cursor.execute("""
                SELECT Donor_ID, Full_Name, Anonymous_ID, Is_Anonymous, Donor_Type
                FROM DONOR
                WHERE Email = :email
            """, email=self.username)
            result = self.db.cursor.fetchone()
            if result:
                self.donor_id = result[0]
                self.donor_name = result[1]
                self.anonymous_id = result[2]
                self.is_anonymous = result[3]
                self.donor_type = result[4]
        except oracledb.Error as e:
            print(f"Error: {e}")
    
    def create_dashboard_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Dashboard")
        
        # Welcome message
        welcome_frame = tk.Frame(tab, bg='#2c3e50')
        welcome_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(welcome_frame, text=f"Welcome, {self.donor_name}!",
                font=('Arial', 20, 'bold'), fg='white', bg='#2c3e50').pack(pady=10)
        tk.Label(welcome_frame, text=f"Donor Type: {self.donor_type}",
                font=('Arial', 12), fg='#ecf0f1', bg='#2c3e50').pack()
        
        # Stats
        stats_frame = tk.Frame(tab, bg='#ecf0f1')
        stats_frame.pack(fill='x', padx=20, pady=20)
        
        # Get donor stats
        self.db.cursor.execute("""
            SELECT COUNT(*), NVL(SUM(Total_Amount), 0)
            FROM DONATION
            WHERE Donor_ID = :did
        """, did=self.donor_id)
        donation_count, total_amount = self.db.cursor.fetchone()
        
        stats = [
            ("Total Donations", donation_count or 0),
            ("Total Amount Donated", f"Rs. {(total_amount or 0):,.2f}"),
            ("Average Donation", f"Rs. {((total_amount or 0)/(donation_count or 1)):,.2f}")
        ]
        
        for i, (label, value) in enumerate(stats):
            frame = tk.Frame(stats_frame, bg='white', relief='raised', bd=1)
            frame.grid(row=0, column=i, padx=20, pady=10, ipadx=30, ipady=20)
            tk.Label(frame, text=label, font=('Arial', 12), bg='white').pack()
            tk.Label(frame, text=str(value), font=('Arial', 24, 'bold'), 
                    fg='#27ae60', bg='white').pack()
    
    def create_make_donation_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Make Donation")
        
        form_frame = tk.LabelFrame(tab, text="New Donation", font=('Arial', 12, 'bold'))
        form_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(form_frame, text="Amount (Rs.):", font=('Arial', 12)).grid(row=0, column=0, 
                                                                             padx=10, pady=10, sticky='e')
        self.donation_amount = tk.Entry(form_frame, font=('Arial', 12), width=20)
        self.donation_amount.grid(row=0, column=1, padx=10, pady=10)
        
        tk.Label(form_frame, text="Campaign:", font=('Arial', 12)).grid(row=1, column=0, 
                                                                         padx=10, pady=10, sticky='e')
        self.campaign_var = tk.StringVar()
        campaign_combo = ttk.Combobox(form_frame, textvariable=self.campaign_var, width=40)
        
        self.db.cursor.execute("""
            SELECT Campaign_ID, Campaign_Name, Campaign_Type, Current_Amount, Target_Amount
            FROM CAMPAIGN
            WHERE Status = 'Active'
        """)
        campaigns = self.db.cursor.fetchall()
        campaign_combo['values'] = [f"{c[0]} - {c[1]} ({c[2]})" for c in campaigns]
        campaign_combo.grid(row=1, column=1, padx=10, pady=10)
        
        tk.Label(form_frame, text="Category:", font=('Arial', 12)).grid(row=2, column=0, 
                                                                         padx=10, pady=10, sticky='e')
        self.category_var = tk.StringVar(value="Sadaqah")
        category_combo = ttk.Combobox(form_frame, textvariable=self.category_var, 
                                       values=['Zakat', 'Sadaqah'], width=20)
        category_combo.grid(row=2, column=1, padx=10, pady=10)
        
        tk.Label(form_frame, text="Payment Method:", font=('Arial', 12)).grid(row=3, column=0, 
                                                                               padx=10, pady=10, sticky='e')
        self.payment_var = tk.StringVar()
        payment_combo = ttk.Combobox(form_frame, textvariable=self.payment_var,
                                      values=['Bank Transfer', 'JazzCash', 'EasyPaisa', 'Online', 'Cash'],
                                      width=20)
        payment_combo.grid(row=3, column=1, padx=10, pady=10)
        
        tk.Label(form_frame, text="Anonymous Donation?", font=('Arial', 12)).grid(row=4, column=0, 
                                                                                   padx=10, pady=10, sticky='e')
        self.anonymous_var = tk.StringVar(value="N")
        anonymous_combo = ttk.Combobox(form_frame, textvariable=self.anonymous_var,
                                        values=['Y', 'N'], width=20)
        anonymous_combo.grid(row=4, column=1, padx=10, pady=10)
        
        tk.Label(form_frame, text="Display Name (if anonymous):", font=('Arial', 12)).grid(row=5, column=0, 
                                                                                            padx=10, pady=10, sticky='e')
        self.display_name = tk.Entry(form_frame, font=('Arial', 12), width=30)
        self.display_name.grid(row=5, column=1, padx=10, pady=10)
        
        donate_btn = tk.Button(form_frame, text="Make Donation", 
                               bg='#27ae60', fg='white', font=('Arial', 12, 'bold'),
                               command=self.make_donation, width=20, height=2)
        donate_btn.grid(row=6, column=0, columnspan=2, pady=20)
    
    def make_donation(self):
        try:
            campaign_text = self.campaign_var.get()
            campaign_id = int(campaign_text.split(' - ')[0])
            
            out_id = self.db.cursor.var(oracledb.NUMBER)
            
            self.db.cursor.callproc("sp_register_donation", [
                self.donor_id,
                float(self.donation_amount.get()),
                self.payment_var.get(),
                'Pooled',
                campaign_id,
                self.category_var.get(),
                self.anonymous_var.get(),
                self.display_name.get() or None,
                None,
                None,
                out_id
            ])
            self.db.connection.commit()
            messagebox.showinfo("Success", f"Donation successful! Donation ID: {out_id.getvalue()}")
            self.donation_amount.delete(0, tk.END)
            self.refresh_my_donations()
        except oracledb.Error as e:
            error_obj, = e.args
            messagebox.showerror("Error", error_obj.message)
    
    def create_my_donations_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="My Donations")
        
        list_frame = tk.LabelFrame(tab, text="My Donation History", 
                                   font=('Arial', 12, 'bold'))
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Amount', 'Date', 'Payment Method', 'Campaign', 'Category')
        self.donations_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.donations_tree.heading(col, text=col)
            self.donations_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.donations_tree.yview)
        self.donations_tree.configure(yscrollcommand=scrollbar.set)
        
        self.donations_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        refresh_btn = tk.Button(list_frame, text="Refresh", 
                                command=self.refresh_my_donations)
        refresh_btn.pack(pady=10)
        
        self.refresh_my_donations()
    
    def refresh_my_donations(self):
        for item in self.donations_tree.get_children():
            self.donations_tree.delete(item)
        
        self.db.cursor.execute("""
            SELECT don.Donation_ID, don.Total_Amount, 
                   TO_CHAR(don.Donation_Date, 'YYYY-MM-DD'),
                   don.Payment_Method, c.Campaign_Name, dd.Category
            FROM DONATION don
            JOIN DONATION_DETAIL dd ON don.Donation_ID = dd.Donation_ID
            JOIN CAMPAIGN c ON dd.Campaign_ID = c.Campaign_ID
            WHERE don.Donor_ID = :did
            ORDER BY don.Donation_Date DESC
        """, did=self.donor_id)
        
        for row in self.db.cursor.fetchall():
            self.donations_tree.insert('', 'end', values=row)
    
    def create_campaigns_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Active Campaigns")
        
        list_frame = tk.LabelFrame(tab, text="Campaigns You Can Support", 
                                   font=('Arial', 12, 'bold'))
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Name', 'Type', 'Target', 'Raised', 'Progress', 'Status')
        self.campaigns_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.campaigns_tree.heading(col, text=col)
            self.campaigns_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.campaigns_tree.yview)
        self.campaigns_tree.configure(yscrollcommand=scrollbar.set)
        
        self.campaigns_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        refresh_btn = tk.Button(list_frame, text="Refresh", 
                                command=self.refresh_campaigns)
        refresh_btn.pack(pady=10)
        
        self.refresh_campaigns()
    
    def refresh_campaigns(self):
        for item in self.campaigns_tree.get_children():
            self.campaigns_tree.delete(item)
        
        self.db.cursor.execute("""
            SELECT Campaign_ID, Campaign_Name, Campaign_Type,
                   Target_Amount, Current_Amount,
                   ROUND((Current_Amount/Target_Amount)*100, 1) || '%',
                   Status
            FROM CAMPAIGN
            WHERE Status = 'Active'
            ORDER BY Is_Emergency DESC, Current_Amount/Target_Amount ASC
        """)
        
        for row in self.db.cursor.fetchall():
            self.campaigns_tree.insert('', 'end', values=row)
    
    def create_sponsorships_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="My Sponsorships")
        
        list_frame = tk.LabelFrame(tab, text="Active Sponsorships", 
                                   font=('Arial', 12, 'bold'))
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Beneficiary', 'Campaign', 'Monthly', 'Total Paid', 'Status')
        self.sponsorship_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.sponsorship_tree.heading(col, text=col)
            self.sponsorship_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.sponsorship_tree.yview)
        self.sponsorship_tree.configure(yscrollcommand=scrollbar.set)
        
        self.sponsorship_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        refresh_btn = tk.Button(list_frame, text="Refresh", 
                                command=self.refresh_sponsorships)
        refresh_btn.pack(pady=10)
        
        self.refresh_sponsorships()
    
    def refresh_sponsorships(self):
        for item in self.sponsorship_tree.get_children():
            self.sponsorship_tree.delete(item)
        
        self.db.cursor.execute("""
            SELECT Sponsorship_ID, b.Full_Name, c.Campaign_Name,
                   Monthly_Amount, Total_Paid, Status
            FROM SPONSORSHIP sp
            JOIN BENEFICIARY b ON sp.Beneficiary_ID = b.Beneficiary_ID
            JOIN CAMPAIGN c ON sp.Campaign_ID = c.Campaign_ID
            WHERE Donor_ID = :did
            ORDER BY Status, Start_Date
        """, did=self.donor_id)
        
        for row in self.db.cursor.fetchall():
            self.sponsorship_tree.insert('', 'end', values=row)


# Beneficiary Dashboard
class BeneficiaryDashboard:
    def __init__(self, db, username):
        self.db = db
        self.username = username
        self.window = tk.Tk()
        self.window.title("AidFlow - Beneficiary Dashboard")
        self.window.geometry("1200x700")
        self.window.configure(bg='#ecf0f1')
        
        # Get beneficiary details
        self.get_beneficiary_details()
        
        # Create notebook
        self.notebook = ttk.Notebook(self.window)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_my_details_tab()
        self.create_aid_history_tab()
        self.create_verification_status_tab()
        
        self.window.mainloop()
    
    def get_beneficiary_details(self):
        try:
            self.db.cursor.execute("""
                SELECT b.Beneficiary_ID, b.Full_Name, b.CNIC, b.Family_Size,
                       b.Priority_Score, b.Verification_Status,
                       nc.Category_Name, ci.City_Name, n.Name as NGO_Name
                FROM BENEFICIARY b
                JOIN NEED_CATEGORY nc ON b.Category_ID = nc.Category_ID
                JOIN CITY ci ON b.City_ID = ci.City_ID
                JOIN NGO n ON b.NGO_ID = n.NGO_ID
                WHERE b.CNIC = :cnic
            """, cnic=self.username)
            result = self.db.cursor.fetchone()
            if result:
                self.beneficiary_id = result[0]
                self.beneficiary_name = result[1]
                self.cnic = result[2]
                self.family_size = result[3]
                self.priority_score = result[4]
                self.verification_status = result[5]
                self.need_category = result[6]
                self.city = result[7]
                self.ngo_name = result[8]
        except oracledb.Error as e:
            print(f"Error: {e}")
    
    def create_dashboard_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Dashboard")
        
        # Welcome message
        welcome_frame = tk.Frame(tab, bg='#2c3e50')
        welcome_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(welcome_frame, text=f"Welcome, {self.beneficiary_name}!",
                font=('Arial', 20, 'bold'), fg='white', bg='#2c3e50').pack(pady=10)
        
        # Status indicator
        status_color = '#27ae60' if self.verification_status == 'Verified' else '#e74c3c'
        tk.Label(welcome_frame, text=f"Verification Status: {self.verification_status}",
                font=('Arial', 14), fg=status_color, bg='#2c3e50').pack()
        
        # Stats
        stats_frame = tk.Frame(tab, bg='#ecf0f1')
        stats_frame.pack(fill='x', padx=20, pady=20)
        
        # Get beneficiary stats
        self.db.cursor.execute("""
            SELECT COUNT(*), NVL(SUM(Amount_Distributed), 0)
            FROM DISTRIBUTION
            WHERE Beneficiary_ID = :bid
            AND Approval_Status = 'Approved'
        """, bid=self.beneficiary_id)
        aid_count, total_aid = self.db.cursor.fetchone()
        
        stats = [
            ("Times Received Aid", aid_count or 0),
            ("Total Aid Received", f"Rs. {(total_aid or 0):,.2f}"),
            ("Family Size", self.family_size),
            ("Priority Score", f"{self.priority_score}")
        ]
        
        for i, (label, value) in enumerate(stats):
            frame = tk.Frame(stats_frame, bg='white', relief='raised', bd=1)
            frame.grid(row=0, column=i, padx=20, pady=10, ipadx=30, ipady=20)
            tk.Label(frame, text=label, font=('Arial', 12), bg='white').pack()
            tk.Label(frame, text=str(value), font=('Arial', 24, 'bold'), 
                    fg='#27ae60', bg='white').pack()
    
    def create_my_details_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="My Details")
        
        details_frame = tk.LabelFrame(tab, text="Personal Information", 
                                      font=('Arial', 12, 'bold'))
        details_frame.pack(fill='x', padx=20, pady=20)
        
        details = [
            ("Beneficiary ID:", self.beneficiary_id),
            ("Full Name:", self.beneficiary_name),
            ("CNIC:", self.cnic),
            ("Family Size:", self.family_size),
            ("Need Category:", self.need_category),
            ("City:", self.city),
            ("NGO:", self.ngo_name),
            ("Priority Score:", self.priority_score),
            ("Verification Status:", self.verification_status)
        ]
        
        for i, (label, value) in enumerate(details):
            tk.Label(details_frame, text=label, font=('Arial', 11, 'bold')).grid(row=i, column=0, 
                                                                                  padx=20, pady=10, sticky='w')
            tk.Label(details_frame, text=str(value), font=('Arial', 11)).grid(row=i, column=1, 
                                                                              padx=20, pady=10, sticky='w')
    
    def create_aid_history_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Aid History")
        
        list_frame = tk.LabelFrame(tab, text="My Aid Distribution History", 
                                   font=('Arial', 12, 'bold'))
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('ID', 'Campaign', 'Amount', 'Type', 'Date', 'Status')
        self.aid_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        
        for col in columns:
            self.aid_tree.heading(col, text=col)
            self.aid_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.aid_tree.yview)
        self.aid_tree.configure(yscrollcommand=scrollbar.set)
        
        self.aid_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        refresh_btn = tk.Button(list_frame, text="Refresh", 
                                command=self.refresh_aid_history)
        refresh_btn.pack(pady=10)
        
        self.refresh_aid_history()
    
    def refresh_aid_history(self):
        for item in self.aid_tree.get_children():
            self.aid_tree.delete(item)
        
        self.db.cursor.execute("""
            SELECT Distribution_ID, c.Campaign_Name, Amount_Distributed,
                   Distribution_Type, TO_CHAR(Distribution_Date, 'YYYY-MM-DD'),
                   Approval_Status
            FROM DISTRIBUTION d
            JOIN CAMPAIGN c ON d.Campaign_ID = c.Campaign_ID
            WHERE Beneficiary_ID = :bid
            ORDER BY Distribution_Date DESC
        """, bid=self.beneficiary_id)
        
        for row in self.db.cursor.fetchall():
            self.aid_tree.insert('', 'end', values=row)
    
    def create_verification_status_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Verification Status")
        
        status_frame = tk.Frame(tab, bg='#ecf0f1')
        status_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Status display
        if self.verification_status == 'Verified':
            tk.Label(status_frame, text="✓ VERIFIED", 
                    font=('Arial', 24, 'bold'), fg='#27ae60').pack(pady=20)
            tk.Label(status_frame, text="Your application has been verified and you are eligible to receive aid.",
                    font=('Arial', 12), fg='#2c3e50').pack()
        elif self.verification_status == 'Pending':
            tk.Label(status_frame, text="⏳ PENDING VERIFICATION", 
                    font=('Arial', 24, 'bold'), fg='#f39c12').pack(pady=20)
            tk.Label(status_frame, text="Your application is currently under review. Our team will contact you soon.",
                    font=('Arial', 12), fg='#2c3e50').pack()
        else:
            tk.Label(status_frame, text="✗ REJECTED", 
                    font=('Arial', 24, 'bold'), fg='#e74c3c').pack(pady=20)
            tk.Label(status_frame, text="Your application could not be verified. Please contact the NGO for more information.",
                    font=('Arial', 12), fg='#2c3e50').pack()
        
        # Verification history
        history_frame = tk.LabelFrame(status_frame, text="Verification History", 
                                      font=('Arial', 12, 'bold'))
        history_frame.pack(fill='x', padx=20, pady=20)
        
        self.db.cursor.execute("""
            SELECT TO_CHAR(Verification_Date, 'YYYY-MM-DD'), Method,
                   Call_Outcome, Is_Verified
            FROM VERIFICATION_LOG
            WHERE Beneficiary_ID = :bid
            ORDER BY Verification_Date DESC
        """, bid=self.beneficiary_id)
        
        for row in self.db.cursor.fetchall():
            frame = tk.Frame(history_frame, bg='white', relief='groove', bd=1)
            frame.pack(fill='x', padx=10, pady=5)
            
            status = "✓ Passed" if row[3] == 'Y' else "✗ Failed"
            tk.Label(frame, text=f"{row[0]} - {row[1]}", 
                    font=('Arial', 10, 'bold')).pack(side='left', padx=10, pady=5)
            tk.Label(frame, text=status, 
                    font=('Arial', 10)).pack(side='right', padx=10, pady=5)
            if row[2]:
                tk.Label(frame, text=row[2], 
                        font=('Arial', 9), fg='#7f8c8d').pack(side='left', padx=10)


if __name__ == "__main__":
    LoginWindow()