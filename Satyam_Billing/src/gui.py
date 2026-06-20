import os
import tkinter as tk
from tkinter import messagebox
from src.gui_parts import UIStructure
from src.gui_logic import UILogic

class BillingApp(tk.Tk, UIStructure, UILogic):
    def __init__(self):
        super().__init__()
        self.title("Satyam Polytech - Smart Billing Workspace")
        self.geometry("1100x700")
        
        # Core active lists & cache variables
        self.items_list = []
        self.customer_matches_cache = []
        self.product_matches_cache = []
        
        # Load parts and wire them together
        self.setup_ui(self)
        self.wire_events()
        self.refresh_totals()

    def clear_all(self):
        """Resets all fields back to blank or default profiles."""
        self.ent_bill_no.delete(0, tk.END)
        self.ent_challan.delete(0, tk.END)
        self.ent_eway.delete(0, tk.END)
        self.ent_cust_name.delete(0, tk.END)
        self.txt_cust_addr.delete("1.0", tk.END)
        self.ent_cust_gst.delete(0, tk.END)
        self.items_list.clear()
        self.reload_grid_view()
        self.refresh_totals()

    def process_final_bill(self):
        """Runs compilation step, records file inputs, logs ledger, and updates lookups."""
        from src.pdf_generator import build_invoice_pdf
        from src.excel_tracker import log_to_excel
        from src.database import save_customer, save_product

        bill_no = self.ent_bill_no.get().strip()
        date = self.ent_date.get().strip()
        cust_name = self.ent_cust_name.get().strip()
        
        if not bill_no or not cust_name or not self.items_list:
            messagebox.showerror("Error", "Missing critical data! Ensure Bill No, Customer Name, and items are added.")
            return
            
        bill_data = {
            "bill_no": bill_no, "date": date, 
            "challan": self.ent_challan.get().strip(), "eway": self.ent_eway.get().strip(),
            "cust_name": cust_name, "cust_addr": self.txt_cust_addr.get("1.0", tk.END).strip(),
            "cust_gst": self.ent_cust_gst.get().strip(), "cust_state": self.ent_cust_state.get().strip(),
            "discount": self.ent_discount.get().strip(), "courier": self.ent_courier.get().strip()
        }
        
        # 1. Compile physical PDF print file
        pdf_path, final_gross = build_invoice_pdf(bill_data, self.items_list)
        
        # 2. Append ledger tracking line row to Excel
        log_to_excel(bill_no, date, cust_name, final_gross)
        
        # 3. Commit profile parameters to lookup history banks
        save_customer(cust_name, bill_data['cust_addr'], bill_data['cust_gst'], bill_data['cust_state'])
        for itm in self.items_list:
            save_product(itm['desc'], itm['hsn'], itm['rate'])
            
        messagebox.showinfo("Success", f"Invoice Processed Successfully!\n\nPDF Saved: {os.path.basename(pdf_path)}\nLogged to payment ledger!")
        self.clear_all()