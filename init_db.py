"""
Initialize database and create admin user
"""
from app import app, db
from models import User
from werkzeug.security import generate_password_hash

def init_database():
    """Initialize database tables and create admin user"""
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created successfully!")
        
        # Create admin user if it doesn't exist
        admin = User.query.filter_by(email='admin@eduveg.com').first()
        if not admin:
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
            print("Admin user created successfully!")
            print("Email: admin@eduveg.com")
            print("Password: admin123")
            print("\n⚠️  IMPORTANT: Change the admin password after first login!")
        else:
            print("Admin user already exists.")

if __name__ == '__main__':
    init_database()

