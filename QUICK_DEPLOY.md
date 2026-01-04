# Quick Deployment Guide
## EduFlex - HostKing cPanel (5-Minute Setup)

This is a condensed guide for experienced deployers. For detailed instructions, see `PRODUCTION_DEPLOYMENT.md`.

---

## 1. Upload Files

Upload all files to `public_html` via FTP or cPanel File Manager.

---

## 2. Create .env File

Create `.env` in application root:

```env
SECRET_KEY=<generate-using-python-secrets>
FLASK_ENV=production
FLASK_DEBUG=False
DATABASE_URL=sqlite:///instance/eduveg.db
PAYSTACK_PUBLIC_KEY=pk_live_...
PAYSTACK_SECRET_KEY=sk_live_...
PAYSTACK_ENVIRONMENT=live
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=true
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_app_password
MAIL_DEFAULT_SENDER=noreply@yourdomain.com
MAIL_SUPPRESS_SEND=false
```

Generate SECRET_KEY:
```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

---

## 3. Setup Python App (cPanel)

1. cPanel → **Software** → **Setup Python App**
2. **Create Application**
3. Configure:
   - Python: 3.9+
   - Root: `public_html`
   - URL: Your domain
   - Startup: `passenger_wsgi.py`
   - Entry: `application`
4. **Create**

---

## 4. Install Dependencies

Via SSH or cPanel Terminal:

```bash
cd ~/public_html
source venv/bin/activate  # If using venv
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 5. Setup Database

```bash
# Initialize database
python3 -c "from app import app, db; app.app_context().push(); db.create_all()"

# Run all migrations
python3 run_all_migrations.py

# Create admin user
python3 -c "
from app import app, db
from models import User
app.app_context().push()
admin = User(email='admin@yourdomain.com', full_name='Admin', phone='+2348000000000', role='admin', is_active=True)
admin.set_password('your_password')
db.session.add(admin)
db.session.commit()
print('Admin created!')
"
```

---

## 6. Configure .htaccess

Copy `.htaccess.example` to `.htaccess`. If using cPanel Python App, Passenger config is usually auto-detected.

---

## 7. Set Permissions

```bash
chmod 600 .env
chmod 755 instance
chmod 666 instance/eduveg.db
```

---

## 8. SSL Certificate

cPanel → **Security** → **SSL/TLS Status** → **Run AutoSSL**

After SSL is installed, uncomment HTTPS redirect in `.htaccess`.

---

## 9. Restart Application

cPanel → **Setup Python App** → Click **Restart**

Or via SSH:
```bash
touch passenger_wsgi.py
```

---

## 10. Test & Configure

1. Visit your domain
2. Log in as admin
3. Go to **Settings** and configure:
   - School registration fee
   - School manager permissions
   - Initial loan payment percentage
   - Email settings

---

## Troubleshooting

**500 Error:**
- Check cPanel Error Logs
- Verify Python path
- Check file permissions

**Database Error:**
- Run migrations: `python3 run_all_migrations.py`
- Check permissions: `chmod 666 instance/eduveg.db`

**Payment Error:**
- Verify Paystack keys are production keys (`pk_live_`, `sk_live_`)
- Check `PAYSTACK_ENVIRONMENT=live`

**Email Not Sending:**
- Use Gmail App Password (not regular password)
- Check `MAIL_SUPPRESS_SEND=false`

---

## Quick Commands Reference

```bash
# Activate venv
source venv/bin/activate

# Run migrations
python3 run_all_migrations.py

# Restart app
touch passenger_wsgi.py

# Check logs
tail -f ~/logs/error_log
```

---

**For detailed instructions, see `PRODUCTION_DEPLOYMENT.md`**

