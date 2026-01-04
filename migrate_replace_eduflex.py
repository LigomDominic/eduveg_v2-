"""
Migration script to replace all occurrences of "eduflex" (case-insensitive) with "eduveg" 
in the application settings and other relevant database fields.
"""
from app import app, db
from models import AppSettings
import re


def replace_eduflex_in_text(text_value, replacement='EduVeg'):
    """
    Replace 'eduflex' (case-insensitive) with the replacement value.
    Preserves the capitalization pattern if possible.
    Also handles email addresses specifically.
    """
    if not text_value:
        return text_value
    
    # Convert to string if it's not already
    text_str = str(text_value)
    
    # First, handle email addresses specifically
    # Replace email addresses like info@eduflex.com, hello@eduflex.com, etc.
    email_patterns = [
        (r'([a-zA-Z0-9._%+-]+)@eduflex\.com', r'\1@eduveg.com'),
        (r'([a-zA-Z0-9._%+-]+)@EDUFLEX\.com', r'\1@eduveg.com'),
        (r'([a-zA-Z0-9._%+-]+)@EduFlex\.com', r'\1@eduveg.com'),
    ]
    
    result = text_str
    for pattern, replacement in email_patterns:
        result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
    
    # Then replace general "eduflex" occurrences (case-insensitive)
    # Match "eduflex" in any case and replace with appropriate capitalization
    patterns = [
        (r'\bEduFlex\b', 'EduVeg'),
        (r'\bEDUFLEX\b', 'EDUVEG'),
        (r'\beduflex\b', 'eduveg'),
        (r'\bEduflex\b', 'Eduveg'),
        (r'\bEDUflex\b', 'EDUveg'),
        (r'\beduFlex\b', 'eduVeg'),
        (r'\bEduFLEX\b', 'EduVEG'),
    ]
    
    for pattern, replacement in patterns:
        result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
    
    return result


def migrate_replace_eduflex():
    """Replace all occurrences of 'eduflex' with 'eduveg' in app settings."""
    with app.app_context():
        print('Starting migration to replace "eduflex" with "eduveg"...')
        print('=' * 60)
        
        # Get the settings
        settings = AppSettings.get_settings()
        if not settings:
            print('[INFO] No app settings found. Creating default settings...')
            settings = AppSettings()
            db.session.add(settings)
            db.session.commit()
            settings = AppSettings.get_settings()
        
        updated_fields = []
        total_replacements = 0
        
        # List of text fields that might contain "eduflex"
        text_fields = [
            'landing_hero_title',
            'landing_hero_subtitle',
            'landing_primary_cta_label',
            'landing_secondary_cta_label',
            'landing_support_email',
            'landing_feature_parent_title',
            'landing_feature_parent_text',
            'landing_feature_school_title',
            'landing_feature_school_text',
            'landing_feature_finance_title',
            'landing_feature_finance_text',
            'landing_clients_intro',
            'landing_clients_parent_text',
            'landing_clients_school_text',
            'landing_clients_finance_text',
            'landing_capability_one_text',
            'landing_capability_two_text',
            'landing_capability_three_text',
            'landing_contact_headline',
            'landing_contact_subheadline',
        ]
        
        # Check and update each field
        for field_name in text_fields:
            current_value = getattr(settings, field_name, None)
            if current_value:
                # Check if field contains "eduflex" (case-insensitive)
                if 'eduflex' in str(current_value).lower():
                    new_value = replace_eduflex_in_text(current_value)
                    if new_value != current_value:
                        setattr(settings, field_name, new_value)
                        updated_fields.append(field_name)
                        # Count replacements
                        count = len(re.findall(r'eduflex', str(current_value), re.IGNORECASE))
                        total_replacements += count
                        print(f'[OK] Updated {field_name}')
                        print(f'  Old: {current_value[:100]}...' if len(str(current_value)) > 100 else f'  Old: {current_value}')
                        print(f'  New: {new_value[:100]}...' if len(str(new_value)) > 100 else f'  New: {new_value}')
        
        # Commit changes if any were made
        if updated_fields:
            try:
                db.session.commit()
                print('=' * 60)
                print(f'[OK] Successfully updated {len(updated_fields)} field(s)')
                print(f'[OK] Total replacements made: {total_replacements}')
                print('=' * 60)
                print('Migration completed successfully!')
            except Exception as e:
                db.session.rollback()
                print('=' * 60)
                print(f'[ERROR] Error committing changes: {e}')
                print('Migration failed. Changes have been rolled back.')
                return False
        else:
            print('=' * 60)
            print('[OK] No "eduflex" references found. Database is already up to date.')
            print('Migration completed - no changes needed.')
        
        return True


if __name__ == '__main__':
    try:
        success = migrate_replace_eduflex()
        if success:
            print('\n[OK] Migration script completed successfully!')
        else:
            print('\n[ERROR] Migration script encountered errors.')
    except Exception as e:
        print(f'\n[ERROR] Fatal error: {e}')
        import traceback
        traceback.print_exc()

