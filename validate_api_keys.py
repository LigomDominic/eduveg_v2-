"""
Script to validate API key format and check for common issues
"""
import os
import re
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("API Key Validation")
print("=" * 60)

def validate_key(key_name, key_value, expected_prefix=None, min_length=None):
    """Validate an API key format"""
    print(f"\n{key_name}:")
    
    if not key_value:
        print("   [ERROR] Key is empty or not set")
        return False
    
    # Check for whitespace
    if key_value != key_value.strip():
        print("   [WARN] Key has leading/trailing whitespace (will be trimmed)")
        key_value = key_value.strip()
    
    # Check for quotes
    if key_value.startswith('"') and key_value.endswith('"'):
        print("   [WARN] Key is wrapped in double quotes (will be removed)")
        key_value = key_value.strip('"')
    elif key_value.startswith("'") and key_value.endswith("'"):
        print("   [WARN] Key is wrapped in single quotes (will be removed)")
        key_value = key_value.strip("'")
    
    # Check length
    if min_length and len(key_value) < min_length:
        print(f"   [ERROR] Key is too short (minimum {min_length} characters)")
        return False
    
    # Check prefix
    if expected_prefix and not key_value.startswith(expected_prefix):
        print(f"   [WARN] Key doesn't start with expected prefix '{expected_prefix}'")
        print(f"   [INFO] This might be normal if using a different key format")
    
    # Show key info (masked)
    print(f"   [OK] Key length: {len(key_value)} characters")
    print(f"   [OK] Key preview: {key_value[:15]}...{key_value[-10:]}")
    
    return True

# Validate Flutterwave keys
print("\n" + "=" * 60)
print("Flutterwave Keys")
print("=" * 60)

fw_public = os.environ.get('FLUTTERWAVE_PUBLIC_KEY', '').strip().strip('"').strip("'")
fw_secret = os.environ.get('FLUTTERWAVE_SECRET_KEY', '').strip().strip('"').strip("'")

validate_key("Public Key", fw_public, min_length=20)
validate_key("Secret Key", fw_secret, min_length=20)

# Validate Paystack keys
print("\n" + "=" * 60)
print("Paystack Keys")
print("=" * 60)

ps_public = os.environ.get('PAYSTACK_PUBLIC_KEY', '').strip().strip('"').strip("'")
ps_secret = os.environ.get('PAYSTACK_SECRET_KEY', '').strip().strip('"').strip("'")

validate_key("Public Key", ps_public, expected_prefix="pk_", min_length=20)
validate_key("Secret Key", ps_secret, expected_prefix="sk_", min_length=20)

# Check environment settings
print("\n" + "=" * 60)
print("Environment Settings")
print("=" * 60)

fw_env = os.environ.get('FLUTTERWAVE_ENVIRONMENT', 'live').strip().lower()
ps_env = os.environ.get('PAYSTACK_ENVIRONMENT', 'live').strip().lower()

print(f"\nFlutterwave Environment: {fw_env}")
if fw_env not in ['live', 'sandbox']:
    print("   [WARN] Invalid environment setting")
else:
    print("   [OK] Valid environment")

print(f"\nPaystack Environment: {ps_env}")
if ps_env not in ['live', 'test']:
    print("   [WARN] Invalid environment setting")
else:
    print("   [OK] Valid environment")

# Recommendations
print("\n" + "=" * 60)
print("Recommendations")
print("=" * 60)
print("""
1. Ensure your .env file has keys WITHOUT quotes:
   FLUTTERWAVE_SECRET_KEY=your_key_here
   NOT: FLUTTERWAVE_SECRET_KEY="your_key_here"

2. Ensure there are no extra spaces:
   FLUTTERWAVE_SECRET_KEY=your_key_here
   NOT: FLUTTERWAVE_SECRET_KEY= your_key_here

3. For Paystack, ensure you're using:
   - Live keys (pk_live_... and sk_live_...) for production
   - Test keys (pk_test_... and sk_test_...) for testing

4. For Flutterwave, ensure you're using:
   - Live keys for production
   - Sandbox keys for testing

5. After updating .env, restart your Flask application
""")

print("=" * 60)

