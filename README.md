# EduVeg - School Fee Lending Platform

> **Deployment Guide:** See [DEPLOYMENT_CPANEL.md](DEPLOYMENT_CPANEL.md) for detailed cPanel deployment instructions.

EduVeg is a comprehensive web application designed to manage school fee lending and installment payments for Nigerian schools. The platform allows parents and guardians to apply for school fee loans and repay them in installments, with a mandatory non-refundable service fee.

## Features

### For Parents/Guardians
- **User Registration & Authentication**: Secure account creation and login
- **Email Notifications**: Receive welcome emails, payment confirmations, and loan approval notifications
- **Service Fee Payment**: One-time non-refundable sign-up fee (required before loan applications)
- **Student Management**: Add and manage student information
- **Loan Applications**: Apply for school fee loans with flexible installment options
- **Payment Management**: Make installment payments using Paystack payment gateway and track payment history
- **Dashboard**: View loan status, balances, and upcoming payments

### For Administrators
- **School Management**: Add and manage schools in the system
- **Loan Approval**: Review, approve, or reject loan applications
- **Loan Disbursement**: Process approved loans
- **Payment Verification**: Verify and process payments
- **Service Fee Verification**: Verify service fee payments
- **Comprehensive Dashboard**: View system statistics and recent activities

## Technology Stack

- **Backend**: Python 3.x with Flask
- **Database**: SQLite (can be easily migrated to PostgreSQL/MySQL)
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Authentication**: Flask-Login
- **Forms**: WTForms with Flask-WTF
- **ORM**: SQLAlchemy
- **Payment Gateway**: Paystack integration

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd "EduVeg Pr"
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables (optional)**
   Create a `.env` file in the project root:
   ```
   SECRET_KEY=your-secret-key-here
   DATABASE_URL=sqlite:///eduveg.db
   
   # Payment Gateway Configuration
   # Paystack Payment Gateway (Required)
   PAYSTACK_PUBLIC_KEY=your_paystack_public_key_here
   PAYSTACK_SECRET_KEY=your_paystack_secret_key_here
   PAYSTACK_ENVIRONMENT=test  # Use 'test' for testing, 'live' for production
   
   # Email Configuration (for notifications)
   MAIL_SERVER=smtp.gmail.com
   MAIL_PORT=587
   MAIL_USE_TLS=true
   MAIL_USERNAME=your_email@gmail.com
   MAIL_PASSWORD=your_app_password
   MAIL_DEFAULT_SENDER=noreply@eduveg.com
   MAIL_SUPPRESS_SEND=false  # Set to 'true' to suppress email sending (for testing)
   ```
   
   **Note for Gmail users**: You'll need to use an [App Password](https://support.google.com/accounts/answer/185833) instead of your regular password. Enable 2-Step Verification first, then generate an app password.

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   Open your browser and navigate to: `http://localhost:5000`

## Default Admin Account

After first run, a default admin account is created:
- **Email**: admin@eduveg.com
- **Password**: admin123

**⚠️ Important**: Change the admin password immediately after first login in production!

## Project Structure

```
EduVeg Pr/
├── app.py                 # Main Flask application
├── extensions.py          # Flask extensions initialization
├── models.py              # Database models
├── forms.py               # WTForms form definitions
├── utils.py               # Utility functions
├── requirements.txt       # Python dependencies
├── routes/                # Route blueprints
│   ├── __init__.py
│   ├── auth.py            # Authentication routes
│   ├── dashboard.py      # Dashboard routes
│   ├── loans.py          # Loan management routes
│   ├── payments.py       # Payment management routes
│   ├── schools.py        # School management routes
│   └── students.py       # Student management routes
├── templates/             # HTML templates
│   ├── base.html         # Base template
│   ├── auth/             # Authentication templates
│   ├── dashboard/        # Dashboard templates
│   ├── loans/            # Loan templates
│   ├── payments/         # Payment templates
│   ├── schools/          # School templates
│   └── students/         # Student templates
└── static/               # Static files
    ├── css/              # Stylesheets
    └── js/               # JavaScript files
```

## Key Features Explained

### Service Fee
- Non-refundable one-time payment required before loan applications
- Minimum amount: ₦500
- Must be verified by admin before user can apply for loans

### Loan Application
- Minimum loan amount: ₦1,000
- Flexible installment options: 2-12 months
- Optional interest rate (can be 0% for interest-free loans)
- Automatic calculation of installment amounts and total amount

### Payment System
- **Paystack Integration**: Secure online payments via Paystack (cards, bank transfers, USSD, etc.)
- **Cash Payments**: Administrators can record cash payments manually
- Payment verification by administrators
- Automatic balance tracking
- Payment history for each loan
- Real-time payment confirmation emails

### Nigerian Curriculum Support
- Pre-configured class levels: Primary 1-6, JSS 1-3, SS 1-3
- Support for all 36 Nigerian states plus FCT
- Local Government Area (LGA) support

## Usage Guide

### For Parents/Guardians

1. **Register an Account**
   - Go to Register page
   - Fill in your details
   - Create your account

2. **Pay Service Fee**
   - After registration, you'll be prompted to pay the service fee
   - Complete payment securely via Paystack
   - Payment is automatically verified and confirmed

3. **Add Students**
   - Navigate to Students section
   - Add your child's information
   - Select their school

4. **Apply for Loan**
   - Go to Loans section
   - Click "Apply for Loan"
   - Select student, enter amount, choose installments
   - Submit application

5. **Make Payments**
   - Go to Payments section
   - Select loan and enter payment amount
   - Complete payment securely via Paystack
   - Complete payment on the secure payment gateway
   - Payment is automatically verified and confirmed

### For Administrators

1. **Add Schools**
   - Navigate to Schools section
   - Add school information
   - Schools must be added before parents can register students

2. **Review Loan Applications**
   - View pending loans
   - Approve or reject applications
   - Disburse approved loans

3. **Verify Payments**
   - Review pending payments
   - Verify and approve payments
   - Reject invalid payments

## Database Schema

- **Users**: Parents, guardians, and administrators
- **Schools**: School information
- **Students**: Student information linked to parents and schools
- **ServiceFees**: Service fee payments
- **Loans**: Loan applications and details
- **Payments**: Installment payments

## Security Features

- Password hashing using Werkzeug
- Session-based authentication
- CSRF protection (Flask-WTF)
- Role-based access control (Admin vs Parent)
- SQL injection protection (SQLAlchemy ORM)

## Email Notifications

EduVeg sends automated email notifications for:
- **Welcome Email**: Sent after successful user registration
- **Payment Confirmation**: Sent after successful loan or service fee payments
- **Loan Approval**: Sent when a loan application is approved by an administrator

Email notifications are sent asynchronously to avoid blocking the application. Configure your email settings in the `.env` file (see Installation section).

## Payment Gateway Setup

### Paystack Setup

1. **Create a Paystack Account**
   - Visit [https://paystack.com](https://paystack.com)
   - Sign up for an account
   - Complete your business verification

2. **Get API Keys**
   - Navigate to Settings > API Keys & Webhooks
   - Copy your Public Key and Secret Key
   - Use Test keys for development, Live keys for production

3. **Configure in `.env`**
   ```env
   PAYSTACK_PUBLIC_KEY=pk_test_xxxxx  # or pk_live_xxxxx for production
   PAYSTACK_SECRET_KEY=sk_test_xxxxx  # or sk_live_xxxxx for production
   PAYSTACK_ENVIRONMENT=test  # or 'live' for production
   ```

**Note**: Paystack is the only payment gateway currently supported. Ensure Paystack API keys are properly configured in your `.env` file for the payment system to work.

## Future Enhancements

- SMS notifications
- Mobile app
- Advanced reporting and analytics
- Automated payment reminders
- Credit scoring system
- Multi-currency support

## License

This project is proprietary software for EduVeg business operations.

## Support

For support, please contact the development team or system administrator.

## Contributing

This is a proprietary application. Contributions are managed internally.

---

**EduVeg** - Making Education Accessible Through Flexible Financing

