from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
  app1=Flask(__name__)
  app1.config['SECRET_KEY']="my_key"
  app1.config['SQLALCHEMY_DATABASE_URI']="sqlite:///todo.db"
  app1.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

  db.init_app(app1)

  from app.routes.auth import auth_bp
  from app.routes.task import taskbp
  app1.register_blueprint(auth_bp)
  app1.register_blueprint(taskbp)
 
  return app1

if __name__ == '__main__':
    app1 = create_app()
    app1.run(debug=True)