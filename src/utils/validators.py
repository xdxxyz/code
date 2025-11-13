def is_valid_email(email):
    import re
    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(email_regex, email) is not None

def is_valid_username(username):
    return len(username) >= 3 and len(username) <= 20

def is_valid_password(password):
    return len(password) >= 8

def is_valid_amount(amount):
    return isinstance(amount, (int, float)) and amount >= 0

def is_valid_date(date_string):
    from datetime import datetime
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def is_valid_tag_name(tag_name):
    return len(tag_name) > 0 and len(tag_name) <= 30

def is_valid_template_name(template_name):
    return len(template_name) > 0 and len(template_name) <= 50

def is_valid_debt_amount(principal):
    return isinstance(principal, (int, float)) and principal > 0

def is_valid_interest_rate(interest_rate):
    return isinstance(interest_rate, (int, float)) and 0 <= interest_rate <= 100

def is_valid_due_date(due_date_string):
    return is_valid_date(due_date_string)  # Reuse the date validation

def validate_user_registration(username, email, password):
    if not is_valid_username(username):
        return "Invalid username. Must be between 3 and 20 characters."
    if not is_valid_email(email):
        return "Invalid email format."
    if not is_valid_password(password):
        return "Password must be at least 8 characters long."
    return None

def validate_transaction(amount, date, description):
    if not is_valid_amount(amount):
        return "Invalid amount. Must be a non-negative number."
    if not is_valid_date(date):
        return "Invalid date format. Use YYYY-MM-DD."
    if len(description) > 100:
        return "Description is too long. Maximum 100 characters."
    return None

def validate_tag(tag_name):
    if not is_valid_tag_name(tag_name):
        return "Invalid tag name. Must be between 1 and 30 characters."
    return None

def validate_template(template_name, default_amount):
    if not is_valid_template_name(template_name):
        return "Invalid template name. Must be between 1 and 50 characters."
    if not is_valid_amount(default_amount):
        return "Invalid default amount. Must be a non-negative number."
    return None

def validate_debt(principal, interest_rate, due_date):
    if not is_valid_debt_amount(principal):
        return "Invalid principal amount. Must be greater than 0."
    if not is_valid_interest_rate(interest_rate):
        return "Invalid interest rate. Must be between 0 and 100."
    if not is_valid_due_date(due_date):
        return "Invalid due date format. Use YYYY-MM-DD."
    return None