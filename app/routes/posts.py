from flask import Blueprint, render_template, redirect, url_for, flash, request
from app import db
from app.models import Post
from flask_login import login_required, current_user

bp = Blueprint('posts', __name__)

@bp.route('/')
def index():
    posts = Post.query.order_by(Post.timestamp.desc()).all()
    return render_template('index.html', posts=posts)

@bp.route('/post/<slug>')
def view_post(slug):
    post = Post.query.filter_by(slug=slug).first_or_404()
    return render_template('view_post.html', post=post)

@login_required
@bp.route('/create', methods=['GET', 'POST'])
def create_post():
    from app.forms import PostForm
    form = PostForm()
    if form.validate_on_submit():
        post = Post(title=form.title.data, content=form.content.data, user_id=current_user.id)
        db.session.add(post)
        db.session.commit()
        flash('Post created successfully!')
        return redirect(url_for('posts.index'))
    return render_template('create_post.html', form=form)
