from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from flask_mail import Message
from flask_login import login_user, logout_user, current_user
from ..models import db, User
from .. import mail, login_manager
import random

auth_bp = Blueprint('auth', __name__)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        if not email:
            flash('Email is required.', 'error')
            return redirect(url_for('auth.login'))

        # Generate a 6-digit OTP
        otp = random.randint(100000, 999999)
        session['otp'] = otp
        session['email'] = email

        # Send OTP via email
        msg = Message('Your OTP Code', recipients=[email])
        msg.body = f'Your OTP code is {otp}'
        try:
            mail.send(msg)
            flash('OTP sent to your email.', 'info')
        except Exception as e:
            flash('Failed to send email. Please try again.', 'error')

        return redirect(url_for('auth.verify'))

    return render_template('login.html')

@auth_bp.route('/verify', methods=['POST'])
def verify():
    otp = request.form.get('otp')
    if not otp or 'otp' not in session or int(otp) != session['otp']:
        flash('Invalid OTP. Please try again.', 'error')
        return redirect(url_for('auth.login'))

    email = session.get('email')
    if not email:
        flash('Session expired. Please login again.', 'error')
        return redirect(url_for('auth.login'))

    # Check if user exists, otherwise create
    user = User.query.filter_by(email=email).first()
    if not user:
        user = User(email=email, role='user')
        db.session.add(user)
        db.session.commit()

    # Log the user in
    login_user(user)
    flash('Logged in successfully.', 'success')

    # Clear OTP from session
    session.pop('otp', None)
    session.pop('email', None)

    return redirect(url_for('public.index'))  # Redirect to home page

@auth_bp.route('/logout')
def logout():
    logout_user()
    session.clear()
    flash('Logged out successfully.', 'info')
    return redirect(url_for('auth.login'))