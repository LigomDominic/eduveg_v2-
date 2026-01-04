# Production Deployment Guide for EduFlex
## cPanel Shared Hosting with HostKing

This comprehensive guide will help you deploy EduFlex to production on HostKing's cPanel shared hosting.

---

## Table of Contents

1. [Pre-Deployment Checklist](#pre-deployment-checklist)
2. [File Upload](#file-upload)
3. [Environment Configuration](#environment-configuration)
4. [Python Environment Setup](#python-environment-setup)
5. [Database Setup](#database-setup)
6. [Apache Configuration](#apache-configuration)
7. [SSL Certificate Setup](#ssl-certificate-setup)
8. [Post-Deployment Configuration](#post-deployment-configuration)
9. [Testing Checklist](#testing-checklist)
10. [Troubleshooting](#troubleshooting)
11. [Maintenance & Updates](#maintenance--updates)

---

## Pre-Deployment Checklist

Before starting deployment, ensure you have:

- [ ] HostKing cPanel hosting account with Python support
- [ ] Domain or subdomain configured
- [ ] SSH access enabled (recommended) or cPanel File Manager access
- [ ] Paystack production API keys (from https://dashboard.paystack.com)
- [ ] Email SMTP credentials (Gmail App Password or other SMTP)
- [ ] Strong SECRET_KEY generated

---

## File Upload

### Option 1: Via cPanel File Manager

1. Log into your HostKing cPanel
2. Navigate to **File Manager**
3. Go to `public_html` (or your domain's root directory)
4. Upload all application files (you can zip them first, then extract in cPanel)
5. Ensure file structure is maintained

### Option 2: Via FTP/SFTP (Recommended)

1. Use an FTP client (FileZilla, WinSCP, etc.)
2. Connect using your cPanel FTP credentials
3. Navigate to `public_html`
4. Upload all files maintaining directory structure

### Recommended Directory Structure

```
public_html/
├── app.py
├── models.py
├── forms.py
├── utils.py
├── extensions.py
├── passenger_wsgi.py
├── requirements.txt
├── .env                    # Create this (see below)
├── .htaccess              # Copy from .htaccess.example
├── routes/
├── templates/
├── static/
├── instance/              # Will be created automatically
└── [all other files]
```

**Important:** Do NOT upload:
- `__pycache__/` directories
- `.env` file (create it on server)
- `*.pyc` files
- Development database files

---

## Environment Configuration

### Step 1: Create .env File

1. In cPanel File Manager, create a new file named `.env` in your application root
2. Copy the following template and fill in your values:

```env
# Flask Configuration
SECRET_KEY=your-very-secure-secret-key-here
FLASK_ENV=production
FLASK_DEBUG=False

# Database Configuration
DATABASE_URL=sqlite:///instance/eduveg.db

# Paystack Configuration (REQUIRED)
PAYSTACK_PUBLIC_KEY=pk_live_your_public_key_here
PAYSTACK_SECRET_KEY=sk_live_your_secret_key_here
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

### Step 2: Generate SECRET_KEY

Via SSH or cPanel Terminal:

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output and paste it as your `SECRET_KEY` in `.env`

### Step 3: Set File Permissions

Via SSH or cPanel File Manager:

```bash
chmod 600 .env
chmod 755 instance
```

---

## Python Environment Setup

### Method 1: Using cPanel Python App (Recommended for HostKing)

1. In cPanel, go to **Software** → **Setup Python App**
2. Click **Create Application**
3. Configure:
   - **Python Version:** 3.9 or higher (check available versions)
   - **Application Root:** `public_html` (or your app directory)
   - **Application URL:** Your domain or subdomain
   - **Application Startup File:** `passenger_wsgi.py`
   - **Application Entry Point:** `application`
4. Click **Create**
5. Note the virtual environment path (you'll need it for dependencies)

### Method 2: Manual Virtual Environment (via SSH)

```bash
# SSH into your account
ssh username@yourdomain.com

# Navigate to application directory
cd ~/public_html

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

---

## Database Setup

### Step 1: Initialize Database

Via SSH or cPanel Terminal:

```bash
cd ~/public_html
source venv/bin/activate  # If using venv
python3 -c "from app import app, db; app.app_context().push(); db.create_all()"
```

### Step 2: Run All Migrations

Run the migration runner script:

```bash
python3 run_all_migrations.py
```

This will run all migrations in the correct order. The script is safe to run multiple times.

**Alternative:** Run migrations individually:

```bash
python3 migrate_app_settings.py
python3 migrate_add_profile_fields.py
python3 migrate_create_class_levels.py
python3 migrate_add_class_levels.py
python3 migrate_add_loan_kyc_fields.py
python3 migrate_add_email_settings.py
python3 migrate_add_email_message_bodies.py
python3 migrate_add_nin_bvn_kyc.py
python3 migrate_add_initial_payment.py
python3 migrate_add_bvn_nin_requirement.py
python3 migrate_add_penalties_rewards.py
python3 migrate_add_school_admin.py
python3 migrate_add_school_manager_features.py
```

### Step 3: Create Admin User

```bash
python3 -c "
from app import app, db
from models import User
app.app_context().push()
admin = User(
    email='admin@yourdomain.com',
    full_name='System Administrator',
    phone='+2348000000000',
    role='admin',
    is_active=True
)
admin.set_password('your_secure_password_here')
db.session.add(admin)
db.session.commit()
print('Admin user created successfully!')
"
```

**Important:** Change the email and password before running!

### Step 4: Set Database Permissions

```bash
chmod 755 instance
chmod 666 instance/eduveg.db
```

---

## Apache Configuration

### Step 1: Create .htaccess File

1. Copy `.htaccess.example` to `.htaccess`
2. If using cPanel Python App, the Passenger configuration is usually auto-detected
3. If manual configuration is needed, uncomment and adjust paths in `.htaccess`

### Step 2: Verify Static Files

Ensure static files are accessible. The `.htaccess` file should allow access to:
- `/static/` directory
- CSS, JS, images, fonts

### Step 3: Security Headers

The `.htaccess` file includes security headers. Verify they're working:
- X-Content-Type-Options
- X-Frame-Options
- X-XSS-Protection

---

## SSL Certificate Setup

1. In cPanel, go to **Security** → **SSL/TLS Status**
2. Select your domain
3. Click **Run AutoSSL** (free SSL via Let's Encrypt)
4. Wait for certificate installation
5. After SSL is installed, uncomment HTTPS redirect in `.htaccess`:

```apache
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
```

---

## Post-Deployment Configuration

### 1. Log in as Admin

1. Visit your domain
2. Log in with admin credentials
3. Navigate to **Settings**

### 2. Configure Application Settings

#### Payment Gateway
- Verify Paystack keys are working
- Test a small payment transaction

#### School Manager Portal
- Navigate to **Settings** → **Feature Access Control**
- Configure **School Registration Fee** (default: ₦10,000)
- Enable/disable **School Admin Can Approve Loans**
- Enable/disable **School Admin Can View Parents**

#### Initial Loan Payment
- Set **Initial Loan Payment Percentage** (default: 30%)
- This is the percentage of approved loan amount that must be paid before disbursement

#### BVN/NIN Requirement
- Toggle **Require BVN or NIN during signup**
- When enabled, users must provide BVN or NIN to register

#### Email Notifications
- Configure email notification preferences
- Customize email message bodies
- Test email sending

### 3. Test Critical Features

See [Testing Checklist](#testing-checklist) below.

---

## Testing Checklist

After deployment, thoroughly test:

### Authentication
- [ ] User registration
- [ ] User login
- [ ] Password reset functionality
- [ ] Session timeout (30 minutes for non-admin users)

### School Manager Portal
- [ ] School registration form
- [ ] Registration payment via Paystack
- [ ] Retrieve incomplete registration
- [ ] School manager login
- [ ] View students under school
- [ ] View loans for school students
- [ ] Approve/reject loans (if enabled)
- [ ] View parents (if enabled)

### Loan Management
- [ ] Apply for loan
- [ ] Upload loan documents
- [ ] Admin loan approval
- [ ] School manager loan approval (if enabled)
- [ ] Initial loan payment
- [ ] Loan installment payments
- [ ] Loan disbursement

### Payment Processing
- [ ] Service fee payment via Paystack
- [ ] Loan installment payment via Paystack
- [ ] Initial loan payment via Paystack
- [ ] Payment callback handling
- [ ] Payment confirmation emails

### Admin Features
- [ ] Dashboard statistics
- [ ] User management
- [ ] School management
- [ ] Student management
- [ ] Reports generation
- [ ] Settings configuration

---

## Troubleshooting

### Application Not Starting

**Symptoms:** 500 Internal Server Error

**Solutions:**
1. Check cPanel Error Logs: **Metrics** → **Errors**
2. Verify Python path in Passenger configuration
3. Check file permissions (`.env`, `instance/`, etc.)
4. Verify all dependencies are installed
5. Check `passenger_wsgi.py` syntax

### Database Errors

**Symptoms:** Database connection errors, table not found

**Solutions:**
1. Verify database file exists: `instance/eduveg.db`
2. Check file permissions: `chmod 666 instance/eduveg.db`
3. Run migrations: `python3 run_all_migrations.py`
4. Check database path in `.env`

### Static Files Not Loading

**Symptoms:** CSS/JS/images not displaying

**Solutions:**
1. Verify `static/` directory exists and has correct permissions
2. Check `.htaccess` for static file rules
3. Clear browser cache
4. Verify `static_url_path` in `app.py`

### Payment Gateway Errors

**Symptoms:** "Invalid authorization key" or payment failures

**Solutions:**
1. Verify Paystack keys in `.env` are production keys (start with `pk_live_` and `sk_live_`)
2. Check `PAYSTACK_ENVIRONMENT=live` in `.env`
3. Verify keys are correct (no extra spaces or quotes)
4. Test with Paystack dashboard

### Email Not Sending

**Symptoms:** Emails not received

**Solutions:**
1. Verify SMTP settings in `.env`
2. For Gmail, use App Password (not regular password)
3. Check `MAIL_SUPPRESS_SEND=false` in production
4. Test SMTP connection
5. Check cPanel email logs

### School Manager Registration Payment Error

**Symptoms:** "Duplicate Transaction Reference"

**Solutions:**
- This has been fixed in the latest version
- The system now generates unique payment references for each attempt
- If still occurring, clear browser cache and try again

---

## Maintenance & Updates

### Regular Backups

**Database Backup:**
```bash
cp instance/eduveg.db backups/eduveg_$(date +%Y%m%d).db
```

**Application Backup:**
```bash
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

2. **Upload new files** via FTP (overwrite existing)

3. **SSH into server**

4. **Activate virtual environment:**
   ```bash
   source venv/bin/activate
   ```

5. **Install new dependencies:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. **Run new migrations:**
   ```bash
   python3 run_all_migrations.py
   ```

7. **Restart application:**
   - Via cPanel Python App: Click **Restart**
   - Or touch WSGI file: `touch passenger_wsgi.py`

8. **Test new features**

### Security Best Practices

1. **Regular Updates:**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

2. **Monitor Logs:**
   - Check cPanel Error Logs regularly
   - Monitor application logs

3. **Backup Strategy:**
   - Daily database backups
   - Weekly full application backups
   - Store backups off-server

4. **Security Headers:**
   - Verify security headers in `.htaccess` are active
   - Keep SSL certificate updated

5. **Access Control:**
   - Use strong admin passwords
   - Limit SSH access
   - Regularly review user accounts

---

## HostKing-Specific Notes

- HostKing typically uses Passenger for Python apps
- Python versions available: Check in cPanel → Setup Python App
- SSH access: Usually available on shared hosting plans
- File upload limit: May need to adjust in PHP settings if uploading large files
- Email: Can use HostKing's SMTP or external (Gmail, etc.)

---

## Support

- **Application Issues:** Check error logs and troubleshooting section
- **HostKing Support:** Contact HostKing support for hosting-specific issues
- **Paystack Support:** https://paystack.com/support for payment issues

---

## Additional Resources

- Flask Deployment: https://flask.palletsprojects.com/en/latest/deploying/
- Paystack Documentation: https://paystack.com/docs
- cPanel Documentation: https://docs.cpanel.net/

---

**Last Updated:** 2025
**Version:** 2.0 (with School Manager Portal)

