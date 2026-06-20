import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from src.config import EXCEL_PATH

def log_to_excel(bill_no, date_str, customer_name, gross_total):
    """Logs a new bill entry to the Excel tracker ledger with a default pending status."""
    # Ensure directories exist
    os.makedirs(os.path.dirname(EXCEL_PATH), exist_ok=True)
    
    # Check if the spreadsheet workbook already exists
    if os.path.exists(EXCEL_PATH):
        wb = openpyxl.load_workbook(EXCEL_PATH)
        ws = wb.active
    else:
        # Create a fresh workbook if it does not exist
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Payment Ledger"
        
        # Define clean columns for tracking accounts receivable
        headers = ["Bill No", "Date", "Customer Name", "Total Amount (Rs.)", "Payment Status"]
        ws.append(headers)
        
        # Apply professional styling to headers
        header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        header_align = Alignment(horizontal="center", vertical="center")
        
        for col_num in range(1, 6):
            cell = ws.cell(row=1, column=col_num)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_align

    # Add the new row payload data
    new_row = [str(bill_no), str(date_str), str(customer_name), float(gross_total), "Pending"]
    ws.append(new_row)
    
    # Format the look of the newly appended row
    last_row_idx = ws.max_row
    
    thin_border = Border(
        left=Side(style='thin', color='D9D9D9'),
        right=Side(style='thin', color='D9D9D9'),
        top=Side(style='thin', color='D9D9D9'),
        bottom=Side(style='thin', color='D9D9D9')
    )
    
    # Align and style specific cells
    ws.cell(row=last_row_idx, column=1).alignment = Alignment(horizontal="center") # Bill No
    ws.cell(row=last_row_idx, column=2).alignment = Alignment(horizontal="center") # Date
    ws.cell(row=last_row_idx, column=3).alignment = Alignment(horizontal="left")   # Name
    
    amount_cell = ws.cell(row=last_row_idx, column=4)
    amount_cell.alignment = Alignment(horizontal="right")
    amount_cell.number_format = '#,##0.00'                                         # Currency Formatting
    
    status_cell = ws.cell(row=last_row_idx, column=5)
    status_cell.alignment = Alignment(horizontal="center")
    status_cell.font = Font(bold=True, color="9C0006")                             # Red font for Pending
    status_cell.fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid") # Light red background

    # Adjust individual column widths so everything fits perfectly without cutting text
    for col in ws.columns:
        max_len = max(len(str(cell.value or '')) for cell in col)
        col_letter = openpyxl.utils.get_column_letter(col[0].column)
        ws.column_dimensions[col_letter].width = max(max_len + 4, 12)

    # Save and close file handles securely
    wb.save(EXCEL_PATH)
    wb.close()