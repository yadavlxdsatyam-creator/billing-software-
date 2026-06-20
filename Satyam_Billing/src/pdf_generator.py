import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import src.config as cfg

def num_to_words(num):
    """Converts a numerical financial integer value reliably into written Indian words."""
    under_20 = [
        'Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten',
        'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen'
    ]
    tens = ['', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty', 'Seventy', 'Eighty', 'Ninety']
    chunks = [
        (10000000, 'Crore'), (100000, 'Lakh'), (1000, 'Thousand'), (100, 'Hundred'), 
        (90, '90'), (80, '80'), (70, '70'), (60, '60'), (50, '50'), (40, '40'), (30, '30'), (20, '20')
    ]
    
    num = int(round(num))
    if num < 20:
        return under_20[num]
        
    for value, name in chunks:
        if num >= value:
            if value >= 100:
                main_part = num_to_words(num // value)
                remainder = num % value
                rem_str = f" {num_to_words(remainder)}" if remainder > 0 else ""
                return f"{main_part} {name}{rem_str}"
            else:
                remainder = num - value
                rem_str = f" {num_to_words(remainder)}" if remainder > 0 else ""
                return f"{tens[value // 10]}{rem_str}"
    return ""

def format_words(grand_total):
    """Formats raw numerical totals neatly to standard commercial text style."""
    return f"{num_to_words(int(round(grand_total)))} Only"

def build_invoice_pdf(bill_data, items_list):
    """Compiles item and customer profiles into a crisp standard PDF Tax Invoice layout."""
    os.makedirs(cfg.INVOICE_DIR, exist_ok=True)
    
    safe_date = str(bill_data['date']).replace('/', '-')
    filename = f"Bill_{bill_data['bill_no']}_{safe_date}.pdf"
    pdf_path = os.path.join(cfg.INVOICE_DIR, filename)
    
    # Standard printable paper constraints
    doc = SimpleDocTemplate(
        pdf_path, pagesize=letter,
        rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36
    )
    
    styles = getSampleStyleSheet()
    
    # Invoice Typography Styling
    company_style = ParagraphStyle('CompName', fontName='Helvetica-Bold', fontSize=18, leading=22, alignment=1)
    header_sub = ParagraphStyle('HeadSub', fontName='Helvetica', fontSize=9, leading=13, alignment=1)
    header_tax = ParagraphStyle('HeadTax', fontName='Helvetica-Bold', fontSize=9, leading=13, alignment=1)
    
    cell_style = ParagraphStyle('Cell', fontName='Helvetica', fontSize=9, leading=13)
    cell_right = ParagraphStyle('CellR', fontName='Helvetica', fontSize=9, leading=13, alignment=2)
    cell_center = ParagraphStyle('CellC', fontName='Helvetica', fontSize=9, leading=13, alignment=1)
    
    cell_bold = ParagraphStyle('CellB', fontName='Helvetica-Bold', fontSize=9, leading=13)
    cell_bold_right = ParagraphStyle('CellBR', fontName='Helvetica-Bold', fontSize=9, leading=13, alignment=2)
    
    story = []
    
    # --- 1. HEADER BRANDING ---
    story.append(Paragraph("<b>TAX INVOICE</b>", ParagraphStyle('TaxTitle', fontName='Helvetica-Bold', fontSize=11, alignment=1, spaceAfter=4)))
    story.append(Paragraph(cfg.COMPANY_NAME, company_style))
    story.append(Paragraph(cfg.COMPANY_ADDRESS, header_sub))
    story.append(Paragraph(f"Cell: {cfg.COMPANY_CELL}  |  Email: {cfg.COMPANY_EMAIL}  |  Website: {cfg.COMPANY_WEBSITE}", header_sub))
    story.append(Paragraph(f"GSTIN: {cfg.COMPANY_GSTIN}  |  PAN: {cfg.COMPANY_PAN}  |  State Code: {cfg.COMPANY_STATE_CODE}", header_tax))
    story.append(Spacer(1, 12))
    
    # --- 2. META DATA DETAILS GRID BLOCK ---
    meta_left = (
        f"<b>Invoice No:</b> {bill_data['bill_no']}<br/>"
        f"<b>Date:</b> {bill_data['date']}<br/>"
        f"<b>Challan No:</b> {bill_data['challan'] or '—'}<br/>"
        f"<b>E-Way Bill No:</b> {bill_data['eway'] or '—'}"
    )
    meta_right = (
        f"<b>Billed To (Customer):</b><br/>"
        f"<b>{bill_data['cust_name']}</b><br/>"
        f"{bill_data['cust_addr']}<br/>"
        f"<b>GSTIN:</b> {bill_data['cust_gst'] or '—'}<br/>"
        f"<b>State Code:</b> {bill_data['cust_state']}"
    )
    
    meta_table_data = [
        [Paragraph(meta_left, cell_style), Paragraph(meta_right, cell_style)]
    ]
    meta_table = Table(meta_table_data, colWidths=[220, 320])
    meta_table.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 1, colors.black),
        ('LINEBEFORE', (1,0), (1,0), 1, colors.black),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 10))
    
    # --- 3. BREAKDOWN LEDGER GRAPH GRID ---
    grid_rows = [[
        Paragraph("<b>#</b>", cell_center),
        Paragraph("<b>Description of Goods</b>", cell_bold),
        Paragraph("<b>HSN</b>", cell_center),
        Paragraph("<b>QTY</b>", cell_center),
        Paragraph("<b>Rate (Rs.)</b>", cell_bold_right),
        Paragraph("<b>Amount (Rs.)</b>", cell_bold_right)
    ]]
    
    for idx, itm in enumerate(items_list, 1):
        grid_rows.append([
            Paragraph(str(idx), cell_center),
            Paragraph(itm['desc'], cell_style),
            Paragraph(itm['hsn'] or '—', cell_center),
            Paragraph(f"{itm['qty']} {itm['unit']}", cell_center),
            Paragraph(f"{float(itm['rate']):,.2f}", cell_right),
            Paragraph(f"{float(itm['amount']):,.2f}", cell_right)
        ])
        
    # Standardized frame pad lines buffer
    while len(grid_rows) < 12:
        grid_rows.append([Paragraph("", cell_style)] * 6)
        
    items_table = Table(grid_rows, colWidths=[30, 250, 50, 60, 70, 80])
    items_table.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 1, colors.black),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.lightgrey),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F2F2F2")),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(items_table)
    story.append(Spacer(1, 10))
    
    # --- 4. FINANCIAL MATH CALCULATOR PROCESSORS ---
    discount = float(bill_data.get('discount', 0) or 0)
    courier = float(bill_data.get('courier', 0) or 0)
    raw_item_sum = sum(float(i['amount']) for i in items_list)
    sub_total = raw_item_sum - discount + courier
    
    is_interstate = str(bill_data['cust_state']).strip()[:2] != "27"
    if is_interstate:
        cgst, sgst, igst = 0.0, 0.0, sub_total * 0.18
    else:
        cgst, sgst, igst = sub_total * 0.09, sub_total * 0.09, 0.0
        
    post_tax_sum = sub_total + cgst + sgst + igst
    grand_total = round(post_tax_sum)
    round_off = grand_total - post_tax_sum
    
    words_string = format_words(grand_total)
    
    # --- 5. ACCOUNTING BANKING SUMMARY MATRIX ---
    bank_text = (
        f"<b>Bank Details for Payment:</b><br/>"
        f"Bank Name: {cfg.BANK_NAME}<br/>"
        f"Branch: {cfg.BANK_BRANCH}<br/>"
        f"Account No: {cfg.BANK_ACCOUNT_NO}<br/>"
        f"IFSC Code: {cfg.BANK_IFSC}"
    )
    
    totals_labels = (
        f"Total Item Amount:<br/>"
        f"Less: Discount:<br/>"
        f"Plus: Courier Charges:<br/>"
        f"Sub Total:<br/>"
        f"Plus: CGST (9%):<br/>"
        f"Plus: SGST (9%):<br/>"
        f"Plus: IGST (18%):<br/>"
        f"Round Off:<br/>"
        f"<b>Grand Total:</b>"
    )
    totals_values = (
        f"Rs. {raw_item_sum:,.2f}<br/>"
        f"Rs. {discount:,.2f}<br/>"
        f"Rs. {courier:,.2f}<br/>"
        f"Rs. {sub_total:,.2f}<br/>"
        f"Rs. {cgst:,.2f}<br/>"
        f"Rs. {sgst:,.2f}<br/>"
        f"Rs. {igst:,.2f}<br/>"
        f"Rs. {round_off:+,.2f}<br/>"
        f"<b>Rs. {grand_total:,.2f}</b>"
    )
    
    footer_data = [
        [
            Paragraph(bank_text, cell_style), 
            Paragraph(totals_labels, cell_style), 
            Paragraph(totals_values, cell_right)
        ],
        [
            Paragraph(f"<b>Rupees in Words:</b><br/><i>{words_string}</i>", cell_style), 
            Paragraph("<br/><br/><b>For Satyam Polytech</b><br/><br/><br/>Authorized Signatory / Proprietor", ParagraphStyle('Sign', fontName='Helvetica', fontSize=9, alignment=2)),
            Paragraph("", cell_style)
        ]
    ]
    
    footer_table = Table(footer_data, colWidths=[260, 140, 140])
    footer_table.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 1, colors.black),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('PADDING', (0,0), (-1,-1), 8),
        ('LINEBELOW', (0,0), (-1,0), 0.5, colors.black),
        ('LINEBEFORE', (1,0), (1,0), 0.5, colors.black),
        ('SPAN', (1,1), (2,1)),
    ]))
    story.append(footer_table)
    
    doc.build(story)
    return pdf_path, grand_total