from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Violation
import qrcode, os

# Initialize Flask
app = Flask(__name__)
app.secret_key = "traffic_secret"

# Configurations
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['UPLOAD_FOLDER'] = 'static/qr_codes'

# Initialize database
db.init_app(app)
with app.app_context():
    db.create_all()


# HOME ROUTE
@app.route('/')
def home():
    """Landing page"""
    return render_template('home.html')


# ADD VIOLATION
@app.route('/add', methods=['GET', 'POST'])
def add_violation():
    """Add new violation record"""
    if request.method == 'POST':
        vehicle_number = request.form['vehicle_number']
        violation_type = request.form['violation_type']
        location = request.form['location']
        date = request.form['date']
        fine_amount = request.form['fine_amount']

        # Generate QR code
        qr_filename = f"{vehicle_number}.png"
        qr_path = os.path.join(app.config['UPLOAD_FOLDER'], qr_filename)
        qr_url = f"http://127.0.0.1:5000/status/{vehicle_number}"
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        qr_img = qrcode.make(qr_url)
        qr_img.save(qr_path)

        # Save record
        new_entry = Violation(
            vehicle_number=vehicle_number,
            violation_type=violation_type,
            location=location,
            date=date,
            fine_amount=fine_amount,
            qr_path=qr_path
        )
        db.session.add(new_entry)
        db.session.commit()

        flash("Violation added.", "success")
        return redirect(url_for('view_challan', challan_id=new_entry.id))

    return render_template('add_violation.html')


# VIEW CHALLAN
@app.route('/challan/<int:challan_id>')
def view_challan(challan_id):
    """View generated challan with QR code"""
    record = Violation.query.get_or_404(challan_id)
    return render_template('challan.html', record=record)


# HISTORY
@app.route('/history')
def view_history():
    """View all records"""
    search = request.args.get('search', '')
    records = Violation.query.filter(Violation.vehicle_number.contains(search)).all()
    return render_template('view_history.html', records=records, search=search)


# UPDATE STATUS
@app.route('/update/<int:id>', methods=['POST'])
def update_status(id):
    """Mark violation as paid"""
    record = Violation.query.get(id)
    if record:
        record.status = 'Paid'
        db.session.commit()
        flash("Status updated successfully!", "info")
    else:
        flash("Record not found!", "danger")
    return redirect(url_for('view_history'))


# PUBLIC STATUS PAGE
@app.route('/status/<string:vehicle_number>')
def public_status(vehicle_number):
    """Public view of a vehicle's violation details"""
    records = Violation.query.filter_by(vehicle_number=vehicle_number).all()
    return render_template('status_public.html', records=records, vehicle_number=vehicle_number)


# MAIN ENTRY
if __name__ == '__main__':
    os.makedirs('static/qr_codes', exist_ok=True)
    app.run(debug=True)

