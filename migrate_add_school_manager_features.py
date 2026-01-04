"""
Migration script to add school manager portal features
Adds SchoolRegistration model, school approval fields to Loan, and new AppSettings fields
"""
import sqlite3
import os
from datetime import datetime

def migrate_database():
    """Add new columns and tables for school manager features"""
    # Get database path
    instance_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'instance')
    db_path = os.path.join(instance_path, 'eduveg.db')
    
    if not os.path.exists(db_path):
        print("Database not found. Please run the application first to create the database.")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        print("Starting migration...")
        
        # Check if school_registrations table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='school_registrations'")
        if not cursor.fetchone():
            print("Creating school_registrations table...")
            cursor.execute("""
                CREATE TABLE school_registrations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    school_id INTEGER NOT NULL,
                    user_id INTEGER NOT NULL,
                    amount NUMERIC(10, 2) NOT NULL,
                    payment_method VARCHAR(50),
                    transaction_reference VARCHAR(100) UNIQUE,
                    status VARCHAR(20) DEFAULT 'pending',
                    paid_at DATETIME,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (school_id) REFERENCES schools(id),
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            """)
            print("✓ Created school_registrations table")
        else:
            print("✓ school_registrations table already exists")
        
        # Check if loan columns exist
        cursor.execute("PRAGMA table_info(loans)")
        columns = [col[1] for col in cursor.fetchall()]
        
        if 'school_approval_date' not in columns:
            print("Adding school_approval_date to loans table...")
            cursor.execute("ALTER TABLE loans ADD COLUMN school_approval_date DATETIME")
            print("✓ Added school_approval_date column")
        else:
            print("✓ school_approval_date column already exists")
        
        if 'school_approved_by' not in columns:
            print("Adding school_approved_by to loans table...")
            cursor.execute("ALTER TABLE loans ADD COLUMN school_approved_by INTEGER")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_loans_school_approved_by ON loans(school_approved_by)")
            print("✓ Added school_approved_by column")
        else:
            print("✓ school_approved_by column already exists")
        
        # Check if app_settings columns exist
        cursor.execute("PRAGMA table_info(app_settings)")
        settings_columns = [col[1] for col in cursor.fetchall()]
        
        if 'school_registration_fee' not in settings_columns:
            print("Adding school_registration_fee to app_settings table...")
            cursor.execute("ALTER TABLE app_settings ADD COLUMN school_registration_fee NUMERIC(10, 2) DEFAULT 10000.00")
            print("✓ Added school_registration_fee column")
        else:
            print("✓ school_registration_fee column already exists")
        
        if 'school_admin_can_approve_loans' not in settings_columns:
            print("Adding school_admin_can_approve_loans to app_settings table...")
            cursor.execute("ALTER TABLE app_settings ADD COLUMN school_admin_can_approve_loans BOOLEAN DEFAULT 1")
            print("✓ Added school_admin_can_approve_loans column")
        else:
            print("✓ school_admin_can_approve_loans column already exists")
        
        if 'school_admin_can_view_parents' not in settings_columns:
            print("Adding school_admin_can_view_parents to app_settings table...")
            cursor.execute("ALTER TABLE app_settings ADD COLUMN school_admin_can_view_parents BOOLEAN DEFAULT 1")
            print("✓ Added school_admin_can_view_parents column")
        else:
            print("✓ school_admin_can_view_parents column already exists")
        
        # Update existing loans status if needed (change 'pending' to allow 'school_approved')
        # This is handled by the model, no migration needed
        
        conn.commit()
        print("\n✓ Migration completed successfully!")
        
    except Exception as e:
        conn.rollback()
        print(f"\n✗ Migration failed: {str(e)}")
        raise
    finally:
        conn.close()

if __name__ == '__main__':
    migrate_database()

