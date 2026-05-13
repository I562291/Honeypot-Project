from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'honeypot_secret_key' # Required for sessions

# MOCK DATA: Simulating the 'Patient' table from your HLD
MOCK_PATIENTS = {
    "someone@gmail.com": {
        "password": "Netherland123",
        "name": "John Doe",
        "room": "142",
        "caretaker": "Dr. Smith"
    }
}

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        email = request.form.get('username')
        pwd = request.form.get('password')
        
        # Check against our mock database
        patient = MOCK_PATIENTS.get(email)
        if patient and patient['password'] == pwd:
            session['user'] = email
            return redirect(url_for('patient_portal'))
        else:
            error = "Invalid medical record credentials."
            
    return render_template('login.html', error=error)

@app.route('/portal')
def patient_portal():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    data = MOCK_PATIENTS[session['user']]
    return render_template('portal.html', patient=data)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run()
