from flask import Flask, render_template, request, redirect, url_for, session
from data.firebase_config import auth, db

app = Flask(__name__)
app.secret_key = "clave_secreta"

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/signup', methods=['POST'])
def signup():
    email = request.form['email']
    password = request.form['password']
    nombre = request.form['nombre']

    try:
        user = auth.create_user_with_email_and_password(email, password)
        db.child("usuarios").child(user['localId']).set({"nombre": nombre, "email": email})
        return redirect(url_for('login'))
    except Exception as e:
        return f"Error creando usuario: {e}"

@app.route('/signin', methods=['POST'])
def signin():
    email = request.form['email']
    password = request.form['password']
    try:
        user = auth.sign_in_with_email_and_password(email, password)
        session['user'] = email
        return redirect(url_for('home'))
    except:
        return "Credenciales incorrectas"

@app.route('/home')
def home():
    if 'user' in session:
        return render_template('home.html', usuario=session['user'])
    else:
        return redirect(url_for('login'))
    
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
