import tkinter as tk
from tkinter import messagebox

class UILogic:
    def wire_events(self):
        """Attaches behavioral events to visual layout items."""
        self.btn_add_item.config(command=self.add_item_to_grid)
        self.btn_del_item.config(command=self.delete_selected_item)
        self.btn_clear.config(command=self.clear_all)
        self.btn_submit.config(command=self.process_final_bill)
        
        self.ent_cust_name.bind("<KeyRelease>", self.on_customer_key)
        self.cust_box.bind("<<ListboxSelect>>", self.on_customer_select)
        
        self.ent_item_desc.bind("<KeyRelease>", self.on_product_key)
        self.prod_box.bind("<<ListboxSelect>>", self.on_product_select)
        
        self.ent_discount.bind("<KeyRelease>", lambda e: self.refresh_totals())
        self.ent_courier.bind("<KeyRelease>", lambda e: self.refresh_totals())

    def on_customer_key(self, event):
        from src.database import search_customers
        query = self.ent_cust_name.get()
        if len(query) < 2:
            self.cust_box.pack_forget()
            return
        matches = search_customers(query)
        self.cust_box.delete(0, tk.END)
        if matches:
            self.cust_box.pack(fill="x", padx=5, pady=2)
            self.customer_matches_cache = matches
            for m in matches:
                self.cust_box.insert(tk.END, m[0])
        else:
            self.cust_box.pack_forget()

    def on_customer_select(self, event):
        if not self.cust_box.curselection():
            return
        idx = self.cust_box.curselection()[0]
        data = self.customer_matches_cache[idx]
        
        self.ent_cust_name.delete(0, tk.END)
        self.ent_cust_name.insert(0, data[0])
        
        self.txt_cust_addr.delete("1.0", tk.END)
        self.txt_cust_addr.insert("1.0", data[1])
        
        self.ent_cust_gst.delete(0, tk.END)
        self.ent_cust_gst.insert(0, data[2])
        
        self.ent_cust_state.delete(0, tk.END)
        self.ent_cust_state.insert(0, data[3])
        
        self.cust_box.pack_forget()

    def on_product_key(self, event):
        from src.database import search_products
        query = self.ent_item_desc.get()
        if len(query) < 2:
            self.prod_box.grid_remove()
            return
        matches = search_products(query)
        self.prod_box.delete(0, tk.END)
        if matches:
            self.prod_box.grid()
            self.product_matches_cache = matches
            for m in matches:
                self.prod_box.insert(tk.END, f"{m[0]} [Rate: {m[2]}]")
        else:
            self.prod_box.grid_remove()

    def on_product_select(self, event):
        if not self.prod_box.curselection():
            return
        idx = self.prod_box.curselection()[0]
        data = self.product_matches_cache[idx]
        
        self.ent_item_desc.delete(0, tk.END)
        self.ent_item_desc.insert(0, data[0])
        
        self.ent_item_hsn.delete(0, tk.END)
        self.ent_item_hsn.insert(0, data[1])
        
        self.ent_item_rate.delete(0, tk.END)
        self.ent_item_rate.insert(0, f"{data[2]:.2f}")
        
        self.prod_box.grid_remove()

    def add_item_to_grid(self):
        desc = self.ent_item_desc.get().strip()
        hsn = self.ent_item_hsn.get().strip()
        qty_str = self.ent_item_qty.get().strip()
        unit = self.ent_item_unit.get().strip()
        rate_str = self.ent_item_rate.get().strip()
        
        if not desc or not qty_str or not rate_str:
            messagebox.showerror("Error", "Fill description, quantity, and rate columns!")
            return
        try:
            qty = float(qty_str)
            rate = float(rate_str)
            amt = qty * rate
        except ValueError:
            messagebox.showerror("Error", "Quantity and Rate must be valid numbers!")
            return
            
        item_node = {"desc": desc, "hsn": hsn, "qty": qty_str, "unit": unit, "rate": rate_str, "amount": amt}
        self.items_list.append(item_node)
        self.reload_grid_view()
        
        self.ent_item_desc.delete(0, tk.END)
        self.ent_item_qty.delete(0, tk.END)
        self.ent_item_rate.delete(0, tk.END)
        self.refresh_totals()

    def reload_grid_view(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for i, item in enumerate(self.items_list, 1):
            self.tree.insert("", tk.END, values=(i, item['desc'], item['hsn'], f"{item['qty']} {item['unit']}", f"{float(item['rate']):.2f}", f"{item['amount']:.2f}"))

    def delete_selected_item(self):
        selected = self.tree.selection()
        if not selected:
            return
        idx = self.tree.index(selected[0])
        del self.items_list[idx]
        self.reload_grid_view()
        self.refresh_totals()

    def refresh_totals(self):
        item_sum = sum(float(i['amount']) for i in self.items_list)
        try: discount = float(self.ent_discount.get() or 0)
        except ValueError: discount = 0.0
        try: courier = float(self.ent_courier.get() or 0)
        except ValueError: courier = 0.0
            
        sub_total = item_sum - discount + courier
        state_str = self.ent_cust_state.get().strip()
        
        if state_str[:2] != "27":
            cgst, sgst, igst = 0.0, 0.0, sub_total * 0.18
        else:
            cgst, sgst, igst = sub_total * 0.09, sub_total * 0.09, 0.0
            
        post_tax = sub_total + cgst + sgst + igst
        grand = round(post_tax)
        roff = grand - post_tax
        
        summary_str = (
            f"Items Base: Rs. {item_sum:10.2f} | Discount: Rs. {discount:10.2f} | Courier: Rs. {courier:10.2f}\n"
            f"Sub-Total:  Rs. {sub_total:10.2f} | CGST 9%:  Rs. {cgst:10.2f} | SGST 9%:  Rs. {sgst:10.2f}\n"
            f"IGST 18%:   Rs. {igst:10.2f} | RoundOff: Rs. {roff:10.2f} | GRAND TOTAL: Rs. {grand:.2f}"
        )
        self.lbl_ledger.config(text=summary_str)