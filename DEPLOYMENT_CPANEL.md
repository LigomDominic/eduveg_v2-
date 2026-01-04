# cPanel Deployment Guide for EduVeg

This guide will walk you through deploying the EduVeg Flask application on a cPanel hosting environment.

## Prerequisites

- cPanel hosting account with Python support
- SSH access (recommended) or cPanel File Manager
- Domain or subdomain configured
- Python 3.7+ support on your hosting

## Step 1: Prepare Your Application Files

### 1.1 Upload Files to cPanel

1. **Via cPanel File Manager:**
   - Log into cPanel
   - Navigate to `public_html` or your domain's root directory
   - Create a folder for your app (e.g., `eduveg` or use the root)
   - Upload all application files

2. **Via FTP/SFTP (Recommended):**
   - Use an FTP client (FileZilla, WinSCP, etc.)
   - Connect to your cPanel hosting
   - Upload all files to your domain's directory

### 1.2 Recommended Directory Structure

```
public_html/
├── eduveg/              # Your application folder
│   ├── app.py
│   ├── models.py
│   ├── forms.py
│   ├── utils.py
│   ├── routes/
│   ├── templates/
│   ├── static/
│   ├── instance/
│   ├── migrations/
│   ├── requirements.txt
│   ├── .env
│   └── passenger_wsgi.py  # WSGI entry point
├── .htaccess            # Apache configuration
└── logs/                # Application logs
```

## Step 2: Set Up Python Environment

### 2.1 Create Virtual Environment (via SSH)

```bash
# SSH into your cPanel account
ssh username@yourdomain.com

# Navigate to your application directory
cd public_html/eduveg

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

### 2.2 Alternative: Using cPanel Python App

1. In cPanel, go to **Software** → **Setup Python App**
2. Click **Create Application**
3. Configure:
   - **Python Version:** 3.9 or higher
   - **Application Root:** `public_html/eduveg`
   - **Application URL:** Your domain or subdomain
   - **Application Startup File:** `passenger_wsgi.py`
   - **Application Entry Point:** `application`
4. Click **Create**

## Step 3: Create WSGI Entry Point

Create a file named `passenger_wsgi.py` in your application root:

```python
import sys
import os

# Add your application directory to the Python path
sys.path.insert(0, os.path.dirname(__file__))

# Activate virtual environment if using one
activate_this = os.path.join(os.path.dirname(__file__), 'venv/bin/activate_this.py')
if os.path.exists(activate_this):
    exec(open(activate_this).read(), {'__file__': activate_this})

# Import your application
from app import app as application

if __name__ == "__main__":
    application.run()
```

## Step 4: Configure Environment Variables

### 4.1 Create .env File

Create a `.env` file in your application root with your production settings:

```env
# Flask Configuration
SECRET_KEY=your-very-secure-secret-key-here-change-this
FLASK_ENV=production
FLASK_DEBUG=False

# Database Configuration
DATABASE_URL=sqlite:///instance/eduveg.db

# Payment Gateway Configuration
# Paystack Configuration (Required - Only payment gateway supported)
PAYSTACK_PUBLIC_KEY=your_production_public_key
PAYSTACK_SECRET_KEY=your_production_secret_key
PAYSTACK_ENVIRONMENT=live

# Email Configuration
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=true
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_app_password
MAIL_DEFAULT_SENDER=noreply@yourdomain.com
MAIL_SUPPRESS_SEND=false
```

**Important Security Notes:**
- Generate a strong `SECRET_KEY` (use: `python -c "import secrets; print(secrets.token_hex(32))"`)
- Never commit `.env` file to version control
- Use production payment gateway keys (not sandbox/test keys)
- Use a secure email password (App Password for Gmail)
- Configure Paystack keys for payment processing

### 4.2 Set File Permissions

```bash
# Make .env readable only by owner
chmod 600 .env

# Make instance directory writable
chmod 755 instance
chmod 666 instance/eduveg.db  # If database exists
```

## Step 5: Configure Apache (.htaccess)

Create or update `.htaccess` in your application root:

```apache
# Enable Passenger (if using cPanel Python App)
PassengerEnabled On
PassengerAppRoot /home/username/public_html/eduveg
PassengerBaseURI /
PassengerPython /home/username/virtualenv/public_html/eduveg/3.9/bin/python

# Or if using mod_wsgi
# WSGIScriptAlias / /home/username/public_html/eduveg/passenger_wsgi.py
# WSGIPythonPath /home/username/public_html/eduveg

# Security Headers
<IfModule mod_headers.c>
    Header set X-Content-Type-Options "nosniff"
    Header set X-Frame-Options "SAMEORIGIN"
    Header set X-XSS-Protection "1; mode=block"
</IfModule>

# Prevent access to sensitive files
<FilesMatch "^\.">
    Order allow,deny
    Deny from all
</FilesMatch>

<FilesMatch "\.(env|pyc|py|log|db)$">
    Order allow,deny
    Deny from all
</FilesMatch>

# Redirect to HTTPS (if SSL is configured)
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
```

## Step 6: Database Setup

### 6.1 Initialize Database

Via SSH:

```bash
cd public_html/eduveg
source venv/bin/activate  # If using venv
python3 -c "from app import app, db; app.app_context().push(); db.create_all()"
```

Or run migrations if you have them (run in order):

```bash
# Core migrations
python3 migrate_add_profile_fields.py
python3 migrate_app_settings.py
python3 migrate_create_class_levels.py
python3 migrate_add_loan_kyc_fields.py
python3 migrate_add_email_settings.py
python3 migrate_add_email_message_bodies.py

# New feature migrations (added in recent updates)
python3 migrate_add_initial_payment.py          # Adds initial loan payment requirement fields
python3 migrate_add_bvn_nin_requirement.py      # Adds BVN/NIN requirement toggle setting
python3 migrate_add_penalties_rewards.py        # Adds penalties and rewards system
python3 migrate_add_school_admin.py             # Adds school admin features
python3 migrate_add_school_manager_features.py  # Adds school manager portal (registration, approval, etc.)
```

**Note:** The migration scripts will automatically check if columns already exist before adding them, so it's safe to run them multiple times.

### 6.2 Create Admin User

```bash
python3 -c "
from app import app, db
from models import User
app.app_context().push()
admin = User(
    email='admin@yourdomain.com',
    full_name='Admin User',
    phone='+2348000000000',
    role='admin',
    is_active=True
)
admin.set_password('your_secure_password')
db.session.add(admin)
db.session.commit()
print('Admin user created!')
"
```

## Step 7: Static Files Configuration

### 7.1 Update app.py for Production

Ensure your `app.py` has proper static file configuration:

```python
# In app.py, make sure you have:
app = Flask(__name__, 
            static_folder='static',
            static_url_path='/static',
            instance_path=os.path.join(os.path.dirname(__file__), 'instance'))
```

### 7.2 Set Permissions

```bash
chmod -R 755 static/
chmod -R 755 templates/
chmod -R 755 instance/
```

## Step 8: Configure Domain/Subdomain

1. In cPanel, go to **Domains** → **Subdomains** (or use main domain)
2. Create subdomain (e.g., `app.yourdomain.com`) or use main domain
3. Point it to your application directory
4. Enable SSL certificate (Let's Encrypt is free)

## Step 9: Test Your Application

1. Visit your domain/subdomain in a browser
2. Check for errors in:
   - cPanel Error Logs
   - Application logs (if configured)
   - Browser console

### Common Issues and Solutions

**Issue: 500 Internal Server Error**
- Check `.htaccess` configuration
- Verify Python path in Passenger configuration
- Check file permissions
- Review error logs in cPanel

**Issue: Module Not Found**
- Ensure all dependencies are installed in virtual environment
- Check Python path in WSGI configuration
- Verify `requirements.txt` is complete

**Issue: Database Errors**
- Check database file permissions
- Ensure `instance/` directory is writable
- Verify database path in `.env`

**Issue: Static Files Not Loading**
- Check `static_url_path` in Flask app
- Verify static folder permissions
- Check `.htaccess` for static file rules

## Step 10: Configure Application Settings

After deployment, log in as admin and configure the following settings via the Settings page:

### 10.1 Payment Gateway Configuration
- **Paystack** is the only payment gateway supported
- Ensure Paystack API keys are configured in `.env` file
- Test Paystack payment gateway after deployment

### 10.2 Initial Loan Payment Requirement
- Navigate to **Settings** → **Feature Access Control** → **General**
- Configure **Initial Loan Payment Percentage** (default: 30%)
- This percentage of approved loan amount must be paid before loan disbursement
- Can be adjusted between 0-100% based on your business requirements

### 10.3 BVN/NIN Requirement for Signup
- Navigate to **Settings** → **Feature Access Control** → **General**
- Toggle **"Require BVN or NIN during signup"**
- **Enabled (default):** Users must provide either BVN or NIN to complete registration
- **Disabled:** Users can register without BVN/NIN (fields become optional)

### 10.4 Password Reset Functionality
- Password reset is automatically enabled
- Users can request password reset via "Forgot Password?" link on login page
- Reset links are sent via email (ensure email configuration is working)
- Links expire after a set time period for security

### 10.5 Email Notification Settings
- Configure email notification preferences in **Settings** → **Email Notification Settings**
- Customize email message bodies for:
  - Welcome emails
  - Payment confirmations
  - Loan approval notifications
- Enable/disable specific notification types

### 10.6 School Manager Portal Configuration
- Navigate to **Settings** → **Feature Access Control** → **School Manager**
- Configure **School Registration Fee** (default: ₦10,000.00)
  - This is the amount schools must pay to complete registration
  - Can be adjusted as needed
- Toggle **"School Admin Can Approve Loans"**
  - **Enabled:** School managers can approve/reject loans for their school
  - **Disabled:** Only admins can approve loans
- Toggle **"School Admin Can View Parents"**
  - **Enabled:** School managers can view parent/guardian details
  - **Disabled:** School managers cannot access parent information

## Step 11: Production Checklist

- [ ] All environment variables set in `.env`
- [ ] `SECRET_KEY` is strong and unique
- [ ] Database initialized and all migrations run
- [ ] Admin user created
- [ ] SSL certificate installed
- [ ] **Paystack production keys configured**
- [ ] Email configuration tested
- [ ] **Initial loan payment percentage configured**
- [ ] **BVN/NIN requirement setting configured**
- [ ] **Password reset functionality tested**
- [ ] **School manager portal tested**
- [ ] **School registration payment tested**
- [ ] File permissions set correctly
- [ ] `.env` file not accessible via web
- [ ] Error logging configured
- [ ] Backup strategy in place

## Step 12: Maintenance and Updates

### Regular Backups

```bash
# Backup database
cp instance/eduveg.db backups/eduveg_$(date +%Y%m%d).db

# Backup application files
tar -czf backups/app_$(date +%Y%m%d).tar.gz .
```

### Updating Application

1. **Backup current installation:**
   ```bash
   # Backup database
   cp instance/eduveg.db backups/eduveg_$(date +%Y%m%d).db
   
   # Backup application files
   tar -czf backups/app_$(date +%Y%m%d).tar.gz .
   ```

2. Upload new files via FTP (overwrite existing files)

3. SSH into server

4. Activate virtual environment:
   ```bash
   source venv/bin/activate
   ```

5. Install new dependencies:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. **Run new migrations** (if any):
   ```bash
   # Use the migration runner (recommended)
   python3 run_all_migrations.py
   
   # Or run migrations individually:
   python3 migrate_add_initial_payment.py
   python3 migrate_add_bvn_nin_requirement.py
   python3 migrate_add_penalties_rewards.py
   python3 migrate_add_school_admin.py
   python3 migrate_add_school_manager_features.py
   # Add any other new migration scripts
   ```

7. Restart application:
   - Via cPanel Python App: Click "Restart" button
   - Or touch the WSGI file: `touch passenger_wsgi.py`

8. **Test new features:**
   - Verify password reset functionality
   - Test Paystack payment gateway
   - Check initial loan payment flow
   - Verify BVN/NIN requirement setting

## New Features Overview

### Password Reset Functionality
- Users can reset their password via email link
- "Forgot Password?" link appears on login page after failed login attempts
- Secure token-based password reset with expiration
- Admins can also change user passwords from profile management

### Initial Loan Payment Requirement
- Configurable percentage (default: 30%) of approved loan amount
- Users must pay this initial amount before loan is disbursed to schools
- Configurable in Settings → Feature Access Control → General
- Supports both online (Paystack/Flutterwave) and cash payments
- Payment status tracked: pending, paid, waived

### Payment Gateway
- **Paystack** is the only payment gateway supported
- Paystack must be configured in `.env` file with production keys
- Supports service fee payments, loan installments, initial loan payments, and school registration fees
- Payment callbacks are automatically processed

### BVN/NIN Requirement Toggle
- Admin-configurable requirement for user registration
- When enabled: Users must provide either BVN or NIN to complete signup
- When disabled: BVN/NIN fields become optional during registration
- Configured in Settings → Feature Access Control → General
- Default: Enabled (required)

### School Manager Portal
- **School Registration:** Schools can register and pay registration fee via Paystack
- **Registration Retrieval:** Schools can retrieve incomplete registrations using reference number
- **Dashboard:** School managers have access to school-specific statistics
- **Student Management:** View all students under their school
- **Loan Management:** View and approve/reject loans for their school (if enabled)
- **Parent Access:** View parent/guardian details (if enabled)
- **Two-Step Approval:** Loans can require school manager approval before admin approval

### Enhanced Settings Interface
- Collapsible sections for better organization
- Feature Access Control section (expanded by default)
- Landing Page Content section (collapsed by default)
- Email Notification Settings section (collapsed by default)
- Improved user experience with smooth animations

## Additional Security Recommendations

1. **Use .htaccess to block sensitive files:**
   ```apache
   <FilesMatch "\.(env|pyc|log|db)$">
       Order allow,deny
       Deny from all
   </FilesMatch>
   ```

2. **Enable firewall rules in cPanel**

3. **Regular security updates:**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

4. **Monitor error logs regularly**

5. **Set up automated backups**

6. **Password Reset Security:**
   - Ensure email server is properly configured for password reset emails
   - Monitor password reset attempts for suspicious activity
   - Reset tokens expire automatically for security

7. **Payment Gateway Security:**
   - Use production keys (never test/sandbox keys in production)
   - Regularly rotate API keys
   - Monitor payment transactions for anomalies
   - Keep payment gateway SDKs updated

## Support and Troubleshooting

- Check cPanel Error Logs: **Metrics** → **Errors**
- Check Application Logs: Look in your application directory
- Contact your hosting provider for cPanel-specific issues
- Review Flask documentation for deployment best practices

## Post-Deployment Configuration

### Testing Checklist

After deployment, test the following features:

1. **User Registration:**
   - [ ] Test registration with BVN/NIN requirement enabled
   - [ ] Test registration with BVN/NIN requirement disabled
   - [ ] Verify email notifications are sent

2. **Password Reset:**
   - [ ] Test "Forgot Password?" link on login page
   - [ ] Verify password reset email is received
   - [ ] Test password reset with valid token
   - [ ] Verify expired tokens are rejected

3. **Payment Gateways:**
   - [ ] Test Paystack payment flow
   - [ ] Verify payment callbacks are processed correctly
   - [ ] Test service fee payments
   - [ ] Test loan installment payments
   - [ ] Test initial loan payment (if configured)
   - [ ] Test school registration payment

4. **School Manager Portal:**
   - [ ] Test school registration form
   - [ ] Test registration payment
   - [ ] Test registration retrieval
   - [ ] Test school manager login
   - [ ] Test viewing students
   - [ ] Test viewing loans
   - [ ] Test loan approval/rejection (if enabled)
   - [ ] Test viewing parents (if enabled)

5. **Loan Application Flow:**
   - [ ] Apply for a loan
   - [ ] Approve loan as school manager (if enabled)
   - [ ] Approve loan as admin
   - [ ] Verify initial payment requirement is calculated correctly
   - [ ] Make initial payment
   - [ ] Verify loan can be disbursed after initial payment
   - [ ] Test loan disbursement to school

6. **Settings Configuration:**
   - [ ] Test collapsible sections in Settings page
   - [ ] Update initial loan payment percentage
   - [ ] Toggle BVN/NIN requirement
   - [ ] Verify changes take effect immediately

## Troubleshooting New Features

**Issue: Password Reset Emails Not Sending**
- Verify email configuration in `.env` file
- Check SMTP server settings
- Ensure `MAIL_SUPPRESS_SEND=false` in production
- Check email logs in cPanel

**Issue: Payment Gateway Not Working**
- Verify API keys are correct (production keys, not test keys)
- Check `PAYSTACK_ENVIRONMENT` is set to "live"
- Verify keys start with `pk_live_` and `sk_live_` (not `pk_test_` or `sk_test_`)
- Review payment gateway logs
- Test with small amounts first

**Issue: School Registration Payment Error**
- Verify Paystack keys are configured correctly
- Check registration fee is set in Settings
- Ensure callback URL is accessible
- Check for "Duplicate Transaction Reference" - this has been fixed in latest version

**Issue: Initial Payment Not Calculating**
- Run migration: `python3 migrate_add_initial_payment.py`
- Check Settings page for `initial_loan_payment_percentage` value
- Verify loan approval process includes initial payment calculation

**Issue: BVN/NIN Requirement Not Working**
- Run migration: `python3 migrate_add_bvn_nin_requirement.py`
- Check Settings page for `require_bvn_nin_on_signup` toggle
- Clear browser cache and test registration again

## Notes

- Some cPanel hosts may have specific requirements or limitations
- Always test in a staging environment first
- Keep your dependencies updated for security
- Monitor your application's performance and resource usage
- **New migrations are backward-compatible** - existing databases will be updated automatically
- **Payment gateway selection** gives users flexibility - ensure both are properly configured
- **Initial loan payment** helps reduce risk - adjust percentage based on your business model
- **BVN/NIN requirement** can be toggled based on compliance needs

