# Production Deployment Checklist
## EduFlex - HostKing cPanel Deployment

Use this checklist to ensure a complete and successful deployment.

---

## Pre-Deployment

- [ ] HostKing cPanel account with Python support confirmed
- [ ] Domain/subdomain configured
- [ ] SSH access enabled (or File Manager access confirmed)
- [ ] Paystack production API keys obtained
- [ ] Email SMTP credentials ready (Gmail App Password or other)
- [ ] Strong SECRET_KEY generated

---

## File Upload

- [ ] All application files uploaded to `public_html`
- [ ] Directory structure maintained
- [ ] `__pycache__/` directories excluded
- [ ] `.pyc` files excluded
- [ ] Development database files excluded

---

## Environment Configuration

- [ ] `.env` file created in application root
- [ ] `SECRET_KEY` set (strong, unique value)
- [ ] `FLASK_ENV=production` set
- [ ] `FLASK_DEBUG=False` set
- [ ] Database URL configured
- [ ] Paystack public key set (production key: `pk_live_...`)
- [ ] Paystack secret key set (production key: `sk_live_...`)
- [ ] `PAYSTACK_ENVIRONMENT=live` set
- [ ] Email SMTP server configured
- [ ] Email credentials set
- [ ] `MAIL_SUPPRESS_SEND=false` set
- [ ] `.env` file permissions set to 600

---

## Python Environment

- [ ] Python 3.9+ available on hosting
- [ ] Virtual environment created (via cPanel Python App or manually)
- [ ] All dependencies installed from `requirements.txt`
- [ ] Virtual environment activated

---

## Database Setup

- [ ] Database initialized (`db.create_all()`)
- [ ] All migrations run successfully
  - [ ] `migrate_app_settings.py`
  - [ ] `migrate_add_profile_fields.py`
  - [ ] `migrate_create_class_levels.py`
  - [ ] `migrate_add_class_levels.py`
  - [ ] `migrate_add_loan_kyc_fields.py`
  - [ ] `migrate_add_email_settings.py`
  - [ ] `migrate_add_email_message_bodies.py`
  - [ ] `migrate_add_nin_bvn_kyc.py`
  - [ ] `migrate_add_initial_payment.py`
  - [ ] `migrate_add_bvn_nin_requirement.py`
  - [ ] `migrate_add_penalties_rewards.py`
  - [ ] `migrate_add_school_admin.py`
  - [ ] `migrate_add_school_manager_features.py`
- [ ] Admin user created
- [ ] Database file permissions set correctly (666)

---

## Apache/Web Server Configuration

- [ ] `.htaccess` file created (from `.htaccess.example`)
- [ ] Passenger configuration verified (if using cPanel Python App)
- [ ] Static files accessible
- [ ] Security headers enabled
- [ ] Sensitive files blocked (.env, .py, .db, etc.)

---

## SSL Certificate

- [ ] SSL certificate installed (Let's Encrypt via AutoSSL)
- [ ] HTTPS redirect enabled in `.htaccess`
- [ ] SSL certificate verified working

---

## Application Testing

### Basic Functionality
- [ ] Application loads without errors
- [ ] Landing page displays correctly
- [ ] Static files (CSS, JS, images) load
- [ ] No 500 errors in logs

### Authentication
- [ ] Admin login works
- [ ] User registration works
- [ ] Password reset functionality works
- [ ] Session timeout works (30 minutes for non-admin)

### School Manager Portal
- [ ] School registration form accessible
- [ ] Registration payment via Paystack works
- [ ] Registration retrieval works
- [ ] School manager login works
- [ ] School manager dashboard displays
- [ ] Students list displays
- [ ] Loans list displays
- [ ] Loan approval/rejection works (if enabled)
- [ ] Parents list displays (if enabled)

### Loan Management
- [ ] Loan application form works
- [ ] Document upload works
- [ ] Admin loan approval works
- [ ] School manager loan approval works (if enabled)
- [ ] Initial loan payment works
- [ ] Loan installment payment works
- [ ] Loan disbursement works

### Payment Processing
- [ ] Service fee payment via Paystack works
- [ ] Payment callback handling works
- [ ] Payment confirmation emails sent
- [ ] Payment records saved correctly

### Admin Features
- [ ] Admin dashboard displays statistics
- [ ] User management works
- [ ] School management works
- [ ] Student management works
- [ ] Reports generation works
- [ ] Settings page accessible and functional

---

## Settings Configuration

### Payment Gateway
- [ ] Paystack keys verified working
- [ ] Test payment transaction successful

### School Manager Portal
- [ ] School registration fee configured
- [ ] School admin loan approval toggle configured
- [ ] School admin parent access toggle configured

### Loan Settings
- [ ] Initial loan payment percentage configured
- [ ] BVN/NIN requirement toggle configured

### Email Settings
- [ ] Email notifications configured
- [ ] Email message bodies customized
- [ ] Test email sent and received

---

## Security

- [ ] `.env` file not accessible via web
- [ ] Sensitive files blocked in `.htaccess`
- [ ] Strong admin password set
- [ ] SSL certificate installed and working
- [ ] Security headers enabled
- [ ] File permissions set correctly
- [ ] Debug mode disabled in production

---

## Performance

- [ ] Static file caching enabled
- [ ] Gzip compression enabled
- [ ] Database queries optimized
- [ ] No unnecessary logging in production

---

## Backup

- [ ] Database backup created
- [ ] Application files backed up
- [ ] Backup strategy documented
- [ ] Backup location secure

---

## Documentation

- [ ] Deployment notes documented
- [ ] Admin credentials securely stored
- [ ] API keys securely stored
- [ ] Support contacts documented

---

## Post-Deployment

- [ ] Application accessible via domain
- [ ] All critical features tested
- [ ] Error logs reviewed
- [ ] Performance monitored
- [ ] User acceptance testing completed

---

## Maintenance Plan

- [ ] Regular backup schedule established
- [ ] Update procedure documented
- [ ] Monitoring setup (if applicable)
- [ ] Support contact information available

---

## Notes

_Use this section to document any deployment-specific notes, issues encountered, or custom configurations._

---

**Deployment Date:** _______________

**Deployed By:** _______________

**Domain:** _______________

**Status:** ☐ Successful  ☐ Issues Encountered

---

## Quick Reference

**Admin Login URL:** `https://yourdomain.com/auth/login`

**School Manager Registration:** `https://yourdomain.com/school-manager/register`

**cPanel Error Logs:** Metrics → Errors

**Application Logs:** Check `instance/` directory or cPanel logs

**Restart Application:** cPanel → Setup Python App → Restart

---

**Last Updated:** 2025

