from flask import Blueprint, render_template, request, redirect, url_for, flash
from ..models import db, Salon, Service, Booking
from flask_login import current_user, login_required
from datetime import datetime

public_bp = Blueprint('public', __name__)

@public_bp.route('/')
def home():
    salons = Salon.query.limit(5).all()  # Featured salons
    return render_template('home.html', salons=salons)

@public_bp.route('/salons')
def salons():
    city = request.args.get('city')
    if city:
        salons = Salon.query.filter_by(city=city).all()
    else:
        salons = Salon.query.all()
    return render_template('salons.html', salons=salons)

@public_bp.route('/salons/<int:id>')
def salon_detail(id):
    salon = Salon.query.get_or_404(id)
    services = Service.query.filter_by(salon_id=salon.id).all()
    return render_template('salon_detail.html', salon=salon, services=services)

@public_bp.route('/book/<int:salon_id>/<int:service_id>', methods=['GET', 'POST'])
@login_required
def book(salon_id, service_id):
    salon = Salon.query.get_or_404(salon_id)
    service = Service.query.get_or_404(service_id)

    if request.method == 'POST':
        start_time = request.form.get('start_time')
        if not start_time:
            flash('Please select a date and time.', 'error')
            return redirect(url_for('public.book', salon_id=salon_id, service_id=service_id))

        try:
            start_time = datetime.strptime(start_time, '%Y-%m-%dT%H:%M')
        except ValueError:
            flash('Invalid date/time format.', 'error')
            return redirect(url_for('public.book', salon_id=salon_id, service_id=service_id))

        booking = Booking(salon_id=salon.id, service_id=service.id, user_id=current_user.id, start_time=start_time, status='Pending')
        db.session.add(booking)
        db.session.commit()

        flash('Booking successful!', 'success')
        return redirect(url_for('public.salon_detail', id=salon_id))

    return render_template('booking.html', salon=salon, service=service)