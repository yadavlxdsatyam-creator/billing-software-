import tkinter as tk
from tkinter import ttk
import datetime

class UIStructure:
    def setup_ui(self, root):
        # --- TOP BLUE HEADER BANNER ---
        top_banner = tk.Frame(root, bg="#366092")
        top_banner.pack(fill="x")
        tk.Label(top_banner, text="SATYAM POLYTECH BILLING WORKSPACE", font=("Arial", 15, "bold"), fg="white", bg="#366092").pack(pady=10)

        # --- MAIN TWO-COLUMN SPLIT CONTAINER ---
        main_workspace = tk.Frame(root)
        main_workspace.pack(fill="both", expand=True, padx=10, pady=10)

        self.left_col = tk.Frame(main_workspace, width=420)
        self.left_col.pack(side="left", fill="both", padx=5)
        
        self.right_col = tk.Frame(main_workspace)
        self.right_col.pack(side="right", fill="both", expand=True, padx=5)

        self._build_left_inputs()
        self._build_right_grid()

    def _build_left_inputs(self):
        # --- BILL METADATA REGION ---
        meta_box = tk.LabelFrame(self.left_col, text=" 1. Invoice Meta Profile ")
        meta_box.pack(fill="x", pady=5, padx=5)

        tk.Label(meta_box, text="Bill Number:").grid(row=0, column=0, sticky="w", padx=5, pady=2)
        self.ent_bill_no = tk.Entry(meta_box, width=15)
        self.ent_bill_no.grid(row=0, column=1, sticky="w", pady=2)

        tk.Label(meta_box, text="Date (DD/MM/YYYY):").grid(row=1, column=0, sticky="w", padx=5, pady=2)
        self.ent_date = tk.Entry(meta_box, width=15)
        self.ent_date.grid(row=1, column=1, sticky="w", pady=2)
        self.ent_date.insert(0, datetime.date.today().strftime("%d/%m/%Y"))

        tk.Label(meta_box, text="Challan No:").grid(row=2, column=0, sticky="w", padx=5, pady=2)
        self.ent_challan = tk.Entry(meta_box, width=15)
        self.ent_challan.grid(row=2, column=1, sticky="w", pady=2)

        tk.Label(meta_box, text="E-Way Bill No:").grid(row=3, column=0, sticky="w", padx=5, pady=2)
        self.ent_eway = tk.Entry(meta_box, width=15)
        self.ent_eway.grid(row=3, column=1, sticky="w", pady=2)

        # --- CUSTOMER INFORMATION REGION ---
        cust_box = tk.LabelFrame(self.left_col, text=" 2. Client Profile (Auto-Suggests) ")
        cust_box.pack(fill="x", pady=5, padx=5)

        tk.Label(cust_box, text="Customer Name:").pack(anchor="w", padx=5)
        self.ent_cust_name = tk.Entry(cust_box, width=42)
        self.ent_cust_name.pack(fill="x", padx=5, pady=2)

        self.cust_box = tk.Listbox(cust_box, height=4, width=42)
        self.cust_box.pack(fill="x", padx=5)
        self.cust_box.pack_forget()

        tk.Label(cust_box, text="Billing Address:").pack(anchor="w", padx=5)
        self.txt_cust_addr = tk.Text(cust_box, height=4, width=42)
        self.txt_cust_addr.pack(fill="x", padx=5, pady=2)

        tk.Label(cust_box, text="Customer GSTIN:").pack(anchor="w", padx=5)
        self.ent_cust_gst = tk.Entry(cust_box, width=42)
        self.ent_cust_gst.pack(fill="x", padx=5, pady=2)

        tk.Label(cust_box, text="State Code Label (Default 27):").pack(anchor="w", padx=5)
        self.ent_cust_state = tk.Entry(cust_box, width=42)
        self.ent_cust_state.pack(fill="x", padx=5, pady=2)
        self.ent_cust_state.insert(0, "27 MAHARASHTRA")

    def _build_right_grid(self):
        # --- ITEM WORKSPACE CONTROL ADDERS ---
        itm_box = tk.LabelFrame(self.right_col, text=" 3. Item Ledger Additions ")
        itm_box.pack(fill="x", pady=5, padx=5)

        tk.Label(itm_box, text="Product Description:").grid(row=0, column=0, sticky="w", padx=5)
        self.ent_item_desc = tk.Entry(itm_box, width=50)
        self.ent_item_desc.grid(row=0, column=1, columnspan=3, sticky="we", pady=2, padx=5)

        self.prod_box = tk.Listbox(itm_box, height=4)
        self.prod_box.grid(row=1, column=1, columnspan=3, sticky="we", padx=5)
        self.prod_box.grid_remove()

        tk.Label(itm_box, text="HSN Code:").grid(row=2, column=0, sticky="w", padx=5)
        self.ent_item_hsn = tk.Entry(itm_box, width=12)
        self.ent_item_hsn.grid(row=2, column=1, sticky="w", pady=2, padx=5)
        self.ent_item_hsn.insert(0, "4016")

        tk.Label(itm_box, text="QTY:").grid(row=2, column=2, sticky="w", padx=5)
        self.ent_item_qty = tk.Entry(itm_box, width=10)
        self.ent_item_qty.grid(row=2, column=3, sticky="w", pady=2, padx=5)

        tk.Label(itm_box, text="Unit:").grid(row=3, column=0, sticky="w", padx=5)
        self.ent_item_unit = tk.Entry(itm_box, width=12)
        self.ent_item_unit.grid(row=3, column=1, sticky="w", pady=2, padx=5)
        self.ent_item_unit.insert(0, "Nos")

        tk.Label(itm_box, text="Rate (Rs.):").grid(row=3, column=2, sticky="w", padx=5)
        self.ent_item_rate = tk.Entry(itm_box, width=10)
        self.ent_item_rate.grid(row=3, column=3, sticky="w", pady=2, padx=5)

        self.btn_add_item = tk.Button(itm_box, text="Add Product Item Row", bg="#4F81BD", fg="white", font=("Arial", 9, "bold"))
        self.btn_add_item.grid(row=4, column=3, pady=5, sticky="e", padx=5)

        # --- THE ITEM LINE DETAILS GRID VIEW ---
        table_shell = tk.Frame(self.right_col)
        table_shell.pack(fill="both", expand=True, pady=5)

        cols = ("idx", "desc", "hsn", "qty", "rate", "amt")
        self.tree = ttk.Treeview(table_shell, columns=cols, show="headings", height=7)
        self.tree.pack(side="left", fill="both", expand=True)

        self.tree.heading("idx", text="#")
        self.tree.heading("desc", text="Description")
        self.tree.heading("hsn", text="HSN")
        self.tree.heading("qty", text="QTY")
        self.tree.heading("rate", text="Rate")
        self.tree.heading("amt", text="Amount")

        self.tree.column("idx", width=35, anchor="center")
        self.tree.column("desc", width=240, anchor="w")
        self.tree.column("hsn", width=65, anchor="center")
        self.tree.column("qty", width=65, anchor="center")
        self.tree.column("rate", width=75, anchor="center")
        self.tree.column("amt", width=85, anchor="e")

        scroller = ttk.Scrollbar(table_shell, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroller.set)
        scroller.pack(side="right", fill="y")

        self.btn_del_item = tk.Button(self.right_col, text="Delete Item Row", bg="#C00000", fg="white")
        self.btn_del_item.pack(anchor="w", pady=2)

        # --- FINANCIAL MATH PROCESSING ZONE ---
        calc_box = tk.LabelFrame(self.right_col, text=" 4. Ledger Accounting Balance Summary ")
        calc_box.pack(fill="x", pady=5, padx=5)

        tk.Label(calc_box, text="Less Discount:").grid(row=0, column=0, sticky="w", padx=5, pady=2)
        self.ent_discount = tk.Entry(calc_box, width=12)
        self.ent_discount.grid(row=0, column=1, pady=2, padx=5)
        self.ent_discount.insert(0, "0")

        tk.Label(calc_box, text="Courier Freight:").grid(row=0, column=2, sticky="w", padx=5, pady=2)
        self.ent_courier = tk.Entry(calc_box, width=12)
        self.ent_courier.grid(row=0, column=3, pady=2, padx=5)
        self.ent_courier.insert(0, "0")

        self.lbl_ledger = tk.Label(calc_box, text="", font=("Courier", 9), justify="left", anchor="w")
        self.lbl_ledger.grid(row=1, column=0, columnspan=4, sticky="we", padx=10, pady=5)

        # --- SUBMIT FIRE TRIGGER OPERATIONS ---
        footer_btn_shell = tk.Frame(self.right_col)
        footer_btn_shell.pack(fill="x", pady=5)

        self.btn_clear = tk.Button(footer_btn_shell, text="Reset Window Fields", font=("Arial", 10), width=18)
        self.btn_clear.pack(side="left", padx=5)

        self.btn_submit = tk.Button(footer_btn_shell, text="Compile & Print PDF Invoice", bg="#228B22", fg="white", font=("Arial", 10, "bold"), width=28)
        self.btn_submit.pack(side="right", padx=5)