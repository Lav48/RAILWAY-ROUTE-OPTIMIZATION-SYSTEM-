from flask import Flask, session, redirect, url_for, send_file, request, send_from_directory, jsonify
from login_verification import login_bp
from attendance import attendance_bp
from otp import generate_otp, is_otp_valid
from firebase_config import db  # ✅ Required to save subject to Firebase

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Register blueprints
app.register_blueprint(login_bp)
app.register_blueprint(attendance_bp)

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/student_dashboard')
def student_dashboard():
    if 'email' not in session or session.get('role') != 'student':
        return redirect(url_for('login_bp.student_login'))
    return send_file('student_dashboard.html')

@app.route('/admin_dashboard')
def admin_dashboard():
    if 'email' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_bp.admin_login'))
    return send_file('admin_dashboard.html')

# ✅ Updated route for OTP generation
@app.route('/generate_otp_admin')
def generate_otp_admin():
    if 'email' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_bp.admin_login'))

    otp = generate_otp()
    return otp

@app.route('/verify_otp_admin', methods=['GET', 'POST'])
def verify_otp_admin():
    if 'email' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_bp.admin_login'))

    if request.method == 'POST':
        otp_input = request.form.get('otp')
        if is_otp_valid(otp_input):
            session['otp_verified'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            return "Invalid or expired OTP. <a href='/verify_otp_admin'>Try again</a>"

    return '''
        <h3>Verify Admin OTP</h3>
        <form method="POST">
            OTP: <input type="text" name="otp" required>
            <input type="submit" value="Verify">
        </form>
    '''

# ✅ Updated: Save selected subject to both session AND Firebase
@app.route('/select_subject', methods=['POST'])
def select_subject():
    if 'email' not in session or session.get('role') != 'admin':
        return redirect(url_for('login_bp.admin_login'))
    subject = request.form.get('subject')
    if subject:
        session['selected_subject'] = subject
        
        # ✅ Save subject to Firebase for student-side access
        db.child("current_subject").set({"subject": subject})
        
        return redirect(url_for('admin_dashboard'))
    else:
        return "Please select a subject."

@app.route('/get_selected_subject')
def get_selected_subject():
    subject = session.get('selected_subject', 'None')
    return jsonify({"selected_subject": subject})

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

@app.route('/<path:filename>')
def serve_static_files(filename):
    return send_from_directory('.', filename)

if __name__ == '__main__':
    app.run(debug=True)
