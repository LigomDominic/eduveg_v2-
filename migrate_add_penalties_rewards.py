"""
Migration script to add penalties and rewards tables
"""
from app import app, db
from models import LoanPenalty, UserReward, UserCreditScore

def migrate():
    """Create penalties and rewards tables"""
    with app.app_context():
        try:
            # Create tables
            db.create_all()
            print("✓ Tables created successfully")
            
            # Verify tables exist
            from sqlalchemy import inspect
            inspector = inspect(db.engine)
            tables = inspector.get_table_names()
            
            required_tables = ['loan_penalties', 'user_rewards', 'user_credit_scores']
            for table in required_tables:
                if table in tables:
                    print(f"✓ Table '{table}' exists")
                else:
                    print(f"✗ Table '{table}' not found")
            
            print("\nMigration completed successfully!")
            
        except Exception as e:
            print(f"Error during migration: {str(e)}")
            db.session.rollback()
            raise

if __name__ == '__main__':
    migrate()

