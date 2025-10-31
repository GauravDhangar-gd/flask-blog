from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Post, User

bp = Blueprint('admin', __name__, template_folder='../templates')

@bp.route('/')
@login_required
def dashboard():
    if current_user.role != 'admin':
        return "Access denied", 403
    users = User.query.all()
    posts = Post.query.order_by(Post.created_at.desc()).limit(10)
    return render_template('dashboard.html', users=users, posts=posts)
