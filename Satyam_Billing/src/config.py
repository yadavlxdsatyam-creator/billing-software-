import os

# --- CORE DIRECTORIES ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
INVOICE_DIR = os.path.join(BASE_DIR, "invoices")

# --- DATABASE & EXCEL PATHS ---
DB_PATH = os.path.join(DATA_DIR, "billing.db")
EXCEL_PATH = os.path.join(DATA_DIR, "payment_tracker.xlsx")

# --- COMPANY PROFILE INFO (SATYAM POLYTECH) ---
COMPANY_NAME = "Satyam Polytech"
COMPANY_ADDRESS = (
    "Near B.M. Chawl, Shivaji Nagar Road, Opp. Munna Medical Store, "
    "Pratap Nagar, Kurar Village, Malad (East), Mumbai - 400 097"
)
COMPANY_CELL = "9821435089 / 9223214022"
COMPANY_EMAIL = "satyampolytech@gmail.com"
COMPANY_WEBSITE = "www.satyampolytech.com"
COMPANY_STATE_CODE = "27 MAHARASHTRA"
COMPANY_GSTIN = "27AAPPY5719D1Z6"
COMPANY_PAN = "AAPPY5719D"

# --- BANKING DETAILS ---
BANK_NAME = "HDFC Bank"
BANK_BRANCH = "Fort"
BANK_ACCOUNT_NO = "003023100002426"
BANK_IFSC = "HDFCC000426"