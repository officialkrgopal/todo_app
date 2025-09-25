
from flask import Blueprint, render_template, request, url_for, session, flash, redirect
from app.models import User
from app import db

auth_bp=Blueprint('auth',__name__)

user_credentials = {
  'username':'Rohit',
  'password' :'1234'
}


@auth_bp.route('/login',methods=["GET","POST"])
def login():
  if request.method == 'POST':
    username = request.form.get('username')
    password = request.form.get('password')
    user = User.query.filter_by(username=username, password=password).first()
    if user:
      session['user'] = username
      flash('Login Successful')
      return redirect(url_for('tasks.view_tasks'))
    else:
      flash("Invalid Credentials")
  return render_template("login.html")


@auth_bp.route('/register', methods=["GET", "POST"])
def register():
  if request.method == "POST":
    username = request.form.get("username")
    password = request.form.get("password")
    if not username or not password:
      flash("Please fill out all fields.")
      return render_template("register.html")
    existing_user = User.query.filter_by(username=username).first()
    if existing_user:
      flash("Username already exists.")
      return render_template("register.html")
    new_user = User(username=username, password=password)
    db.session.add(new_user)
    db.session.commit()
    flash("Registration successful. Please log in.")
    return redirect(url_for("auth.login"))
  return render_template("register.html")

@auth_bp.route("/logout")
def logout():
  session.pop('user',None)
  flash("User logged out Succefullly")
  return redirect(url_for("auth.login"))

