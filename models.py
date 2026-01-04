"""
Database Models for EduVeg Platform
"""

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from extensions import db


class ClassLevel(db.Model):
    """Class level definitions maintained by administrators"""
    __tablename__ = 'class_levels'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    category = db.Column(db.String(50))
    description = db.Column(db.Text)
    display_order = db.Column(db.Integer, default=0)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<ClassLevel {self.name}>'

class User(UserMixin, db.Model):
    """User model for parents, guardians, and administrators"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text)
    state = db.Column(db.String(100))  # Nigerian state
    lga = db.Column(db.String(100))  # Local Government Area
    city = db.Column(db.String(100))  # City
    postal_code = db.Column(db.String(20))  # Postal/ZIP code
    date_of_birth = db.Column(db.Date)  # Date of birth
    gender = db.Column(db.String(20))  # Male, Female, Other
    profile_picture = db.Column(db.String(255))  # Path to profile picture
    bio = db.Column(db.Text)  # Bio/About section
    # KYC fields - NIN and BVN for government verification
    nin = db.Column(db.String(11), unique=True, nullable=True, index=True)  # National Identification Number (11 digits)
    bvn = db.Column(db.String(11), unique=True, nullable=True, index=True)  # Bank Verification Number (11 digits)
    kyc_verified = db.Column(db.Boolean, default=False)  # Flag to track if KYC has been verified
    kyc_verified_at = db.Column(db.DateTime)  # Timestamp when KYC was verified
    role = db.Column(db.String(20), nullable=False, default='parent')  # parent, admin, school_admin
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    service_fees = db.relationship('ServiceFee', backref='user', lazy=True)
    loans = db.relationship('Loan', foreign_keys='Loan.user_id', backref='user', lazy=True)
    students = db.relationship('Student', backref='parent', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.email}>'

class School(db.Model):
    """School model for Nigerian schools"""
    __tablename__ = 'schools'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    school_code = db.Column(db.String(50), unique=True, nullable=False)
    address = db.Column(db.Text, nullable=False)
    state = db.Column(db.String(100), nullable=False)  # Nigerian state
    lga = db.Column(db.String(100))  # Local Government Area
    curriculum = db.Column(db.String(50), default='Nigerian')  # Nigerian curriculum
    school_type = db.Column(db.String(50))  # Primary, Secondary, Tertiary
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    school_admin_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)  # School administrator
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    students = db.relationship('Student', backref='school', lazy=True)
    loans = db.relationship('Loan', backref='school', lazy=True)
    school_admin = db.relationship('User', foreign_keys=[school_admin_id], backref='managed_school')
    
    def __repr__(self):
        return f'<School {self.name}>'

class Student(db.Model):
    """Student model"""
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    middle_name = db.Column(db.String(100))
    date_of_birth = db.Column(db.Date, nullable=False)
    admission_number = db.Column(db.String(50))
    class_level = db.Column(db.String(50), nullable=False)  # e.g., JSS1, SS2, Primary 5
    academic_session = db.Column(db.String(20), nullable=False)  # e.g., 2024/2025
    parent_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    school_id = db.Column(db.Integer, db.ForeignKey('schools.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    loans = db.relationship('Loan', backref='student', lazy=True)
    
    @property
    def full_name(self):
        if self.middle_name:
            return f"{self.first_name} {self.middle_name} {self.last_name}"
        return f"{self.first_name} {self.last_name}"
    
    def __repr__(self):
        return f'<Student {self.full_name}>'

class ServiceFee(db.Model):
    """Service fee payment model (non-refundable sign-up fee)"""
    __tablename__ = 'service_fees'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    payment_method = db.Column(db.String(50))  # bank_transfer, card, cash
    transaction_reference = db.Column(db.String(100), unique=True)
    status = db.Column(db.String(20), default='pending')  # pending, paid, failed
    paid_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<ServiceFee {self.transaction_reference}>'

class Loan(db.Model):
    """Loan model for school fee funding"""
    __tablename__ = 'loans'
    
    id = db.Column(db.Integer, primary_key=True)
    loan_number = db.Column(db.String(50), unique=True, nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    school_id = db.Column(db.Integer, db.ForeignKey('schools.id'), nullable=False)
    loan_amount = db.Column(db.Numeric(10, 2), nullable=False)
    interest_rate = db.Column(db.Numeric(5, 2), default=0.00)  # Can be 0 for interest-free
    total_amount = db.Column(db.Numeric(10, 2), nullable=False)  # loan_amount + interest
    installment_count = db.Column(db.Integer, nullable=False)  # Number of installments
    installment_amount = db.Column(db.Numeric(10, 2), nullable=False)
    status = db.Column(db.String(20), default='pending')  # pending, school_approved, approved, active, completed, defaulted
    application_date = db.Column(db.DateTime, default=datetime.utcnow)
    school_approval_date = db.Column(db.DateTime)  # When school manager approved
    school_approved_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)  # School manager who approved
    approval_date = db.Column(db.DateTime)  # When admin approved
    disbursement_date = db.Column(db.DateTime)
    due_date = db.Column(db.Date)  # Final payment due date
    # Initial payment fields
    initial_payment_required = db.Column(db.Numeric(10, 2), default=0.00)  # Amount required before disbursement
    initial_payment_paid = db.Column(db.Numeric(10, 2), default=0.00)  # Amount paid as initial payment
    initial_payment_date = db.Column(db.DateTime)  # Date when initial payment was completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    # Identification & KYC fields
    borrower_identification_type = db.Column(db.String(50))
    borrower_identification_number = db.Column(db.String(120))
    borrower_identification_document = db.Column(db.String(255))
    borrower_passport_photo = db.Column(db.String(255))
    guarantor_name = db.Column(db.String(200))
    guarantor_address = db.Column(db.Text)
    guarantor_identification_type = db.Column(db.String(50))
    guarantor_identification_number = db.Column(db.String(120))
    guarantor_identification_document = db.Column(db.String(255))
    
    # Relationships
    payments = db.relationship('Payment', backref='loan', lazy=True, order_by='Payment.payment_date')
    
    @property
    def amount_paid(self):
        return sum(p.amount for p in self.payments if p.status == 'completed')
    
    @property
    def balance(self):
        return float(self.total_amount) - float(self.amount_paid)
    
    @property
    def next_payment_due(self):
        """Calculate next payment due date"""
        if not self.payments or self.status != 'active':
            return None
        completed_payments = [p for p in self.payments if p.status == 'completed']
        if not completed_payments:
            return self.disbursement_date or self.application_date
        last_payment = max(completed_payments, key=lambda p: p.payment_date)
        # Assuming monthly installments
        from dateutil.relativedelta import relativedelta
        return last_payment.payment_date + relativedelta(months=1)
    
    @property
    def days_overdue(self):
        """Calculate number of days the loan is overdue"""
        if self.status not in ('active', 'defaulted'):
            return 0
        
        # Calculate expected payment dates
        if not self.disbursement_date:
            return 0
        
        from dateutil.relativedelta import relativedelta
        from datetime import date
        
        completed_payments = [p for p in self.payments if p.status == 'completed']
        num_completed = len(completed_payments)
        
        # If all installments are paid, check if final due date is passed
        if num_completed >= self.installment_count:
            if self.due_date and date.today() > self.due_date:
                return (date.today() - self.due_date).days
            return 0
        
        # Calculate next expected payment date
        if isinstance(self.disbursement_date, datetime):
            next_due = self.disbursement_date.date() + relativedelta(months=num_completed + 1)
        else:
            next_due = self.disbursement_date + relativedelta(months=num_completed + 1)
        
        if date.today() > next_due:
            return (date.today() - next_due).days
        return 0
    
    @property
    def is_overdue(self):
        """Check if loan is overdue"""
        return self.days_overdue > 0
    
    @property
    def is_defaulted(self):
        """Check if loan should be marked as defaulted (30+ days overdue)"""
        return self.days_overdue >= 30
    
    def __repr__(self):
        return f'<Loan {self.loan_number}>'

class Payment(db.Model):
    """Payment model for installment payments"""
    __tablename__ = 'payments'
    
    id = db.Column(db.Integer, primary_key=True)
    payment_reference = db.Column(db.String(100), unique=True, nullable=False, index=True)
    loan_id = db.Column(db.Integer, db.ForeignKey('loans.id'), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    payment_method = db.Column(db.String(50))  # bank_transfer, card, cash, bank_deposit
    payment_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='pending')  # pending, completed, failed
    transaction_reference = db.Column(db.String(100))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Payment {self.payment_reference}>'


class LoanPenalty(db.Model):
    """Penalty model for loan defaulters"""
    __tablename__ = 'loan_penalties'
    
    id = db.Column(db.Integer, primary_key=True)
    loan_id = db.Column(db.Integer, db.ForeignKey('loans.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    penalty_amount = db.Column(db.Numeric(10, 2), nullable=False)
    overdue_days = db.Column(db.Integer, nullable=False)  # Number of days overdue
    penalty_type = db.Column(db.String(50), default='late_payment')  # late_payment, default, intentional_default
    reason = db.Column(db.Text)  # Reason for penalty
    status = db.Column(db.String(20), default='pending')  # pending, paid, waived
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    paid_at = db.Column(db.DateTime)
    waived_at = db.Column(db.DateTime)
    waived_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)  # Admin who waived
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    loan = db.relationship('Loan', backref='penalties')
    user = db.relationship('User', foreign_keys=[user_id], backref='penalties')
    waived_by_user = db.relationship('User', foreign_keys=[waived_by])
    
    def __repr__(self):
        return f'<LoanPenalty {self.id} - Loan {self.loan_id}>'


class UserReward(db.Model):
    """Reward model for good customers with timely repayments"""
    __tablename__ = 'user_rewards'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    reward_type = db.Column(db.String(50), nullable=False)  # timely_payment, early_payment, perfect_record, loyalty
    reward_amount = db.Column(db.Numeric(10, 2), default=0.00)  # Cash reward or discount
    reward_description = db.Column(db.Text)
    loan_id = db.Column(db.Integer, db.ForeignKey('loans.id'), nullable=True)  # Associated loan if applicable
    credit_score_boost = db.Column(db.Integer, default=0)  # Points added to credit score
    status = db.Column(db.String(20), default='active')  # active, redeemed, expired
    awarded_at = db.Column(db.DateTime, default=datetime.utcnow)
    expires_at = db.Column(db.DateTime)  # Optional expiration date
    redeemed_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref='rewards')
    loan = db.relationship('Loan', backref='rewards')
    
    def __repr__(self):
        return f'<UserReward {self.id} - User {self.user_id}>'


class UserCreditScore(db.Model):
    """Credit score tracking for users based on repayment behavior"""
    __tablename__ = 'user_credit_scores'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    score = db.Column(db.Integer, default=100)  # Base score of 100, can go up or down
    total_loans = db.Column(db.Integer, default=0)
    completed_loans = db.Column(db.Integer, default=0)
    defaulted_loans = db.Column(db.Integer, default=0)
    total_payments_on_time = db.Column(db.Integer, default=0)
    total_payments_late = db.Column(db.Integer, default=0)
    total_payments_early = db.Column(db.Integer, default=0)
    average_payment_delay_days = db.Column(db.Numeric(5, 2), default=0.00)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref='credit_score')
    
    @property
    def score_category(self):
        """Get credit score category"""
        if self.score >= 90:
            return 'Excellent'
        elif self.score >= 75:
            return 'Good'
        elif self.score >= 60:
            return 'Fair'
        elif self.score >= 45:
            return 'Poor'
        else:
            return 'Very Poor'
    
    def __repr__(self):
        return f'<UserCreditScore User {self.user_id} - Score {self.score}>'


class PasswordResetToken(db.Model):
    """Password reset token model for password reset functionality"""
    __tablename__ = 'password_reset_tokens'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    token = db.Column(db.String(255), unique=True, nullable=False, index=True)
    expires_at = db.Column(db.DateTime, nullable=False)
    used = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    user = db.relationship('User', backref='password_reset_tokens')
    
    def is_valid(self):
        """Check if token is valid (not used and not expired)"""
        from datetime import datetime
        return not self.used and datetime.utcnow() < self.expires_at
    
    def __repr__(self):
        return f'<PasswordResetToken {self.token[:10]}...>'

class SchoolRegistration(db.Model):
    """School registration payment model"""
    __tablename__ = 'school_registrations'
    
    id = db.Column(db.Integer, primary_key=True)
    school_id = db.Column(db.Integer, db.ForeignKey('schools.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)  # School manager who registered
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    payment_method = db.Column(db.String(50))  # paystack, cash
    transaction_reference = db.Column(db.String(100), unique=True)
    status = db.Column(db.String(20), default='pending')  # pending, paid, failed
    paid_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    school = db.relationship('School', backref='registrations')
    user = db.relationship('User', backref='school_registrations')
    
    def __repr__(self):
        return f'<SchoolRegistration {self.transaction_reference}>'

class AppSettings(db.Model):
    """Application-wide feature toggles and settings"""
    __tablename__ = 'app_settings'

    id = db.Column(db.Integer, primary_key=True)
    parent_can_view_loans = db.Column(db.Boolean, default=True)
    parent_can_apply_loans = db.Column(db.Boolean, default=True)
    parent_can_manage_students = db.Column(db.Boolean, default=True)
    parent_can_view_payments = db.Column(db.Boolean, default=True)
    parent_can_pay_service_fee = db.Column(db.Boolean, default=True)
    school_admin_can_view_loans = db.Column(db.Boolean, default=True)
    school_admin_can_view_students = db.Column(db.Boolean, default=True)
    school_admin_can_manage_school = db.Column(db.Boolean, default=True)
    maintenance_mode = db.Column(db.Boolean, default=False)
    service_fee_amount = db.Column(db.Numeric(10, 2), default=500.00)
    default_interest_rate = db.Column(db.Numeric(5, 2), default=0.00)
    initial_loan_payment_percentage = db.Column(db.Numeric(5, 2), default=30.00)  # Percentage of loan amount required before disbursement
    require_bvn_nin_on_signup = db.Column(db.Boolean, default=True)  # Require BVN or NIN during registration
    school_registration_fee = db.Column(db.Numeric(10, 2), default=10000.00)  # Amount required for school registration
    school_admin_can_approve_loans = db.Column(db.Boolean, default=True)  # Allow school admins to approve loans
    school_admin_can_view_parents = db.Column(db.Boolean, default=True)  # Allow school admins to view parent details
    landing_hero_title = db.Column(db.String(200))
    landing_hero_subtitle = db.Column(db.Text)
    landing_primary_cta_label = db.Column(db.String(120))
    landing_primary_cta_url = db.Column(db.String(255))
    landing_secondary_cta_label = db.Column(db.String(120))
    landing_secondary_cta_url = db.Column(db.String(255))
    landing_support_email = db.Column(db.String(120))
    landing_support_phone = db.Column(db.String(50))
    landing_feature_parent_title = db.Column(db.String(150))
    landing_feature_parent_text = db.Column(db.Text)
    landing_feature_school_title = db.Column(db.String(150))
    landing_feature_school_text = db.Column(db.Text)
    landing_feature_finance_title = db.Column(db.String(150))
    landing_feature_finance_text = db.Column(db.Text)
    landing_clients_intro = db.Column(db.Text)
    landing_clients_parent_text = db.Column(db.Text)
    landing_clients_school_text = db.Column(db.Text)
    landing_clients_finance_text = db.Column(db.Text)
    landing_capability_one_text = db.Column(db.Text)
    landing_capability_two_text = db.Column(db.Text)
    landing_capability_three_text = db.Column(db.Text)
    landing_contact_headline = db.Column(db.String(200))
    landing_contact_subheadline = db.Column(db.Text)
    landing_hero_image = db.Column(db.String(255))
    # Email notification settings
    email_notifications_enabled = db.Column(db.Boolean, default=True)
    email_send_welcome = db.Column(db.Boolean, default=True)
    email_send_payment_confirmation = db.Column(db.Boolean, default=True)
    email_send_loan_approval = db.Column(db.Boolean, default=True)
    email_from_name = db.Column(db.String(100), default='EduVeg')
    email_from_address = db.Column(db.String(120))
    email_reply_to = db.Column(db.String(120))
    # Email message body templates
    email_welcome_body = db.Column(db.Text)
    email_payment_confirmation_body = db.Column(db.Text)
    email_loan_approval_body = db.Column(db.Text)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @classmethod
    def get_settings(cls):
        """Return the settings row, creating defaults if missing"""
        settings = cls.query.first()
        if not settings:
            settings = cls()
            db.session.add(settings)
            db.session.commit()
        updated = False
        if settings.service_fee_amount is None:
            settings.service_fee_amount = 500.00
            updated = True
        if settings.default_interest_rate is None:
            settings.default_interest_rate = 0.00
            updated = True
        defaults = {
            'landing_hero_title': 'Flexible School Fee Financing for Nigerian Families',
            'landing_hero_subtitle': 'EduVeg connects parents, schools, and lending partners to make education more affordable with transparent loan options and real-time tracking.',
            'landing_primary_cta_label': 'Get Started',
            'landing_primary_cta_url': '/auth/register',
            'landing_secondary_cta_label': 'Parent / School Login',
            'landing_secondary_cta_url': '/auth/login',
            'landing_support_email': 'hello@eduveg.com',
            'landing_support_phone': '+234 800 000 0000',
            'landing_feature_parent_title': 'Smart Financing for Parents',
            'landing_feature_parent_text': 'Access tailored school fee loans, stay on top of approvals, and manage repayments seamlessly.',
            'landing_feature_school_title': 'Operational Clarity for Schools',
            'landing_feature_school_text': 'Monitor student enrollments, pending fees, and loan statuses from a single dashboard.',
            'landing_feature_finance_title': 'Risk Visibility for Finance Teams',
            'landing_feature_finance_text': 'Configure service fees, interest policies, and generate printable reports for compliance.',
            'landing_clients_intro': 'EduVeg empowers the key players in Nigeria\'s education ecosystem with tools designed for transparency and growth.',
            'landing_clients_parent_text': 'Parents and guardians seeking flexible payment options and insight into their children\'s school finances.',
            'landing_clients_school_text': 'Private and mission schools looking for structured approval workflows and reliable cashflow management.',
            'landing_clients_finance_text': 'Microfinance institutions and lending cooperatives delivering education-focused credit products.',
            'landing_capability_one_text': 'Real-time tracking for service fees, loan approvals, and repayment milestones.',
            'landing_capability_two_text': 'Print-ready receipts and reports for audits and strategic planning.',
            'landing_capability_three_text': 'Configurable service fee and interest policies aligned with your objectives.',
            'landing_contact_headline': 'Ready to transform school fee financing?',
            'landing_contact_subheadline': 'Create your EduVeg account in minutes and start supporting more families today.'
        }
        for attr, value in defaults.items():
            if getattr(settings, attr) is None:
                setattr(settings, attr, value)
                updated = True
        # Set default email notification settings if not set
        if settings.email_from_name is None:
            settings.email_from_name = 'EduVeg'
            updated = True
        if settings.email_from_address is None:
            settings.email_from_address = 'noreply@eduveg.com'
            updated = True
        if settings.email_reply_to is None:
            settings.email_reply_to = 'support@eduveg.com'
            updated = True
        if updated:
            db.session.commit()
        return settings

