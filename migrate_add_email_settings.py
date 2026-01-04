"""
Migration script to add email notification settings to app_settings table
Run this script to add email notification fields to existing databases
"""
import os
import sys
from sqlalchemy import text

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app
from extensions import db

def migrate():
    """Add email notification settings columns to app_settings table"""
    with app.app_context():
        try:
            # Check if columns already exist
            inspector = db.inspect(db.engine)
            columns = [col['name'] for col in inspector.get_columns('app_settings')]
            
            new_columns = {
                'email_notifications_enabled': 'BOOLEAN DEFAULT 1',
                'email_send_welcome': 'BOOLEAN DEFAULT 1',
                'email_send_payment_confirmation': 'BOOLEAN DEFAULT 1',
                'email_send_loan_approval': 'BOOLEAN DEFAULT 1',
                'email_from_name': 'VARCHAR(100) DEFAULT "EduVeg"',
                'email_from_address': 'VARCHAR(120)',
                'email_reply_to': 'VARCHAR(120)'
            }
            
            added_columns = []
            for col_name, col_def in new_columns.items():
                if col_name not in columns:
                    try:
                        # SQLite syntax
                        if 'sqlite' in str(db.engine.url):
                            db.session.execute(text(f'ALTER TABLE app_settings ADD COLUMN {col_name} {col_def}'))
                        else:
                            # PostgreSQL/MySQL syntax
                            db.session.execute(text(f'ALTER TABLE app_settings ADD COLUMN {col_name} {col_def}'))
                        added_columns.append(col_name)
                        print(f'✓ Added column: {col_name}')
                    except Exception as e:
                        print(f'✗ Error adding column {col_name}: {str(e)}')
                else:
                    print(f'→ Column {col_name} already exists, skipping')
            
            if added_columns:
                db.session.commit()
                print(f'\n✓ Successfully added {len(added_columns)} email notification columns')
                
                # Set default values for existing records
                try:
                    db.session.execute(text("""
                        UPDATE app_settings 
                        SET email_from_name = 'EduVeg',
                            email_from_address = 'noreply@eduveg.com',
                            email_reply_to = 'support@eduveg.com'
                        WHERE email_from_name IS NULL OR email_from_address IS NULL
                    """))
                    db.session.commit()
                    print('✓ Set default email values for existing records')
                except Exception as e:
                    print(f'⚠ Warning: Could not set default values: {str(e)}')
            else:
                print('\n✓ All email notification columns already exist')
                
        except Exception as e:
            db.session.rollback()
            print(f'\n✗ Migration failed: {str(e)}')
            raise

if __name__ == '__main__':
    print('Starting email notification settings migration...')
    print('=' * 60)
    migrate()
    print('=' * 60)
    print('Migration completed!')

