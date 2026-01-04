"""Migration script to add borrower and guarantor KYC fields to the loans table."""
from app import app, db
from sqlalchemy import inspect, text


def migrate_loan_kyc_fields():
    with app.app_context():
        inspector = inspect(db.engine)
        columns = [col['name'] for col in inspector.get_columns('loans')]

        new_columns = [
            ('borrower_identification_type', 'VARCHAR(50)'),
            ('borrower_identification_number', 'VARCHAR(120)'),
            ('borrower_identification_document', 'VARCHAR(255)'),
            ('borrower_passport_photo', 'VARCHAR(255)'),
            ('guarantor_name', 'VARCHAR(200)'),
            ('guarantor_address', 'TEXT'),
            ('guarantor_identification_type', 'VARCHAR(50)'),
            ('guarantor_identification_number', 'VARCHAR(120)'),
            ('guarantor_identification_document', 'VARCHAR(255)')
        ]

        for column_name, column_type in new_columns:
            if column_name not in columns:
                try:
                    db.session.execute(text(f'ALTER TABLE loans ADD COLUMN {column_name} {column_type}'))
                    db.session.commit()
                    print(f'✓ Added column {column_name}')
                except Exception as exc:
                    db.session.rollback()
                    print(f'! Failed to add column {column_name}: {exc}')
            else:
                print(f'- Column {column_name} already exists, skipping...')


if __name__ == '__main__':
    migrate_loan_kyc_fields()
