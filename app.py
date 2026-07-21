import os
from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv

load_dotenv(dotenv_path='.env')

app = Flask(__name__)

def get_database_uri():
    configured_uri = os.getenv('DATABASE_URL', 'sqlite:///todos.db').strip()
    if configured_uri.startswith('sqlite:///'):
        db_path = configured_uri[len('sqlite:///'):]
        if not os.path.isabs(db_path):
            db_path = os.path.abspath(db_path)
        if os.path.dirname(db_path):
            os.makedirs(os.path.dirname(db_path), exist_ok=True)
        return f'sqlite:///{db_path}'
    return configured_uri

app.config['SQLALCHEMY_DATABASE_URI'] = get_database_uri()
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret')

db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=True)
    done = db.Column(db.Boolean, default=False, nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'done': self.done,
        }

with app.app_context():
    db.create_all()

@app.get('/')
def index():
    todos = Todo.query.order_by(Todo.id.desc()).all()
    return render_template('index.html', todos=todos)

@app.post('/todos')
def add_todo():
    title = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    if not title:
        return redirect(url_for('index'))
    todo = Todo(title=title, description=description)
    db.session.add(todo)
    db.session.commit()
    return redirect(url_for('index'))

@app.post('/todos/<int:todo_id>/toggle')
def toggle_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)
    todo.done = not todo.done
    db.session.commit()
    return redirect(url_for('index'))

@app.post('/todos/<int:todo_id>/delete')
def delete_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for('index'))

@app.get('/health')
def health():
    try:
        db.session.execute(db.select(Todo).limit(1))
        return jsonify({'status': 'ok'}), 200
    except SQLAlchemyError:
        return jsonify({'status': 'error'}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', '5000')))
