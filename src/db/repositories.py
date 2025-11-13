from sqlalchemy import create_engine, Column, String, Float, Date, Integer, ForeignKey
from sqlalchemy.orm import sessionmaker, relationship, declarative_base
from sqlalchemy.exc import IntegrityError

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    
    user_id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    
    transactions = relationship("Transaction", back_populates="user")
    templates = relationship("Template", back_populates="user")
    debts = relationship("Debt", back_populates="user")

class Transaction(Base):
    __tablename__ = 'transactions'
    
    record_id = Column(Integer, primary_key=True)
    amount = Column(Float, nullable=False)
    type = Column(String, nullable=False)
    date = Column(Date, nullable=False)
    description = Column(String)
    user_id = Column(Integer, ForeignKey('users.user_id'))
    
    user = relationship("User", back_populates="transactions")
    tags = relationship("Tag", secondary="transaction_tags")

class Tag(Base):
    __tablename__ = 'tags'
    
    tag_id = Column(Integer, primary_key=True)
    tag_name = Column(String, nullable=False)
    color = Column(String)
    
    transactions = relationship("Transaction", secondary="transaction_tags")

class TransactionTag(Base):
    __tablename__ = 'transaction_tags'
    
    transaction_id = Column(Integer, ForeignKey('transactions.record_id'), primary_key=True)
    tag_id = Column(Integer, ForeignKey('tags.tag_id'), primary_key=True)

class Template(Base):
    __tablename__ = 'templates'
    
    template_id = Column(Integer, primary_key=True)
    template_name = Column(String, nullable=False)
    default_amount = Column(Float)
    user_id = Column(Integer, ForeignKey('users.user_id'))
    
    user = relationship("User", back_populates="templates")
    default_tags = relationship("Tag", secondary="template_tags")

class TemplateTag(Base):
    __tablename__ = 'template_tags'
    
    template_id = Column(Integer, ForeignKey('templates.template_id'), primary_key=True)
    tag_id = Column(Integer, ForeignKey('tags.tag_id'), primary_key=True)

class Debt(Base):
    __tablename__ = 'debts'
    
    debt_id = Column(Integer, primary_key=True)
    principal = Column(Float, nullable=False)
    interest_rate = Column(Float, nullable=False)
    due_date = Column(Date, nullable=False)
    debt_type = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey('users.user_id'))
    
    user = relationship("User", back_populates="debts")

class Report(Base):
    __tablename__ = 'reports'
    
    report_id = Column(Integer, primary_key=True)
    period_type = Column(String, nullable=False)
    generation_date = Column(Date, nullable=False)

class Database:
    def __init__(self, db_url):
        self.engine = create_engine(db_url)
        self.Session = sessionmaker(bind=self.engine)
        Base.metadata.create_all(self.engine)

    def add_user(self, username, email):
        session = self.Session()
        new_user = User(username=username, email=email)
        session.add(new_user)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ValueError("Username or email already exists.")
        finally:
            session.close()

    def get_user(self, user_id):
        session = self.Session()
        user = session.query(User).filter_by(user_id=user_id).first()
        session.close()
        return user

    def add_transaction(self, user_id, amount, type, date, description):
        session = self.Session()
        new_transaction = Transaction(amount=amount, type=type, date=date, description=description, user_id=user_id)
        session.add(new_transaction)
        session.commit()
        session.close()

    def get_transactions(self, user_id):
        session = self.Session()
        transactions = session.query(Transaction).filter_by(user_id=user_id).all()
        session.close()
        return transactions

    def add_debt(self, user_id, principal, interest_rate, due_date, debt_type):
        session = self.Session()
        new_debt = Debt(principal=principal, interest_rate=interest_rate, due_date=due_date, debt_type=debt_type, user_id=user_id)
        session.add(new_debt)
        session.commit()
        session.close()

    def get_debts(self, user_id):
        session = self.Session()
        debts = session.query(Debt).filter_by(user_id=user_id).all()
        session.close()
        return debts

    def add_template(self, user_id, template_name, default_amount):
        session = self.Session()
        new_template = Template(template_name=template_name, default_amount=default_amount, user_id=user_id)
        session.add(new_template)
        session.commit()
        session.close()

    def get_templates(self, user_id):
        session = self.Session()
        templates = session.query(Template).filter_by(user_id=user_id).all()
        session.close()
        return templates

    def close(self):
        self.engine.dispose()