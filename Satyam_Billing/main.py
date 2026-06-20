from src.database import init_db
from src.gui import BillingApp

if __name__ == "__main__":
    # Ensure local memory tables exist
    init_db()
    
    # Launch main application workspace loop
    app = BillingApp()
    app.mainloop()