from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from ..models import db, Salon, Service, AvailabilityRule, Booking
from datetime import datetime, date
import os

owner_bp = Blueprint('owner', __name__)

@owner_bp.before_request
@login_required
def restrict_to_owners():
    if current_user.role != 'owner':
        flash('Access denied.', 'error')
        return redirect(url_for('public.home'))

@owner_bp.route('/dashboard')
def dashboard():
    today = date.today()
    bookings_today = Booking.query.filter(db.func.date(Booking.start_time) == today).count()
    bookings_this_week = Booking.query.filter(db.func.strftime('%W', Booking.start_time) == today.strftime('%W')).count()
    return render_template('owner_dashboard.html', bookings_today=bookings_today, bookings_this_week=bookings_this_week)

@owner_bp.route('/services', methods=['GET', 'POST'])
def services():
    if request.method == 'POST':
        name = request.form.get('name')
        duration = request.form.get('duration')
        price = request.form.get('price')
        if name and duration and price:
            service = Service(salon_id=current_user.salon.id, name=name, duration_mins=int(duration), price=float(price))
            db.session.add(service)
            db.session.commit()
            flash('Service added successfully.', 'success')
        else:
            flash('All fields are required.', 'error')
        return redirect(url_for('owner.services'))

    services = Service.query.filter_by(salon_id=current_user.salon.id).all()
    return render_template('owner_services.html', services=services)

@owner_bp.route('/schedule', methods=['GET', 'POST'])
def schedule():
    if request.method == 'POST':
        weekday = request.form.get('weekday')
        open_time = request.form.get('open_time')
        close_time = request.form.get('close_time')
        slot_interval = request.form.get('slot_interval')
        if weekday and open_time and close_time and slot_interval:
            rule = AvailabilityRule(salon_id=current_user.salon.id, weekday=int(weekday), open_time=open_time, close_time=close_time, slot_interval=int(slot_interval))
            db.session.add(rule)
            db.session.commit()
            flash('Schedule updated successfully.', 'success')
        else:
            flash('All fields are required.', 'error')
        return redirect(url_for('owner.schedule'))

    rules = AvailabilityRule.query.filter_by(salon_id=current_user.salon.id).all()
    return render_template('owner_schedule.html', rules=rules)

@owner_bp.route('/bookings', methods=['GET', 'POST'])
def bookings():
    if request.method == 'POST':
        booking_id = request.form.get('booking_id')
        action = request.form.get('action')
        booking = Booking.query.get(booking_id)
        if booking and action in ['confirm', 'cancel']:
            booking.status = 'Confirmed' if action == 'confirm' else 'Cancelled'
            db.session.commit()
            flash(f'Booking {action}ed successfully.', 'success')
        else:
            flash('Invalid action.', 'error')
        return redirect(url_for('owner.bookings'))

    bookings = Booking.query.filter_by(salon_id=current_user.salon.id).all()
    return render_template('owner_bookings.html', bookings=bookings)

@owner_bp.route('/media', methods=['GET', 'POST'])
def media():
    if request.method == 'POST':
        file = request.files.get('file')
        if file:
            upload_path = os.path.join('static/uploads', file.filename)
            file.save(upload_path)
            flash('File uploaded successfully.', 'success')
        else:
            flash('No file selected.', 'error')
        return redirect(url_for('owner.media'))

    return render_template('owner_media.html')