from datetime import date, datetime
from flask import Flask, flash, redirect, render_template, request, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_

app = Flask(__name__)
app.config['SECRET_KEY'] = 'change-this-secret-key-before-deployment'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///openhr.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


@app.context_processor
def inject_now():
    return {'now': datetime.now}


class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_code = db.Column(db.String(30), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(30), default='')
    department = db.Column(db.String(80), nullable=False)
    designation = db.Column(db.String(100), nullable=False)
    joining_date = db.Column(db.Date, nullable=False, default=date.today)
    employment_status = db.Column(db.String(20), nullable=False, default='Active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    leave_requests = db.relationship('LeaveRequest', backref='employee', cascade='all, delete-orphan')


class LeaveRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
    leave_type = db.Column(db.String(40), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    reason = db.Column(db.String(500), default='')
    status = db.Column(db.String(20), nullable=False, default='Pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @property
    def days(self):
        return (self.end_date - self.start_date).days + 1


def seed_demo_data():
    if Employee.query.count() == 0:
        people = [
            Employee(employee_code='OHR-001', name='Aarav Menon', email='aarav@example.com', phone='+91 98765 43210', department='Human Resources', designation='HR Executive', joining_date=date(2023, 4, 10)),
            Employee(employee_code='OHR-002', name='Priya Nair', email='priya@example.com', phone='+91 98765 43211', department='Finance', designation='Accounts Officer', joining_date=date(2022, 8, 15)),
            Employee(employee_code='OHR-003', name='Rahul Das', email='rahul@example.com', phone='+91 98765 43212', department='Operations', designation='Production Supervisor', joining_date=date(2024, 1, 8)),
            Employee(employee_code='OHR-004', name='Meera Joseph', email='meera@example.com', phone='+91 98765 43213', department='Quality', designation='Quality Analyst', joining_date=date(2021, 11, 22)),
        ]
        db.session.add_all(people)
        db.session.flush()
        db.session.add(LeaveRequest(employee_id=people[1].id, leave_type='Casual Leave', start_date=date.today(), end_date=date.today(), reason='Personal work'))
        db.session.add(LeaveRequest(employee_id=people[2].id, leave_type='Sick Leave', start_date=date.today(), end_date=date.today(), reason='Not feeling well', status='Approved'))
        db.session.commit()


@app.route('/')
def dashboard():
    total = Employee.query.count()
    active = Employee.query.filter_by(employment_status='Active').count()
    departments = db.session.query(Employee.department, db.func.count(Employee.id)).group_by(Employee.department).all()
    pending = LeaveRequest.query.filter_by(status='Pending').count()
    recent = Employee.query.order_by(Employee.created_at.desc()).limit(5).all()
    latest_leaves = LeaveRequest.query.order_by(LeaveRequest.created_at.desc()).limit(5).all()
    return render_template('index.html', page='dashboard', total=total, active=active,
                           department_count=len(departments), pending=pending,
                           departments=departments, recent=recent, latest_leaves=latest_leaves)


@app.route('/employees')
def employees():
    q = request.args.get('q', '').strip()
    department = request.args.get('department', '').strip()
    query = Employee.query
    if q:
        like = f'%{q}%'
        query = query.filter(or_(Employee.name.ilike(like), Employee.employee_code.ilike(like), Employee.email.ilike(like), Employee.designation.ilike(like)))
    if department:
        query = query.filter_by(department=department)
    people = query.order_by(Employee.name.asc()).all()
    departments = [x[0] for x in db.session.query(Employee.department).distinct().order_by(Employee.department).all()]
    return render_template('employees.html', page='employees', people=people, q=q, department=department, departments=departments)


@app.route('/employees/add', methods=['POST'])
def add_employee():
    try:
        person = Employee(
            employee_code=request.form['employee_code'].strip().upper(),
            name=request.form['name'].strip(), email=request.form['email'].strip().lower(),
            phone=request.form.get('phone', '').strip(), department=request.form['department'].strip(),
            designation=request.form['designation'].strip(),
            joining_date=date.fromisoformat(request.form['joining_date']),
            employment_status=request.form.get('employment_status', 'Active')
        )
        if not all([person.employee_code, person.name, person.email, person.department, person.designation]):
            raise ValueError('Please complete all required fields.')
        db.session.add(person)
        db.session.commit()
        flash('Employee added successfully.', 'success')
    except (ValueError, KeyError):
        db.session.rollback()
        flash('Please check the employee details and joining date.', 'error')
    except Exception:
        db.session.rollback()
        flash('Could not add employee. Employee ID or email may already exist.', 'error')
    return redirect(url_for('employees'))


@app.route('/employees/<int:employee_id>/edit', methods=['POST'])
def edit_employee(employee_id):
    person = Employee.query.get_or_404(employee_id)
    try:
        person.name = request.form['name'].strip()
        person.email = request.form['email'].strip().lower()
        person.phone = request.form.get('phone', '').strip()
        person.department = request.form['department'].strip()
        person.designation = request.form['designation'].strip()
        person.joining_date = date.fromisoformat(request.form['joining_date'])
        person.employment_status = request.form.get('employment_status', 'Active')
        db.session.commit()
        flash('Employee details updated.', 'success')
    except Exception:
        db.session.rollback()
        flash('Could not update employee. Please check the details and try again.', 'error')
    return redirect(url_for('employees'))


@app.route('/employees/<int:employee_id>/delete', methods=['POST'])
def delete_employee(employee_id):
    person = Employee.query.get_or_404(employee_id)
    db.session.delete(person)
    db.session.commit()
    flash('Employee deleted.', 'success')
    return redirect(url_for('employees'))


@app.route('/leave')
def leave():
    requests_list = LeaveRequest.query.order_by(LeaveRequest.created_at.desc()).all()
    people = Employee.query.filter_by(employment_status='Active').order_by(Employee.name).all()
    return render_template('leave.html', page='leave', requests_list=requests_list, people=people)


@app.route('/leave/apply', methods=['POST'])
def apply_leave():
    try:
        start = date.fromisoformat(request.form['start_date'])
        end = date.fromisoformat(request.form['end_date'])
        if end < start:
            raise ValueError
        item = LeaveRequest(employee_id=int(request.form['employee_id']), leave_type=request.form['leave_type'],
                            start_date=start, end_date=end, reason=request.form.get('reason', '').strip())
        db.session.add(item)
        db.session.commit()
        flash('Leave request submitted.', 'success')
    except Exception:
        db.session.rollback()
        flash('Please enter valid leave details. The end date must not be before the start date.', 'error')
    return redirect(url_for('leave'))


@app.route('/leave/<int:leave_id>/status', methods=['POST'])
def update_leave_status(leave_id):
    item = LeaveRequest.query.get_or_404(leave_id)
    status = request.form.get('status')
    if status in ['Approved', 'Rejected', 'Pending']:
        item.status = status
        db.session.commit()
        flash(f'Leave request marked {status.lower()}.', 'success')
    return redirect(url_for('leave'))


@app.errorhandler(404)
def not_found(_error):
    return render_template('404.html'), 404


with app.app_context():
    db.create_all()
    seed_demo_data()


if __name__ == '__main__':
    app.run(debug=True)
