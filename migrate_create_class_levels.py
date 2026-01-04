"""Create the class_levels table and seed default entries."""
from app import app, db
from models import ClassLevel
from sqlalchemy import inspect


DEFAULT_CLASS_LEVELS = [
    ('Primary 1', 'Primary'), ('Primary 2', 'Primary'), ('Primary 3', 'Primary'),
    ('Primary 4', 'Primary'), ('Primary 5', 'Primary'), ('Primary 6', 'Primary'),
    ('JSS 1', 'Junior Secondary'), ('JSS 2', 'Junior Secondary'), ('JSS 3', 'Junior Secondary'),
    ('SS 1', 'Senior Secondary'), ('SS 2', 'Senior Secondary'), ('SS 3', 'Senior Secondary')
]


def migrate_class_levels():
    with app.app_context():
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()

        if 'class_levels' not in tables:
            ClassLevel.__table__.create(db.engine)
            db.session.commit()
            print('✓ Created class_levels table')
        else:
            print('class_levels table already exists.')

        existing_names = {name for (name,) in db.session.query(ClassLevel.name).all()}
        order = db.session.query(db.func.coalesce(db.func.max(ClassLevel.display_order), 0)).scalar() or 0
        created = 0
        for name, category in DEFAULT_CLASS_LEVELS:
            if name not in existing_names:
                order += 1
                db.session.add(ClassLevel(name=name, category=category, display_order=order))
                created += 1
        if created:
            db.session.commit()
            print(f'✓ Seeded {created} class levels')
        else:
            print('No new class levels were added.')


if __name__ == '__main__':
    migrate_class_levels()
