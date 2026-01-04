"""
Migration script to add initial payment fields to database
Adds:
- initial_loan_payment_percentage to app_settings
- initial_payment_required, initial_payment_paid, initial_payment_date to loans
"""
from app import app, db
from models import AppSettings, Loan
from sqlalchemy import text, inspect

def column_exists(table_name, column_name):
    """Check if a column exists in a table"""
    inspector = inspect(db.engine)
    columns = [col['name'] for col in inspector.get_columns(table_name)]
    return column_name in columns

def migrate():
    """Add initial payment fields to database"""
    with app.app_context():
        try:
            print("=" * 60)
            print("Migration: Adding Initial Payment Fields")
            print("=" * 60)
            
            # Check and add initial_loan_payment_percentage to app_settings
            print("\n1. Checking app_settings table...")
            if column_exists('app_settings', 'initial_loan_payment_percentage'):
                print("   [OK] Column 'initial_loan_payment_percentage' already exists")
            else:
                print("   [ADD] Adding 'initial_loan_payment_percentage' column...")
                db.session.execute(text("""
                    ALTER TABLE app_settings 
                    ADD COLUMN initial_loan_payment_percentage NUMERIC(5, 2) DEFAULT 30.00
                """))
                db.session.commit()
                
                # Update existing settings with default value
                try:
                    settings = AppSettings.get_settings()
                    if settings and (settings.initial_loan_payment_percentage is None or settings.initial_loan_payment_percentage == 0):
                        settings.initial_loan_payment_percentage = 30.00
                        db.session.commit()
                except Exception as e:
                    print(f"   [WARN] Could not update default value: {e}")
                
                print("   [OK] Column 'initial_loan_payment_percentage' added successfully")
            
            # Check and add initial payment fields to loans table
            print("\n2. Checking loans table...")
            
            # Check initial_payment_required
            if column_exists('loans', 'initial_payment_required'):
                print("   [OK] Column 'initial_payment_required' already exists")
            else:
                print("   [ADD] Adding 'initial_payment_required' column...")
                db.session.execute(text("""
                    ALTER TABLE loans 
                    ADD COLUMN initial_payment_required NUMERIC(10, 2) DEFAULT 0.00
                """))
                db.session.commit()
                print("   [OK] Column 'initial_payment_required' added successfully")
            
            # Check initial_payment_paid
            if column_exists('loans', 'initial_payment_paid'):
                print("   [OK] Column 'initial_payment_paid' already exists")
            else:
                print("   [ADD] Adding 'initial_payment_paid' column...")
                db.session.execute(text("""
                    ALTER TABLE loans 
                    ADD COLUMN initial_payment_paid NUMERIC(10, 2) DEFAULT 0.00
                """))
                db.session.commit()
                print("   [OK] Column 'initial_payment_paid' added successfully")
            
            # Check initial_payment_date
            if column_exists('loans', 'initial_payment_date'):
                print("   [OK] Column 'initial_payment_date' already exists")
            else:
                print("   [ADD] Adding 'initial_payment_date' column...")
                db.session.execute(text("""
                    ALTER TABLE loans 
                    ADD COLUMN initial_payment_date DATETIME
                """))
                db.session.commit()
                print("   [OK] Column 'initial_payment_date' added successfully")
            
            print("\n" + "=" * 60)
            print("[SUCCESS] Migration completed successfully!")
            print("=" * 60)
            print("\nThe database schema has been updated with initial payment fields.")
            print("You can now use the initial payment feature.")
            
        except Exception as e:
            db.session.rollback()
            print(f"\n[ERROR] Migration failed: {str(e)}")
            print("Please check the error and try again.")
            import traceback
            traceback.print_exc()
            raise

if __name__ == '__main__':
    migrate()

