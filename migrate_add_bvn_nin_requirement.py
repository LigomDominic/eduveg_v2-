"""
Migration script to add require_bvn_nin_on_signup field to database
"""
from app import app, db
from models import AppSettings
from sqlalchemy import text, inspect

def column_exists(table_name, column_name):
    """Check if a column exists in a table"""
    inspector = inspect(db.engine)
    columns = [col['name'] for col in inspector.get_columns(table_name)]
    return column_name in columns

def migrate():
    """Add require_bvn_nin_on_signup field to database"""
    with app.app_context():
        try:
            print("=" * 60)
            print("Migration: Adding BVN/NIN Requirement Setting")
            print("=" * 60)
            
            # Check and add require_bvn_nin_on_signup to app_settings
            print("\n1. Checking app_settings table...")
            if column_exists('app_settings', 'require_bvn_nin_on_signup'):
                print("   [OK] Column 'require_bvn_nin_on_signup' already exists")
            else:
                print("   [ADD] Adding 'require_bvn_nin_on_signup' column...")
                db.session.execute(text("""
                    ALTER TABLE app_settings 
                    ADD COLUMN require_bvn_nin_on_signup BOOLEAN DEFAULT 1
                """))
                db.session.commit()
                
                # Update existing settings with default value (True = required)
                settings = AppSettings.get_settings()
                if settings and getattr(settings, 'require_bvn_nin_on_signup', None) is None:
                    settings.require_bvn_nin_on_signup = True
                    db.session.commit()
                
                print("   [OK] Column 'require_bvn_nin_on_signup' added successfully")
            
            print("\n" + "=" * 60)
            print("[SUCCESS] Migration completed successfully!")
            print("=" * 60)
            print("\nThe database schema has been updated with BVN/NIN requirement setting.")
            print("Default value is set to True (required). Admins can change this in Settings.")
            
        except Exception as e:
            db.session.rollback()
            print(f"\n[ERROR] Migration failed: {str(e)}")
            print("Please check the error and try again.")
            import traceback
            traceback.print_exc()
            raise

if __name__ == '__main__':
    migrate()

