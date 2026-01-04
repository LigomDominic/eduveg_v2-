"""
Diagnostic script to check payment gateway configuration
Run this to verify your .env file is properly configured
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 60)
print("Payment Gateway Configuration Check")
print("=" * 60)

# Check Flutterwave Configuration
print("\n1. Flutterwave Configuration:")
flutterwave_public = os.environ.get('FLUTTERWAVE_PUBLIC_KEY', '')
flutterwave_secret = os.environ.get('FLUTTERWAVE_SECRET_KEY', '')
flutterwave_encryption = os.environ.get('FLUTTERWAVE_ENCRYPTION_KEY', '')
flutterwave_env = os.environ.get('FLUTTERWAVE_ENVIRONMENT', 'live')

if flutterwave_public:
    print(f"   [OK] Public Key: {flutterwave_public[:20]}...{flutterwave_public[-10:]}")
else:
    print("   [ERROR] Public Key: NOT SET")

if flutterwave_secret:
    print(f"   [OK] Secret Key: {flutterwave_secret[:20]}...{flutterwave_secret[-10:]}")
else:
    print("   [ERROR] Secret Key: NOT SET")

if flutterwave_encryption:
    print(f"   [OK] Encryption Key: {flutterwave_encryption[:20]}...{flutterwave_encryption[-10:]}")
else:
    print("   [WARN] Encryption Key: NOT SET (optional for some configurations)")

print(f"   Environment: {flutterwave_env}")

# Check Paystack Configuration
print("\n2. Paystack Configuration:")
paystack_public = os.environ.get('PAYSTACK_PUBLIC_KEY', '')
paystack_secret = os.environ.get('PAYSTACK_SECRET_KEY', '')
paystack_env = os.environ.get('PAYSTACK_ENVIRONMENT', 'live')

if paystack_public:
    print(f"   [OK] Public Key: {paystack_public[:20]}...{paystack_public[-10:]}")
else:
    print("   [ERROR] Public Key: NOT SET")

if paystack_secret:
    print(f"   [OK] Secret Key: {paystack_secret[:20]}...{paystack_secret[-10:]}")
else:
    print("   [ERROR] Secret Key: NOT SET")

print(f"   Environment: {paystack_env}")

# Check .env file location
print("\n3. .env File Location:")
env_path = os.path.join(os.path.dirname(__file__), '.env')
if os.path.exists(env_path):
    print(f"   [OK] .env file found at: {env_path}")
    print(f"   File size: {os.path.getsize(env_path)} bytes")
else:
    print(f"   [ERROR] .env file NOT FOUND at: {env_path}")
    print("   Please create a .env file in the project root directory")

# Summary
print("\n" + "=" * 60)
print("Summary:")
print("=" * 60)

issues = []
if not flutterwave_public or not flutterwave_secret:
    issues.append("Flutterwave keys are missing")
if not paystack_public or not paystack_secret:
    issues.append("Paystack keys are missing")
if not os.path.exists(env_path):
    issues.append(".env file not found")

if issues:
    print("\n[WARN] Issues found:")
    for issue in issues:
        print(f"   - {issue}")
    print("\nPlease fix these issues before using payment gateways.")
else:
    print("\n[SUCCESS] All payment gateway configurations appear to be set correctly!")
    print("If you're still experiencing issues, check:")
    print("   1. API keys are correct (production keys for live environment)")
    print("   2. API keys have proper permissions")
    print("   3. Network connectivity to payment gateway APIs")
    print("   4. Application logs for detailed error messages")

print("\n" + "=" * 60)

