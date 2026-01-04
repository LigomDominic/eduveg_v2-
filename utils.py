"""
Utility functions for EduVeg Platform
"""
import random
import string
from datetime import datetime, date
from dateutil.relativedelta import relativedelta

def generate_loan_number():
    """Generate unique loan number"""
    timestamp = datetime.now().strftime('%Y%m%d')
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f'EDF-{timestamp}-{random_str}'

def generate_payment_reference():
    """Generate unique payment reference"""
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f'PAY-{timestamp}-{random_str}'

def generate_service_fee_reference():
    """Generate unique service fee transaction reference"""
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f'SVC-{timestamp}-{random_str}'

def calculate_installment_amount(loan_amount, interest_rate, installment_count):
    """Calculate installment amount"""
    if interest_rate > 0:
        total_amount = float(loan_amount) * (1 + float(interest_rate) / 100)
    else:
        total_amount = float(loan_amount)
    
    installment_amount = total_amount / installment_count
    return round(installment_amount, 2), round(total_amount, 2)

def calculate_due_date(start_date, installment_count):
    """Calculate final due date based on installment count (assuming monthly payments)"""
    if isinstance(start_date, datetime):
        start_date = start_date.date()
    return start_date + relativedelta(months=installment_count)

def format_currency(amount):
    """Format amount as Nigerian Naira"""
    return f'₦{amount:,.2f}'

def format_phone(phone):
    """Format Nigerian phone number"""
    phone = phone.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')
    if phone.startswith('0'):
        phone = '+234' + phone[1:]
    elif not phone.startswith('+234'):
        phone = '+234' + phone
    return phone

# Nigerian States
NIGERIAN_STATES = [
    'Abia', 'Adamawa', 'Akwa Ibom', 'Anambra', 'Bauchi', 'Bayelsa',
    'Benue', 'Borno', 'Cross River', 'Delta', 'Ebonyi', 'Edo',
    'Ekiti', 'Enugu', 'FCT', 'Gombe', 'Imo', 'Jigawa',
    'Kaduna', 'Kano', 'Katsina', 'Kebbi', 'Kogi', 'Kwara',
    'Lagos', 'Nasarawa', 'Niger', 'Ogun', 'Ondo', 'Osun',
    'Oyo', 'Plateau', 'Rivers', 'Sokoto', 'Taraba', 'Yobe', 'Zamfara'
]

# Nigerian Curriculum Class Levels (defaults for seeding)
DEFAULT_CLASS_LEVELS = [
    {'name': 'Primary 1', 'category': 'primary', 'display_order': 1},
    {'name': 'Primary 2', 'category': 'primary', 'display_order': 2},
    {'name': 'Primary 3', 'category': 'primary', 'display_order': 3},
    {'name': 'Primary 4', 'category': 'primary', 'display_order': 4},
    {'name': 'Primary 5', 'category': 'primary', 'display_order': 5},
    {'name': 'Primary 6', 'category': 'primary', 'display_order': 6},
    {'name': 'JSS 1', 'category': 'junior_secondary', 'display_order': 10},
    {'name': 'JSS 2', 'category': 'junior_secondary', 'display_order': 11},
    {'name': 'JSS 3', 'category': 'junior_secondary', 'display_order': 12},
    {'name': 'SS 1', 'category': 'senior_secondary', 'display_order': 20},
    {'name': 'SS 2', 'category': 'senior_secondary', 'display_order': 21},
    {'name': 'SS 3', 'category': 'senior_secondary', 'display_order': 22}
]

# Identification types for Nigeria
IDENTIFICATION_TYPES = [
    ('nin', 'National Identity Number (NIN)'),
    ('bvn', 'Bank Verification Number (BVN)'),
    ('drivers_license', "Driver's License"),
    ('international_passport', 'International Passport')
]

IDENTIFICATION_TYPE_LABELS = {value: label for value, label in IDENTIFICATION_TYPES}


# Email notification functions
def send_email(subject, recipients, template, **kwargs):
    """
    Send an email
    
    Args:
        subject: Email subject
        recipients: List of recipient email addresses
        template: Template name (without .html extension)
        **kwargs: Template variables
    """
    from flask import render_template, current_app
    from flask_mail import Message
    from extensions import mail
    from threading import Thread
    
    if not recipients or not isinstance(recipients, list):
        return False
    
    # Filter out None or empty recipients
    recipients = [r for r in recipients if r]
    if not recipients:
        return False
    
    # Check if email notifications are enabled in settings
    from models import AppSettings
    settings = AppSettings.get_settings()
    if not settings or not settings.email_notifications_enabled:
        current_app.logger.info(f'Email notifications disabled in settings: {subject} to {recipients}')
        return True
    
    # Check if email sending is suppressed (for testing)
    if current_app.config.get('MAIL_SUPPRESS_SEND', False):
        current_app.logger.info(f'Email suppressed: {subject} to {recipients}')
        return True
    
    # Use email settings from database if available
    from_name = settings.email_from_name or 'EduVeg'
    from_address = settings.email_from_address or current_app.config.get('MAIL_DEFAULT_SENDER', 'noreply@eduveg.com')
    reply_to = settings.email_reply_to or from_address
    
    def send_async_email(app, msg):
        """Send email asynchronously"""
        with app.app_context():
            try:
                mail.send(msg)
            except Exception as e:
                current_app.logger.error(f'Failed to send email: {str(e)}')
    
    try:
        # Format sender as "Name <email@domain.com>"
        sender = f'{from_name} <{from_address}>'
        
        # If custom_message_body is provided, render it as a template with the context variables
        if 'custom_message_body' in kwargs and kwargs['custom_message_body']:
            from flask import render_template_string
            try:
                # Render the custom message body as a template with all available context variables
                rendered_body = render_template_string(kwargs['custom_message_body'], **{k: v for k, v in kwargs.items() if k != 'custom_message_body'})
                kwargs['custom_message_body'] = rendered_body
            except Exception as e:
                # If rendering fails, use the original string
                current_app.logger.warning(f'Failed to render custom message body: {str(e)}')
        
        msg = Message(
            subject=subject,
            recipients=recipients,
            html=render_template(f'emails/{template}.html', **kwargs),
            sender=sender,
            reply_to=reply_to
        )
        
        # Send email asynchronously to avoid blocking
        app = current_app._get_current_object()
        thread = Thread(target=send_async_email, args=(app, msg))
        thread.daemon = True
        thread.start()
        return True
    except Exception as e:
        current_app.logger.error(f'Error sending email: {str(e)}')
        return False


def send_welcome_email(user):
    """Send welcome email after successful registration"""
    from models import AppSettings
    settings = AppSettings.get_settings()
    if not settings or not settings.email_send_welcome:
        return False
    
    # Get custom message body if available
    custom_message_body = settings.email_welcome_body if settings.email_welcome_body else None
    
    send_email(
        subject='Welcome to EduVeg - School Fee Lending Platform',
        recipients=[user.email],
        template='welcome',
        user=user,
        custom_message_body=custom_message_body
    )


def send_payment_confirmation_email(user, payment, payment_type='loan'):
    """Send payment confirmation email"""
    from models import AppSettings
    settings = AppSettings.get_settings()
    if not settings or not settings.email_send_payment_confirmation:
        return False
    
    # Get custom message body if available
    custom_message_body = settings.email_payment_confirmation_body if settings.email_payment_confirmation_body else None
    
    if payment_type == 'loan':
        send_email(
            subject=f'Payment Confirmation - {payment.payment_reference}',
            recipients=[user.email],
            template='payment_confirmation',
            user=user,
            payment=payment,
            payment_type='loan',
            custom_message_body=custom_message_body
        )
    else:
        send_email(
            subject=f'Service Fee Payment Confirmation - {payment.transaction_reference or "N/A"}',
            recipients=[user.email],
            template='payment_confirmation',
            user=user,
            payment=payment,
            payment_type='service_fee',
            custom_message_body=custom_message_body
        )


def send_loan_approval_email(user, loan):
    """Send loan approval notification email"""
    from models import AppSettings
    settings = AppSettings.get_settings()
    if not settings or not settings.email_send_loan_approval:
        return False
    
    # Get custom message body if available
    custom_message_body = settings.email_loan_approval_body if settings.email_loan_approval_body else None
    
    send_email(
        subject=f'Loan Approved - {loan.loan_number}',
        recipients=[user.email],
        template='loan_approval',
        user=user,
        loan=loan,
        custom_message_body=custom_message_body
    )


# Penalty and Reward Functions
def calculate_penalty_amount(loan, overdue_days, penalty_rate=0.05):
    """
    Calculate penalty amount for overdue loan
    Default: 5% of installment amount per month (or fraction thereof)
    """
    if overdue_days <= 0:
        return 0.0
    
    # Calculate penalty: 5% of installment amount per 30 days (or fraction)
    months_overdue = (overdue_days / 30.0)
    penalty = float(loan.installment_amount) * penalty_rate * months_overdue
    
    # Cap penalty at 50% of remaining balance
    max_penalty = float(loan.balance) * 0.5
    return min(penalty, max_penalty)


def apply_penalty_to_loan(loan, overdue_days, penalty_type='late_payment', reason=None):
    """Apply penalty to a loan"""
    from extensions import db
    from models import LoanPenalty
    
    # Check if penalty already exists for this period
    existing_penalty = LoanPenalty.query.filter_by(
        loan_id=loan.id,
        status='pending',
        penalty_type=penalty_type
    ).first()
    
    if existing_penalty:
        # Update existing penalty
        existing_penalty.overdue_days = overdue_days
        existing_penalty.penalty_amount = calculate_penalty_amount(loan, overdue_days)
        if reason:
            existing_penalty.reason = reason
        db.session.commit()
        return existing_penalty
    
    # Create new penalty
    penalty_amount = calculate_penalty_amount(loan, overdue_days)
    
    penalty = LoanPenalty(
        loan_id=loan.id,
        user_id=loan.user_id,
        penalty_amount=penalty_amount,
        overdue_days=overdue_days,
        penalty_type=penalty_type,
        reason=reason or f'Loan overdue by {overdue_days} days',
        status='pending'
    )
    
    db.session.add(penalty)
    
    # Mark loan as defaulted if overdue 30+ days
    if overdue_days >= 30 and loan.status == 'active':
        loan.status = 'defaulted'
    
    db.session.commit()
    return penalty


def check_and_apply_penalties():
    """Check all active loans and apply penalties for overdue ones"""
    from extensions import db
    from models import Loan
    
    active_loans = Loan.query.filter_by(status='active').all()
    penalties_applied = 0
    
    for loan in active_loans:
        overdue_days = loan.days_overdue
        if overdue_days > 0:
            # Determine penalty type
            if overdue_days >= 90:
                penalty_type = 'intentional_default'
                reason = f'Loan overdue by {overdue_days} days - Potential intentional default'
            elif overdue_days >= 30:
                penalty_type = 'default'
                reason = f'Loan defaulted - {overdue_days} days overdue'
            else:
                penalty_type = 'late_payment'
                reason = f'Late payment - {overdue_days} days overdue'
            
            apply_penalty_to_loan(loan, overdue_days, penalty_type, reason)
            penalties_applied += 1
    
    return penalties_applied


def calculate_payment_timeliness(payment, expected_date):
    """Calculate if payment was early, on-time, or late"""
    from datetime import date
    
    if isinstance(payment.payment_date, datetime):
        payment_date = payment.payment_date.date()
    else:
        payment_date = payment.payment_date
    
    if isinstance(expected_date, datetime):
        expected_date = expected_date.date()
    
    days_diff = (payment_date - expected_date).days
    
    if days_diff < -3:  # Paid more than 3 days early
        return 'early', abs(days_diff)
    elif days_diff <= 3:  # Paid within 3 days of due date (on-time window)
        return 'on_time', 0
    else:  # Paid late
        return 'late', days_diff


def award_reward_for_timely_payment(user, loan, payment, payment_timeliness):
    """Award reward for timely or early payment"""
    from extensions import db
    from models import UserReward, UserCreditScore
    from datetime import timedelta
    
    reward = None
    credit_boost = 0
    
    if payment_timeliness[0] == 'early':
        # Early payment reward
        days_early = payment_timeliness[1]
        if days_early >= 7:
            reward_amount = float(loan.installment_amount) * 0.02  # 2% discount
            credit_boost = 5
            description = f'Early payment reward - Paid {days_early} days early'
        else:
            reward_amount = float(loan.installment_amount) * 0.01  # 1% discount
            credit_boost = 3
            description = f'Early payment reward - Paid {days_early} days early'
        
        reward = UserReward(
            user_id=user.id,
            loan_id=loan.id,
            reward_type='early_payment',
            reward_amount=reward_amount,
            reward_description=description,
            credit_score_boost=credit_boost,
            status='active',
            expires_at=datetime.utcnow() + timedelta(days=365)  # Valid for 1 year
        )
        db.session.add(reward)
    
    elif payment_timeliness[0] == 'on_time':
        # On-time payment reward
        credit_boost = 2
        reward = UserReward(
            user_id=user.id,
            loan_id=loan.id,
            reward_type='timely_payment',
            reward_amount=0.00,  # No cash reward, just credit boost
            reward_description='On-time payment reward',
            credit_score_boost=credit_boost,
            status='active',
            expires_at=datetime.utcnow() + timedelta(days=365)
        )
        db.session.add(reward)
    
    # Update credit score
    credit_score = UserCreditScore.query.filter_by(user_id=user.id).first()
    if not credit_score:
        credit_score = UserCreditScore(user_id=user.id, score=100)
        db.session.add(credit_score)
    
    credit_score.score = min(100, credit_score.score + credit_boost)  # Cap at 100
    
    if payment_timeliness[0] == 'early':
        credit_score.total_payments_early += 1
    elif payment_timeliness[0] == 'on_time':
        credit_score.total_payments_on_time += 1
    else:
        credit_score.total_payments_late += 1
    
    db.session.commit()
    return reward


def check_and_award_perfect_record_reward(user):
    """Check if user has perfect repayment record and award bonus"""
    from extensions import db
    from models import UserReward, UserCreditScore, Loan
    
    # Get all completed loans for user
    completed_loans = Loan.query.filter_by(
        user_id=user.id,
        status='completed'
    ).all()
    
    if len(completed_loans) < 3:  # Need at least 3 completed loans
        return None
    
    # Check if all loans were completed without defaults
    has_defaults = any(loan.status == 'defaulted' for loan in user.loans)
    if has_defaults:
        return None
    
    # Check if user already has this reward
    existing_reward = UserReward.query.filter_by(
        user_id=user.id,
        reward_type='perfect_record',
        status='active'
    ).first()
    
    if existing_reward:
        return None
    
    # Award perfect record reward
    reward = UserReward(
        user_id=user.id,
        reward_type='perfect_record',
        reward_amount=1000.00,  # ₦1000 bonus
        reward_description=f'Perfect repayment record - {len(completed_loans)} loans completed on time',
        credit_score_boost=10,
        status='active',
        expires_at=datetime.utcnow() + timedelta(days=365)
    )
    db.session.add(reward)
    
    # Update credit score
    credit_score = UserCreditScore.query.filter_by(user_id=user.id).first()
    if not credit_score:
        credit_score = UserCreditScore(user_id=user.id, score=100)
        db.session.add(credit_score)
    
    credit_score.score = min(100, credit_score.score + 10)
    credit_score.completed_loans = len(completed_loans)
    db.session.commit()
    
    return reward


def update_user_credit_score(user):
    """Update user's credit score based on all loan and payment history"""
    from extensions import db
    from models import UserCreditScore, Loan, Payment
    from datetime import date
    
    credit_score = UserCreditScore.query.filter_by(user_id=user.id).first()
    if not credit_score:
        credit_score = UserCreditScore(user_id=user.id, score=100)
        db.session.add(credit_score)
    
    # Get all loans
    all_loans = Loan.query.filter_by(user_id=user.id).all()
    completed_loans = [l for l in all_loans if l.status == 'completed']
    defaulted_loans = [l for l in all_loans if l.status == 'defaulted']
    active_loans = [l for l in all_loans if l.status == 'active']
    
    # Calculate payment statistics
    all_payments = Payment.query.join(Loan).filter(Loan.user_id == user.id).all()
    completed_payments = [p for p in all_payments if p.status == 'completed']
    
    # Calculate average delay
    total_delay = 0
    delayed_payments = 0
    for payment in completed_payments:
        loan = payment.loan
        if loan.disbursement_date:
            # Calculate expected payment date
            from dateutil.relativedelta import relativedelta
            completed_before = len([p for p in loan.payments if p.status == 'completed' and p.payment_date < payment.payment_date])
            if isinstance(loan.disbursement_date, datetime):
                expected_date = loan.disbursement_date.date() + relativedelta(months=completed_before + 1)
            else:
                expected_date = loan.disbursement_date + relativedelta(months=completed_before + 1)
            
            if isinstance(payment.payment_date, datetime):
                payment_date = payment.payment_date.date()
            else:
                payment_date = payment.payment_date
            
            delay = (payment_date - expected_date).days
            if delay > 0:
                total_delay += delay
                delayed_payments += 1
    
    # Update statistics
    credit_score.total_loans = len(all_loans)
    credit_score.completed_loans = len(completed_loans)
    credit_score.defaulted_loans = len(defaulted_loans)
    
    if delayed_payments > 0:
        credit_score.average_payment_delay_days = total_delay / delayed_payments
    else:
        credit_score.average_payment_delay_days = 0.00
    
    # Calculate score (starts at 100)
    score = 100
    
    # Deduct for defaults
    score -= len(defaulted_loans) * 20
    
    # Deduct for late payments
    score -= credit_score.total_payments_late * 2
    
    # Add for on-time payments
    score += credit_score.total_payments_on_time * 1
    
    # Add for early payments
    score += credit_score.total_payments_early * 2
    
    # Deduct for average delay
    if credit_score.average_payment_delay_days > 0:
        score -= int(credit_score.average_payment_delay_days) * 1
    
    # Bonus for completion rate
    if len(all_loans) > 0:
        completion_rate = len(completed_loans) / len(all_loans)
        if completion_rate >= 0.9:
            score += 10
        elif completion_rate >= 0.75:
            score += 5
    
    # Ensure score is between 0 and 100
    credit_score.score = max(0, min(100, score))
    credit_score.last_updated = datetime.utcnow()
    
    db.session.commit()
    return credit_score
