"""
Migration script to add email message body fields to app_settings table
Run this script to add email message body fields to existing databases
"""
import os
import sys
from sqlalchemy import text

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app
from extensions import db

def migrate():
    """Add email message body columns to app_settings table"""
    with app.app_context():
        try:
            # Check if columns already exist
            inspector = db.inspect(db.engine)
            columns = [col['name'] for col in inspector.get_columns('app_settings')]
            
            new_columns = {
                'email_welcome_body': 'TEXT',
                'email_payment_confirmation_body': 'TEXT',
                'email_loan_approval_body': 'TEXT'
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
                print(f'\n✓ Successfully added {len(added_columns)} email message body columns')
            else:
                print('\n✓ All email message body columns already exist')
                
        except Exception as e:
            db.session.rollback()
            print(f'\n✗ Migration failed: {str(e)}')
            raise

if __name__ == '__main__':
    print('Starting email message body fields migration...')
    print('=' * 60)
    migrate()
    print('=' * 60)
    print('Migration completed!')

