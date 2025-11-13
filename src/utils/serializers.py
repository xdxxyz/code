from datetime import datetime
import json

def serialize_user(user):
    return {
        'user_id': user.user_id,
        'username': user.username,
        'email': user.email
    }

def deserialize_user(data):
    return User(
        user_id=data['user_id'],
        username=data['username'],
        email=data['email']
    )

def serialize_transaction(transaction):
    return {
        'record_id': transaction.record_id,
        'amount': transaction.amount,
        'type': transaction.type,
        'date': transaction.date.isoformat(),
        'description': transaction.description
    }

def deserialize_transaction(data):
    return Transaction(
        record_id=data['record_id'],
        amount=data['amount'],
        type=data['type'],
        date=datetime.fromisoformat(data['date']),
        description=data['description']
    )

def serialize_tag(tag):
    return {
        'tag_id': tag.tag_id,
        'tag_name': tag.tag_name,
        'color': tag.color
    }

def deserialize_tag(data):
    return Tag(
        tag_id=data['tag_id'],
        tag_name=data['tag_name'],
        color=data['color']
    )

def serialize_template(template):
    return {
        'template_id': template.template_id,
        'template_name': template.template_name,
        'default_amount': template.default_amount,
        'default_tags': [serialize_tag(tag) for tag in template.default_tags]
    }

def deserialize_template(data):
    return Template(
        template_id=data['template_id'],
        template_name=data['template_name'],
        default_amount=data['default_amount'],
        default_tags=[deserialize_tag(tag) for tag in data['default_tags']]
    )

def serialize_debt(debt):
    return {
        'debt_id': debt.debt_id,
        'principal': debt.principal,
        'interest_rate': debt.interest_rate,
        'due_date': debt.due_date.isoformat(),
        'debt_type': debt.debt_type
    }

def deserialize_debt(data):
    return Debt(
        debt_id=data['debt_id'],
        principal=data['principal'],
        interest_rate=data['interest_rate'],
        due_date=datetime.fromisoformat(data['due_date']),
        debt_type=data['debt_type']
    )

def serialize_report(report):
    return {
        'report_id': report.report_id,
        'period_type': report.period_type,
        'generation_date': report.generation_date.isoformat()
    }

def deserialize_report(data):
    return ReportGenerator(
        report_id=data['report_id'],
        period_type=data['period_type'],
        generation_date=datetime.fromisoformat(data['generation_date'])
    )

def serialize_to_json(obj):
    return json.dumps(obj)

def deserialize_from_json(json_str):
    return json.loads(json_str)