from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    role = db.Column(db.String(50), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    bookings = db.relationship('Booking', backref='user', lazy=True)

    def __repr__(self):
        return f'<User {self.email}>'

class Salon(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    address = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    image_url = db.Column(db.String(200), nullable=True)

    services = db.relationship('Service', backref='salon', lazy=True)
    bookings = db.relationship('Booking', backref='salon', lazy=True)

    def __repr__(self):
        return f'<Salon {self.name}>'

class Service(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    salon_id = db.Column(db.Integer, db.ForeignKey('salon.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    duration_mins = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f'<Service {self.name}>'

class AvailabilityRule(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    salon_id = db.Column(db.Integer, db.ForeignKey('salon.id'), nullable=False)
    weekday = db.Column(db.Integer, nullable=False)  # 0=Monday, 6=Sunday
    open_time = db.Column(db.Time, nullable=False)
    close_time = db.Column(db.Time, nullable=False)
    slot_interval = db.Column(db.Integer, nullable=False)  # in minutes

    def __repr__(self):
        return f'<AvailabilityRule {self.weekday}>'

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    salon_id = db.Column(db.Integer, db.ForeignKey('salon.id'), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    start_time = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(50), nullable=False)
    notes = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f'<Booking {self.id}>'

def init_db():
    db.create_all()

    # Seed initial data
    owner = User(email='owner@example.com', role='owner')
    db.session.add(owner)
    db.session.commit()

    salon = Salon(owner_id=owner.id, name='Demo Salon', city='Demo City', address='123 Demo Street', description='A demo salon', image_url=None)
    db.session.add(salon)
    db.session.commit()

    service1 = Service(salon_id=salon.id, name='Haircut', duration_mins=30, price=20.0)
    service2 = Service(salon_id=salon.id, name='Shave', duration_mins=15, price=10.0)
    db.session.add_all([service1, service2])
    db.session.commit()

    print("Database initialized with demo data.")