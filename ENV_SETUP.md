# Environment Variables Setup Guide

This guide explains how to configure environment variables for the EduVeg platform.

## Quick Start

1. **Copy the example file:**
   ```bash
   cp .env.example .env
   ```

2. **Edit the .env file** with your actual configuration values

3. **Never commit .env to version control** (it's already in .gitignore)

## Required Environment Variables

### Flask Configuration

| Variable | Description | Example | Required |
|----------|-------------|---------|----------|
| `SECRET_KEY` | Flask secret key for session encryption | Generated hex string | ✅ Yes |
| `FLASK_ENV` | Flask environment | `production` or `development` | ✅ Yes |
| `FLASK_DEBUG` | Enable debug mode | `False` (production) | ✅ Yes |

**Generate SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### Database Configuration

| Variable | Description | Example | Required |
|----------|-------------|---------|----------|
| `DATABASE_URL` | Database connection string | `sqlite:///instance/eduveg.db` | ✅ Yes |

**Database Options:**
- SQLite (default): `sqlite:///instance/eduveg.db`
- PostgreSQL: `postgresql://user:password@localhost/dbname`
- MySQL: `mysql://user:password@localhost/dbname`

### Payment Gateway Configuration

#### Paystack (Only Payment Gateway Supported)

| Variable | Description | Where to Get | Required |
|----------|-------------|--------------|----------|
| `PAYSTACK_PUBLIC_KEY` | Public API key | [Paystack Dashboard](https://dashboard.paystack.com/#/settings/developer) | ✅ Yes |
| `PAYSTACK_SECRET_KEY` | Secret API key | [Paystack Dashboard](https://dashboard.paystack.com/#/settings/developer) | ✅ Yes |
| `PAYSTACK_ENVIRONMENT` | Environment mode | `live` or `test` | ✅ Yes |

**Key Format:**
- Paystack Public Keys: Start with `pk_live_...` or `pk_test_...`
- Paystack Secret Keys: Start with `sk_live_...` or `sk_test_...`

### Email Configuration

| Variable | Description | Example | Required |
|----------|-------------|---------|----------|
| `MAIL_SERVER` | SMTP server address | `smtp.gmail.com` | ✅ Yes |
| `MAIL_PORT` | SMTP port | `587` (TLS) or `465` (SSL) | ✅ Yes |
| `MAIL_USE_TLS` | Enable TLS | `true` or `false` | ✅ Yes |
| `MAIL_USE_SSL` | Enable SSL | `true` or `false` | ✅ Yes |
| `MAIL_USERNAME` | SMTP username | `your_email@gmail.com` | ✅ Yes |
| `MAIL_PASSWORD` | SMTP password | App Password for Gmail | ✅ Yes |
| `MAIL_DEFAULT_SENDER` | Default sender email | `noreply@yourdomain.com` | ✅ Yes |
| `MAIL_SUPPRESS_SEND` | Disable email sending | `false` (set to `true` for testing) | ✅ Yes |

**Gmail Setup:**
1. Enable 2-Factor Authentication
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Use the App Password (not your regular password)

## Configuration Examples

### Development

```env
FLASK_ENV=development
FLASK_DEBUG=True
FLUTTERWAVE_ENVIRONMENT=sandbox
PAYSTACK_ENVIRONMENT=test
MAIL_SUPPRESS_SEND=true
```

### Production

```env
FLASK_ENV=production
FLASK_DEBUG=False
PAYSTACK_ENVIRONMENT=live
MAIL_SUPPRESS_SEND=false
```

## Important Formatting Rules

### ✅ Correct Format

```env
PAYSTACK_SECRET_KEY=sk_live_abc123...
MAIL_USERNAME=your_email@gmail.com
```

### ❌ Incorrect Format

```env
# Don't use quotes
PAYSTACK_SECRET_KEY="your_key_here"

# Don't add spaces around =
PAYSTACK_SECRET_KEY = your_key_here

# Don't add trailing spaces
PAYSTACK_SECRET_KEY=your_key_here    
```

## Verification

After setting up your `.env` file, verify your configuration:

1. **Check payment gateway keys:**
   ```bash
   python check_payment_config.py
   ```

2. **Validate API key format:**
   ```bash
   python validate_api_keys.py
   ```

## Security Best Practices

1. ✅ **Never commit .env to version control**
2. ✅ **Use strong SECRET_KEY** (generate with secrets module)
3. ✅ **Use production keys only in production**
4. ✅ **Rotate keys regularly**
5. ✅ **Use App Passwords for email** (not regular passwords)
6. ✅ **Keep .env file permissions restricted** (chmod 600)
7. ✅ **Use different keys for dev and production**

## Troubleshooting

### "Invalid authorization key" Error

- Check keys are not wrapped in quotes
- Verify no extra whitespace around keys
- Ensure keys match the environment (live/test)
- Run `python validate_api_keys.py` to check format

### Email Not Sending

- Verify SMTP credentials are correct
- Check `MAIL_SUPPRESS_SEND` is set to `false`
- For Gmail, use App Password (not regular password)
- Check firewall/network allows SMTP connections

### Payment Gateway Not Working

- Verify API keys are correct
- Check environment matches key type (live/test)
- Ensure keys have proper permissions
- Check application logs for detailed errors

## Need Help?

- Check application logs for detailed error messages
- Run diagnostic scripts: `check_payment_config.py` and `validate_api_keys.py`
- Review payment gateway dashboard for API usage and errors
- See [DEPLOYMENT_CPANEL.md](DEPLOYMENT_CPANEL.md) for deployment-specific configuration

