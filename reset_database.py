"""
Reset database - Delete and recreate the database file
This is a cleaner approach for SQLite databases
"""
import os
from app import app, db
from models import User, AppSettings, ClassLevel
from werkzeug.security import generate_password_hash

def reset_database():
    """Delete the database file and recreate it with empty tables"""
    with app.app_context():
        try:
            # Get database path
            db_uri = app.config['SQLALCHEMY_DATABASE_URI']
            
            # Extract file path from SQLite URI
            if db_uri.startswith('sqlite:///'):
                db_path = db_uri.replace('sqlite:///', '')
                # Handle absolute paths on Windows
                if db_path.startswith('/'):
                    db_path = db_path[1:]
            else:
                # For other database types, we can't just delete the file
                print("Error: This script only works with SQLite databases")
                return
            
            print("=" * 60)
            print("Database Reset Script")
            print("=" * 60)
            print(f"\nDatabase location: {db_path}")
            
            # Check if database file exists
            if os.path.exists(db_path):
                file_size = os.path.getsize(db_path)
                print(f"Current database size: {file_size:,} bytes")
                
                # Delete the database file
                os.remove(db_path)
                print("✓ Old database file deleted")
            else:
                print("ℹ Database file does not exist (will create new one)")
            
            # Create all tables
            db.create_all()
            print("✓ Database tables created")
            
            # Create default admin user
            admin = User(
                email='admin@eduveg.com',
                full_name='System Administrator',
                phone='+2348000000000',
                role='admin',
                is_active=True
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("✓ Default admin user created")
            print("\nAdmin credentials:")
            print("  Email: admin@eduveg.com")
            print("  Password: admin123")
            print("\n⚠️  IMPORTANT: Change the admin password immediately in production!")
            
            print("\n" + "=" * 60)
            print("✓ Database reset completed successfully!")
            print("=" * 60)
            print("\nThe database is now empty and ready for production deployment.")
            
        except Exception as e:
            db.session.rollback()
            print(f"\n✗ Error occurred: {str(e)}")
            raise

if __name__ == '__main__':
    import sys
    
    # Safety confirmation
    print("\n" + "=" * 60)
    print("WARNING: This will DELETE the entire database file!")
    print("=" * 60)
    print("\nThis action will:")
    print("  1. Delete the current database file completely")
    print("  2. Create a new empty database with fresh tables")
    print("  3. Create a default admin user")
    print("\n⚠️  ALL DATA WILL BE PERMANENTLY LOST!")
    
    response = input("\nAre you sure you want to continue? (yes/no): ").strip().lower()
    
    if response == 'yes':
        reset_database()
    else:
        print("\nOperation cancelled. No changes were made.")
        sys.exit(0)

