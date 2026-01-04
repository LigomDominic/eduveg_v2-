# EduVeg Quick Start Guide

## Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Initialize Database
```bash
python init_db.py
```

This will:
- Create all database tables
- Create the default admin account

### 3. Run the Application
```bash
python app.py
```

### 4. Access the Application
Open your browser and navigate to: `http://localhost:5000`

## Default Admin Account

- **Email**: admin@eduveg.com
- **Password**: admin123

⚠️ **IMPORTANT**: Change the admin password immediately after first login!

## First Steps

### For Administrators

1. **Login** with the admin account
2. **Add Schools** - Navigate to Schools section and add schools
3. **Verify Service Fees** - Check pending service fee payments
4. **Review Loan Applications** - Approve or reject loan applications
5. **Verify Payments** - Verify and process installment payments

### For Parents/Guardians

1. **Register** - Create a new account
2. **Pay Service Fee** - Pay the non-refundable service fee (minimum ₦500)
3. **Add Students** - Add your child's information
4. **Apply for Loan** - Apply for school fee loan
5. **Make Payments** - Make installment payments

## Workflow

### Loan Application Process

1. Parent registers and pays service fee
2. Admin verifies service fee payment
3. Parent adds student information
4. Parent applies for loan
5. Admin reviews and approves/rejects loan
6. Admin disburses approved loan
7. Parent makes installment payments
8. Admin verifies payments
9. Loan is automatically marked as completed when fully paid

## Key Features

- **Service Fee**: Non-refundable one-time payment (minimum ₦500)
- **Loan Amount**: Minimum ₦1,000
- **Installments**: 2-12 months
- **Interest Rate**: Optional (can be 0% for interest-free loans)
- **Payment Methods**: Bank Transfer, Card Payment, Cash, Bank Deposit

## Support

For issues or questions, contact the system administrator.

