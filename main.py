from functools import wraps
from flask import Flask, render_template, session, flash, redirect, url_for, request

app = Flask(__name__)

app.secret_key = '[(/45000) '']'

# vamos a crear el decorador para validar el tema de la sesion
def login_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        if 'logged_in' in session: # el logged_in es un diccionario
            return f(*args, **kwargs)
        else:
            flash('You need to login first')
            return redirect(url_for('login')) # lo redirecciona sino se ha logeado
    return wrap

#vamos a crear la ruta raiz
@app.route('/')
@login_required
def home():
    return render_template('index.html')


@app.route('/login', methods= ['GET', 'POST']) # el post es para enviar informacion
def login():
    error = None
    if request.method == 'POST':
        if request.form['username'] != 'admin' or request.form['password'] != 'admin':
            error = 'Invalid Credential. Please try again'
        else:
            session['logged_in'] = True
            flash('You were logged in ')
            return redirect(url_for('home'))
    return render_template('login.html', error=error)


@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    flash('You were logged out.')
    return redirect(url_for('home'))


@app.route('/welcome')
def welcome():
    return render_template('welcome.html')


if __name__ == '__main__':
    app.run(debug=True)
