"""Migration script to create class levels table and seed defaults."""
from app import app, db
from models import ClassLevel
from utils import DEFAULT_CLASS_LEVELS


def migrate_class_levels():
    with app.app_context():
        db.create_all()

        added = 0
        for level in DEFAULT_CLASS_LEVELS:
            if not ClassLevel.query.filter_by(name=level['name']).first():
                class_level = ClassLevel(
                    name=level['name'],
                    category=level.get('category'),
                    display_order=level.get('display_order', 0),
                    is_active=True
                )
                db.session.add(class_level)
                added += 1

        if added:
            db.session.commit()
            print(f"✓ Seeded {added} class levels")
        else:
            print('Class levels already seeded; no changes made.')


if __name__ == '__main__':
    migrate_class_levels()
