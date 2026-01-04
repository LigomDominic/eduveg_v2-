# EduFlex - Production Deployment Documentation

This directory contains all documentation needed to deploy EduFlex to production on HostKing's cPanel shared hosting.

---

## 📚 Documentation Files

### For First-Time Deployment
1. **`PRODUCTION_DEPLOYMENT.md`** - Comprehensive step-by-step deployment guide
   - Detailed instructions for every aspect of deployment
   - Troubleshooting section
   - HostKing-specific notes
   - **Start here if this is your first deployment**

### For Quick Deployment
2. **`QUICK_DEPLOY.md`** - Condensed 5-minute setup guide
   - Quick reference for experienced deployers
   - Essential commands only
   - **Use this if you've deployed before**

### For Reference
3. **`DEPLOYMENT_CPANEL.md`** - Original deployment guide (updated with new features)
   - Includes all features and migrations
   - Feature overviews
   - Testing checklists

4. **`DEPLOYMENT_CHECKLIST.md`** - Comprehensive deployment checklist
   - Use this to track your deployment progress
   - Ensures nothing is missed
   - Print or use digitally

---

## 🚀 Quick Start

### 1. Choose Your Guide
- **New to deployment?** → Read `PRODUCTION_DEPLOYMENT.md`
- **Experienced?** → Use `QUICK_DEPLOY.md`

### 2. Prepare Your Environment
- Get Paystack production API keys
- Prepare email SMTP credentials
- Generate a strong SECRET_KEY

### 3. Follow the Steps
- Upload files
- Configure environment
- Setup database
- Test thoroughly

### 4. Use the Checklist
- Follow `DEPLOYMENT_CHECKLIST.md` to ensure completeness

---

## 📋 Key Files for Deployment

### Required Files
- `passenger_wsgi.py` - WSGI entry point (already created)
- `.htaccess` - Apache configuration (copy from `.htaccess.example`)
- `.env` - Environment variables (create from template in `PRODUCTION_DEPLOYMENT.md`)
- `requirements.txt` - Python dependencies (already created)

### Migration Scripts
- `run_all_migrations.py` - **Run this to execute all migrations** (recommended)
- Individual migration scripts (if needed)

### Configuration Files
- `.htaccess.example` - Apache configuration template
- `PRODUCTION_DEPLOYMENT.md` - Contains `.env` template

---

## 🔧 Essential Commands

### Generate SECRET_KEY
```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

### Run All Migrations
```bash
python3 run_all_migrations.py
```

### Initialize Database
```bash
python3 -c "from app import app, db; app.app_context().push(); db.create_all()"
```

### Restart Application
```bash
touch passenger_wsgi.py
```

---

## ✅ Post-Deployment Checklist

After deployment, ensure:

- [ ] Application loads without errors
- [ ] Admin can log in
- [ ] Paystack payments work
- [ ] Email sending works
- [ ] School manager portal works
- [ ] All migrations completed
- [ ] SSL certificate installed
- [ ] Security headers enabled
- [ ] `.env` file not accessible via web

---

## 🆘 Need Help?

### Common Issues
- **500 Error** → Check cPanel Error Logs
- **Database Error** → Run migrations
- **Payment Error** → Verify Paystack keys
- **Email Error** → Check SMTP settings

### Documentation
- See troubleshooting sections in `PRODUCTION_DEPLOYMENT.md`
- Check `DEPLOYMENT_CHECKLIST.md` for common issues

### Support
- HostKing Support: For hosting-specific issues
- Paystack Support: For payment gateway issues
- Application Logs: Check cPanel Error Logs

---

## 📝 Important Notes

### Security
- **Never commit `.env` file** - It's in `.gitignore`
- Use production Paystack keys (not test keys)
- Set strong SECRET_KEY
- Enable SSL certificate
- Block sensitive files in `.htaccess`

### Database
- All migrations are safe to run multiple times
- Use `run_all_migrations.py` for convenience
- Backup database before major updates

### Updates
- Always backup before updating
- Run migrations after updating code
- Test thoroughly after updates

---

## 🎯 Deployment Order

1. **Upload Files** → FTP or cPanel File Manager
2. **Create .env** → Configure environment variables
3. **Setup Python App** → cPanel Python App or venv
4. **Install Dependencies** → `pip install -r requirements.txt`
5. **Setup Database** → Initialize and run migrations
6. **Configure Apache** → Create `.htaccess`
7. **Install SSL** → Let's Encrypt via AutoSSL
8. **Test** → Verify all features work
9. **Configure Settings** → Admin panel configuration

---

## 📦 What's Included

### New Features (v2.0)
- ✅ School Manager Portal
- ✅ School Registration with Payment
- ✅ Two-Step Loan Approval
- ✅ Enhanced Settings Interface
- ✅ Paystack Payment Gateway (only)
- ✅ Password Reset Functionality
- ✅ Initial Loan Payment Requirement
- ✅ BVN/NIN Requirement Toggle

### All Features
- User Management (Parents, Students, Admins, School Managers)
- Loan Management
- Payment Processing
- School Management
- Student Management
- Reports Generation
- Email Notifications
- Penalties & Rewards System
- Credit Score System

---

## 🔄 Migration Scripts

All migrations are included and can be run via:
```bash
python3 run_all_migrations.py
```

Individual migrations (in order):
1. `migrate_app_settings.py`
2. `migrate_add_profile_fields.py`
3. `migrate_create_class_levels.py`
4. `migrate_add_class_levels.py`
5. `migrate_add_loan_kyc_fields.py`
6. `migrate_add_email_settings.py`
7. `migrate_add_email_message_bodies.py`
8. `migrate_add_nin_bvn_kyc.py`
9. `migrate_add_initial_payment.py`
10. `migrate_add_bvn_nin_requirement.py`
11. `migrate_add_penalties_rewards.py`
12. `migrate_add_school_admin.py`
13. `migrate_add_school_manager_features.py`

---

## 📞 Support Resources

- **HostKing cPanel:** Your hosting control panel
- **Paystack Dashboard:** https://dashboard.paystack.com
- **Flask Documentation:** https://flask.palletsprojects.com
- **cPanel Documentation:** https://docs.cpanel.net

---

**Last Updated:** 2025  
**Version:** 2.0  
**Platform:** HostKing cPanel Shared Hosting

---

## 🎉 Ready to Deploy?

1. Read `PRODUCTION_DEPLOYMENT.md` for detailed instructions
2. Use `DEPLOYMENT_CHECKLIST.md` to track progress
3. Follow `QUICK_DEPLOY.md` if you need a quick reference

**Good luck with your deployment!** 🚀

