"""
Clear all data from the database while preserving the schema
This script removes all test data to prepare for production deployment
"""
from app import app, db
from models import (
    Payment, LoanPenalty, UserReward, UserCreditScore,
    Loan, ServiceFee, Student, School, ClassLevel, User, AppSettings
)

def clear_all_data():
    """Clear all data from all tables while preserving the schema"""
    with app.app_context():
        try:
            print("Starting database cleanup...")
            print("-" * 50)
            
            # Disable foreign key constraints temporarily (SQLite)
            db.session.execute(db.text("PRAGMA foreign_keys=OFF"))
            
            # Delete data in order to respect foreign key constraints
            # Start with tables that have foreign keys
            
            # 1. Payments (references Loans)
            payment_count = Payment.query.count()
            Payment.query.delete()
            print(f"✓ Deleted {payment_count} payment records")
            
            # 2. Loan Penalties (references Loans)
            penalty_count = LoanPenalty.query.count()
            LoanPenalty.query.delete()
            print(f"✓ Deleted {penalty_count} loan penalty records")
            
            # 3. User Rewards (references Users)
            reward_count = UserReward.query.count()
            UserReward.query.delete()
            print(f"✓ Deleted {reward_count} user reward records")
            
            # 4. User Credit Scores (references Users)
            credit_score_count = UserCreditScore.query.count()
            UserCreditScore.query.delete()
            print(f"✓ Deleted {credit_score_count} user credit score records")
            
            # 5. Loans (references Users, Students, Schools)
            loan_count = Loan.query.count()
            Loan.query.delete()
            print(f"✓ Deleted {loan_count} loan records")
            
            # 6. Service Fees (references Users)
            service_fee_count = ServiceFee.query.count()
            ServiceFee.query.delete()
            print(f"✓ Deleted {service_fee_count} service fee records")
            
            # 7. Students (references Users, Schools, ClassLevels)
            student_count = Student.query.count()
            Student.query.delete()
            print(f"✓ Deleted {student_count} student records")
            
            # 8. Schools (references Users)
            school_count = School.query.count()
            School.query.delete()
            print(f"✓ Deleted {school_count} school records")
            
            # 9. Class Levels (no dependencies, but referenced by Students)
            class_level_count = ClassLevel.query.count()
            ClassLevel.query.delete()
            print(f"✓ Deleted {class_level_count} class level records")
            
            # 10. Users (references nothing, but other tables reference it)
            user_count = User.query.count()
            User.query.delete()
            print(f"✓ Deleted {user_count} user records")
            
            # 11. App Settings (optional - you may want to keep default settings)
            # Uncomment the next 3 lines if you want to clear app settings too
            # settings_count = AppSettings.query.count()
            # AppSettings.query.delete()
            # print(f"✓ Deleted {settings_count} app settings records")
            
            # Re-enable foreign key constraints
            db.session.execute(db.text("PRAGMA foreign_keys=ON"))
            
            # Commit all deletions
            db.session.commit()
            
            print("-" * 50)
            print("✓ Database cleanup completed successfully!")
            print("✓ All data has been removed while preserving the database structure")
            print("\nNote: The database schema is intact. You can now:")
            print("  1. Run 'python init_db.py' to recreate the admin user")
            print("  2. Deploy to production with a clean database")
            
        except Exception as e:
            db.session.rollback()
            print(f"✗ Error occurred during cleanup: {str(e)}")
            print("Rolling back changes...")
            raise

if __name__ == '__main__':
    import sys
    
    # Safety confirmation
    print("=" * 60)
    print("WARNING: This will DELETE ALL DATA from the database!")
    print("=" * 60)
    print("\nThis action cannot be undone.")
    print("The database structure will be preserved, but all data will be lost.")
    
    response = input("\nAre you sure you want to continue? (yes/no): ").strip().lower()
    
    if response == 'yes':
        clear_all_data()
    else:
        print("\nOperation cancelled. No changes were made.")
        sys.exit(0)

