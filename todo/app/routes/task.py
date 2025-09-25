from flask import Blueprint ,redirect ,url_for, render_template,session,request,flash



from app.models import Task
from app import db

taskbp = Blueprint('tasks',__name__)

@taskbp.route('/')
def view_tasks():
  if 'user' not in session:
    return redirect(url_for("auth.login"))
  from app.models import User
  user = User.query.filter_by(username=session['user']).first()
  tasks = Task.query.filter_by(user_id=user.id).all() if user else []
  return render_template('task.html', tasks=tasks)

@taskbp.route('/add',methods=["POST"])
def add_task():
  if 'user' not in session:
    return redirect(url_for("auth.login"))
  title = request.form.get('title')
  from app.models import User
  user = User.query.filter_by(username=session['user']).first()
  if title and user:
    new_task = Task(title=title, status="Pending", user_id=user.id)
    db.session.add(new_task)
    db.session.commit()
    flash("Task Added")
  return redirect(url_for("tasks.view_tasks"))

@taskbp.route('/toggle/<int:task_id>', methods=["POST"])
def toggle_status(task_id):
  if 'user' not in session:
    return redirect(url_for("auth.login"))
  from app.models import User
  user = User.query.filter_by(username=session['user']).first()
  task = Task.query.get(task_id)
  if task and user and task.user_id == user.id:
    if task.status == "Pending":
      task.status = "Working"
    elif task.status == "Working":
      task.status = "Done"
    else:
      task.status = "Pending"
    db.session.commit()
  return redirect(url_for('tasks.view_tasks'))

@taskbp.route('/clear',methods=["POST"])
def clear_tasks():
  if 'user' not in session:
    return redirect(url_for("auth.login"))
  from app.models import User
  user = User.query.filter_by(username=session['user']).first()
  if user:
    Task.query.filter_by(user_id=user.id).delete()
    db.session.commit()
    flash("All Tasks Deleted")
  return redirect(url_for('tasks.view_tasks'))