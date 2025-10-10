from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this to a random secret key

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/resume')
def resume():
    return render_template('resume.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/submit_contact', methods=['POST'])
def submit_contact():
    # Get form data
    fname = request.form.get('fname')
    lname = request.form.get('lname')
    email = request.form.get('email')
    password = request.form.get('password')
    confirm = request.form.get('confirm')
    
    # Basic server-side validation
    if not all([fname, lname, email, password, confirm]):
        flash('All fields are required.')
        return redirect(url_for('contact'))
    
    if len(password) < 8:
        flash('Password must be at least 8 characters long.')
        return redirect(url_for('contact'))
    
    if password != confirm:
        flash('Passwords do not match.')
        return redirect(url_for('contact'))
    
    # Here you could save the form data to a database
    # For now, we'll just redirect to thank you page
    flash('Form submitted successfully!')
    return render_template('thankyou.html', fname=fname, lname=lname)

@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
