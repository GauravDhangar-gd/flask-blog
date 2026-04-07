from flask import Blueprint, render_template, redirect, url_for, flash, request
from app import db
from app.models import Post
from flask_login import login_required, current_user

bp = Blueprint('posts', __name__)

@bp.route('/')
def index():
    posts = Post.query.order_by(Post.date_posted.desc()).all()
    return render_template('index.html', posts=posts)

@bp.route('/post/<int:post_id>')
def view_post(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('view_post.html', post=post)

@login_required
@bp.route('/create', methods=['GET', 'POST'])
def create_post():
    from app.forms import PostForm
    form = PostForm()
    if form.validate_on_submit():
        print("✅ Form validated successfully")
        post = Post(
            title=form.title.data,
            content=form.content.data,
            user_id=current_user.id
        )
        db.session.add(post)
        db.session.commit()
        flash('✅ Post created successfully!', 'success')
        return redirect(url_for('posts.index'))
    else:
        print("❌ Form validation failed")
        print(form.errors)

    return render_template('create_post.html', form=form)
