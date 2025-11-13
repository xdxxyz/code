def format_date(date):
    """Format a date object to a string in YYYY-MM-DD format."""
    return date.strftime("%Y-%m-%d")

def calculate_total_amount(transactions):
    """Calculate the total amount from a list of transactions."""
    return sum(transaction.amount for transaction in transactions)

def validate_email(email):
    """Validate the format of an email address."""
    import re
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern, email) is not None

def generate_unique_id(existing_ids):
    """Generate a unique ID not present in the existing IDs."""
    import uuid
    new_id = str(uuid.uuid4())
    while new_id in existing_ids:
        new_id = str(uuid.uuid4())
    return new_id

def parse_csv(file_path):
    """Parse a CSV file and return a list of dictionaries."""
    import csv
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        return [row for row in reader]