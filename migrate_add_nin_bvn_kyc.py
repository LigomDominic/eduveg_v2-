"""Migration script to add NIN and BVN KYC fields to the users table."""
from app import app, db
from sqlalchemy import inspect, text, Index


def migrate_nin_bvn_kyc():
    with app.app_context():
        inspector = inspect(db.engine)
        columns = [col['name'] for col in inspector.get_columns('users')]

        new_columns = [
            ('nin', 'VARCHAR(11)'),
            ('bvn', 'VARCHAR(11)'),
            ('kyc_verified', 'BOOLEAN DEFAULT 0'),
            ('kyc_verified_at', 'DATETIME')
        ]

        for column_name, column_type in new_columns:
            if column_name not in columns:
                try:
                    db.session.execute(text(f'ALTER TABLE users ADD COLUMN {column_name} {column_type}'))
                    db.session.commit()
                    print(f'[OK] Added column {column_name}')
                except Exception as exc:
                    db.session.rollback()
                    print(f'[ERROR] Failed to add column {column_name}: {exc}')
            else:
                print(f'[SKIP] Column {column_name} already exists, skipping...')

        # Create indexes for NIN and BVN (for faster lookups)
        # Note: SQLite doesn't support unique constraints in ALTER TABLE, 
        # but we can create indexes. The unique constraint is handled at the application level.
        try:
            # Check if indexes already exist
            indexes = [idx['name'] for idx in inspector.get_indexes('users')]
            
            if 'ix_users_nin' not in indexes:
                db.session.execute(text('CREATE INDEX IF NOT EXISTS ix_users_nin ON users(nin)'))
                db.session.commit()
                print('[OK] Created index on nin column')
            else:
                print('[SKIP] Index ix_users_nin already exists, skipping...')
            
            if 'ix_users_bvn' not in indexes:
                db.session.execute(text('CREATE INDEX IF NOT EXISTS ix_users_bvn ON users(bvn)'))
                db.session.commit()
                print('[OK] Created index on bvn column')
            else:
                print('[SKIP] Index ix_users_bvn already exists, skipping...')
        except Exception as exc:
            db.session.rollback()
            print(f'[ERROR] Failed to create indexes: {exc}')

        print('\n[SUCCESS] Migration completed successfully!')


if __name__ == '__main__':
    migrate_nin_bvn_kyc()

