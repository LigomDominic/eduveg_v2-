"""
Migration Runner Script for Production Deployment
This script runs all database migrations in the correct order
Safe to run multiple times - migrations check for existing columns/tables
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def run_migration(script_name, description):
    """Run a migration script and report results"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Script: {script_name}")
    print(f"{'='*60}")
    
    try:
        # Import and run the migration
        module_name = script_name.replace('.py', '')
        migration_module = __import__(module_name)
        
        # Try to find and run the migrate function
        if hasattr(migration_module, 'migrate'):
            migration_module.migrate()
        elif hasattr(migration_module, 'migrate_database'):
            migration_module.migrate_database()
        elif hasattr(migration_module, 'migrate_profile_fields'):
            migration_module.migrate_profile_fields()
        elif hasattr(migration_module, 'migrate_app_settings'):
            migration_module.migrate_app_settings()
        elif hasattr(migration_module, 'migrate_class_levels'):
            migration_module.migrate_class_levels()
        elif hasattr(migration_module, 'migrate_loan_kyc_fields'):
            migration_module.migrate_loan_kyc_fields()
        elif hasattr(migration_module, 'migrate_email_settings'):
            migration_module.migrate_email_settings()
        elif hasattr(migration_module, 'migrate_nin_bvn_kyc'):
            migration_module.migrate_nin_bvn_kyc()
        else:
            print(f"⚠ Warning: Could not find migrate function in {script_name}")
            print(f"   Skipping...")
            return False
        
        print(f"✓ {description} completed successfully")
        return True
        
    except Exception as e:
        print(f"✗ Error running {script_name}: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all migrations in order"""
    print("\n" + "="*60)
    print("EduFlex Database Migration Runner")
    print("="*60)
    print("\nThis script will run all database migrations in order.")
    print("Migrations are safe to run multiple times.")
    print("\nStarting migrations...\n")
    
    # Define migrations in order
    migrations = [
        ('migrate_app_settings', 'App Settings Table'),
        ('migrate_add_profile_fields', 'User Profile Fields'),
        ('migrate_create_class_levels', 'Class Levels'),
        ('migrate_add_class_levels', 'Class Levels Data'),
        ('migrate_add_loan_kyc_fields', 'Loan KYC Fields'),
        ('migrate_add_email_settings', 'Email Settings'),
        ('migrate_add_email_message_bodies', 'Email Message Bodies'),
        ('migrate_add_nin_bvn_kyc', 'NIN/BVN KYC Fields'),
        ('migrate_add_initial_payment', 'Initial Loan Payment'),
        ('migrate_add_bvn_nin_requirement', 'BVN/NIN Requirement Toggle'),
        ('migrate_add_penalties_rewards', 'Penalties and Rewards'),
        ('migrate_add_school_admin', 'School Admin Features'),
        ('migrate_add_school_manager_features', 'School Manager Portal'),
    ]
    
    # Track results
    results = []
    
    # Run each migration
    for script_name, description in migrations:
        success = run_migration(script_name, description)
        results.append((script_name, description, success))
    
    # Print summary
    print("\n" + "="*60)
    print("Migration Summary")
    print("="*60)
    
    successful = sum(1 for _, _, success in results if success)
    failed = len(results) - successful
    
    for script_name, description, success in results:
        status = "✓" if success else "✗"
        print(f"{status} {description}")
    
    print(f"\nTotal: {len(results)} migrations")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    
    if failed == 0:
        print("\n✓ All migrations completed successfully!")
        print("Your database is now up to date.")
    else:
        print(f"\n⚠ {failed} migration(s) failed. Please review the errors above.")
        return 1
    
    return 0

if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)

