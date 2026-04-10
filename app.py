#!/usr/bin/env python3
"""
Real Club de Regatas Galicia — Flask Web Application
"""

from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'rcrg-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///rcrg.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# ─── MODELS ───────────────────────────────────────────────────────────────────

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), default='admin')
    full_name = db.Column(db.String(120))
    created_date = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Regatta(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    date = db.Column(db.Date)
    date_end = db.Column(db.Date)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(500))
    document_url = db.Column(db.String(500))
    registration_url = db.Column(db.String(500))
    results_url = db.Column(db.String(500))
    year = db.Column(db.Integer)
    active = db.Column(db.Boolean, default=True)
    disputed = db.Column(db.Boolean, default=False)
    created_date = db.Column(db.DateTime, default=datetime.utcnow)

class News(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    content = db.Column(db.Text)
    image_url = db.Column(db.String(500))
    published = db.Column(db.Boolean, default=False)
    publish_date = db.Column(db.Date)
    created_date = db.Column(db.DateTime, default=datetime.utcnow)

class SiteContent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    section = db.Column(db.String(50), nullable=False, unique=True)
    title = db.Column(db.String(200))
    content = db.Column(db.Text)
    order = db.Column(db.Integer, default=0)

class Sponsor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    image_url = db.Column(db.String(500))
    order = db.Column(db.Integer, default=0)

class GalleryImage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    category = db.Column(db.String(50))
    media_type = db.Column(db.String(20), default='image')
    image_url = db.Column(db.String(500))
    video_url = db.Column(db.String(500))
    description = db.Column(db.Text)
    order = db.Column(db.Integer, default=0)

class BoardMember(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    position = db.Column(db.String(200))
    email = db.Column(db.String(120))
    image_url = db.Column(db.String(500))
    order = db.Column(db.Integer, default=0)

class ContactMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200))
    email = db.Column(db.String(120))
    subject = db.Column(db.String(300))
    message = db.Column(db.Text)
    created_date = db.Column(db.DateTime, default=datetime.utcnow)
    read = db.Column(db.Boolean, default=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ─── PUBLIC ROUTES ─────────────────────────────────────────────────────────────

@app.route('/')
def index():
    regattas_2026 = Regatta.query.filter_by(year=2026, active=True).order_by(Regatta.date).all()
    regattas_2025 = Regatta.query.filter_by(year=2025, active=True).order_by(Regatta.date).all()
    news = News.query.filter_by(published=True).order_by(News.publish_date.desc()).limit(6).all()
    sponsors = Sponsor.query.order_by(Sponsor.order).all()
    gallery = GalleryImage.query.order_by(GalleryImage.order).all()
    convenios = SiteContent.query.filter_by(section='convenios').first()
    return render_template('index.html',
        regattas_2026=regattas_2026,
        regattas_2025=regattas_2025,
        news=news,
        sponsors=sponsors,
        gallery=gallery,
        convenios=convenios,
    )

@app.route('/contact', methods=['POST'])
def contact():
    msg = ContactMessage(
        name=request.form.get('name'),
        email=request.form.get('email'),
        subject=request.form.get('subject'),
        message=request.form.get('message'),
    )
    db.session.add(msg)
    db.session.commit()
    flash('Mensaje enviado correctamente. Nos pondremos en contacto pronto.', 'success')
    return redirect(url_for('index') + '#contacto')

# ─── AUTH ROUTES ───────────────────────────────────────────────────────────────

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(email=request.form['email']).first()
        if user and user.check_password(request.form['password']):
            login_user(user)
            return redirect(url_for('admin_dashboard'))
        flash('Email o contraseña incorrectos', 'error')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

# ─── ADMIN ROUTES ──────────────────────────────────────────────────────────────

@app.route('/admin')
@login_required
def admin_dashboard():
    stats = {
        'regattas': Regatta.query.count(),
        'news': News.query.filter_by(published=True).count(),
        'gallery': GalleryImage.query.count(),
        'messages': ContactMessage.query.filter_by(read=False).count(),
        'sponsors': Sponsor.query.count(),
    }
    return render_template('admin/dashboard.html', stats=stats)

# ── Regattas CRUD
@app.route('/admin/regattas')
@login_required
def admin_regattas():
    regattas = Regatta.query.order_by(Regatta.year.desc(), Regatta.date).all()
    return render_template('admin/regattas.html', regattas=regattas)

@app.route('/admin/regattas/new', methods=['GET', 'POST'])
@login_required
def admin_regatta_new():
    if request.method == 'POST':
        r = Regatta(
            name=request.form['name'],
            date=datetime.strptime(request.form['date'], '%Y-%m-%d').date() if request.form.get('date') else None,
            date_end=datetime.strptime(request.form['date_end'], '%Y-%m-%d').date() if request.form.get('date_end') else None,
            description=request.form.get('description'),
            image_url=request.form.get('image_url'),
            registration_url=request.form.get('registration_url'),
            results_url=request.form.get('results_url'),
            document_url=request.form.get('document_url'),
            year=int(request.form['year']),
            active=bool(request.form.get('active')),
            disputed=bool(request.form.get('disputed')),
        )
        db.session.add(r); db.session.commit()
        flash('Regata creada', 'success')
        return redirect(url_for('admin_regattas'))
    return render_template('admin/regatta_form.html', regatta=None)

@app.route('/admin/regattas/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def admin_regatta_edit(id):
    r = Regatta.query.get_or_404(id)
    if request.method == 'POST':
        r.name = request.form['name']
        r.date = datetime.strptime(request.form['date'], '%Y-%m-%d').date() if request.form.get('date') else None
        r.date_end = datetime.strptime(request.form['date_end'], '%Y-%m-%d').date() if request.form.get('date_end') else None
        r.description = request.form.get('description')
        r.image_url = request.form.get('image_url')
        r.registration_url = request.form.get('registration_url')
        r.results_url = request.form.get('results_url')
        r.document_url = request.form.get('document_url')
        r.year = int(request.form['year'])
        r.active = bool(request.form.get('active'))
        r.disputed = bool(request.form.get('disputed'))
        db.session.commit()
        flash('Regata actualizada', 'success')
        return redirect(url_for('admin_regattas'))
    return render_template('admin/regatta_form.html', regatta=r)

@app.route('/admin/regattas/<int:id>/delete', methods=['POST'])
@login_required
def admin_regatta_delete(id):
    db.session.delete(Regatta.query.get_or_404(id)); db.session.commit()
    flash('Regata eliminada', 'success')
    return redirect(url_for('admin_regattas'))

# ── News CRUD
@app.route('/admin/news')
@login_required
def admin_news():
    news = News.query.order_by(News.publish_date.desc()).all()
    return render_template('admin/news.html', news=news)

@app.route('/admin/news/new', methods=['GET', 'POST'])
@login_required
def admin_news_new():
    if request.method == 'POST':
        n = News(
            title=request.form['title'],
            content=request.form.get('content'),
            image_url=request.form.get('image_url'),
            published=bool(request.form.get('published')),
            publish_date=datetime.strptime(request.form['publish_date'], '%Y-%m-%d').date() if request.form.get('publish_date') else None,
        )
        db.session.add(n); db.session.commit()
        flash('Noticia creada', 'success')
        return redirect(url_for('admin_news'))
    return render_template('admin/news_form.html', item=None)

@app.route('/admin/news/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def admin_news_edit(id):
    n = News.query.get_or_404(id)
    if request.method == 'POST':
        n.title = request.form['title']
        n.content = request.form.get('content')
        n.image_url = request.form.get('image_url')
        n.published = bool(request.form.get('published'))
        n.publish_date = datetime.strptime(request.form['publish_date'], '%Y-%m-%d').date() if request.form.get('publish_date') else None
        db.session.commit()
        flash('Noticia actualizada', 'success')
        return redirect(url_for('admin_news'))
    return render_template('admin/news_form.html', item=n)

@app.route('/admin/news/<int:id>/delete', methods=['POST'])
@login_required
def admin_news_delete(id):
    db.session.delete(News.query.get_or_404(id)); db.session.commit()
    flash('Noticia eliminada', 'success')
    return redirect(url_for('admin_news'))

# ── Gallery CRUD
@app.route('/admin/gallery')
@login_required
def admin_gallery():
    images = GalleryImage.query.order_by(GalleryImage.order).all()
    return render_template('admin/gallery.html', images=images)

@app.route('/admin/gallery/new', methods=['GET', 'POST'])
@login_required
def admin_gallery_new():
    if request.method == 'POST':
        g = GalleryImage(
            title=request.form['title'],
            category=request.form.get('category'),
            image_url=request.form.get('image_url'),
            description=request.form.get('description'),
            order=int(request.form.get('order', 0)),
        )
        db.session.add(g); db.session.commit()
        flash('Imagen añadida', 'success')
        return redirect(url_for('admin_gallery'))
    return render_template('admin/gallery_form.html', item=None)

@app.route('/admin/gallery/<int:id>/delete', methods=['POST'])
@login_required
def admin_gallery_delete(id):
    db.session.delete(GalleryImage.query.get_or_404(id)); db.session.commit()
    flash('Imagen eliminada', 'success')
    return redirect(url_for('admin_gallery'))

# ── Messages
@app.route('/admin/messages')
@login_required
def admin_messages():
    msgs = ContactMessage.query.order_by(ContactMessage.created_date.desc()).all()
    for m in msgs:
        m.read = True
    db.session.commit()
    return render_template('admin/messages.html', messages=msgs)

# ── Sponsors CRUD
@app.route('/admin/sponsors')
@login_required
def admin_sponsors():
    sponsors = Sponsor.query.order_by(Sponsor.order).all()
    return render_template('admin/sponsors.html', sponsors=sponsors)

# ── Site Content
@app.route('/admin/content')
@login_required
def admin_content():
    sections = SiteContent.query.order_by(SiteContent.order).all()
    return render_template('admin/content.html', sections=sections)

@app.route('/admin/content/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def admin_content_edit(id):
    s = SiteContent.query.get_or_404(id)
    if request.method == 'POST':
        s.title = request.form['title']
        s.content = request.form.get('content')
        db.session.commit()
        flash('Contenido actualizado', 'success')
        return redirect(url_for('admin_content'))
    return render_template('admin/content_form.html', item=s)

# ─── API (JSON) ────────────────────────────────────────────────────────────────

@app.route('/api/regattas')
def api_regattas():
    year = request.args.get('year', type=int)
    q = Regatta.query.filter_by(active=True)
    if year:
        q = q.filter_by(year=year)
    regattas = q.order_by(Regatta.date).all()
    return jsonify([{
        'id': r.id, 'name': r.name,
        'date': r.date.isoformat() if r.date else None,
        'date_end': r.date_end.isoformat() if r.date_end else None,
        'description': r.description, 'image_url': r.image_url,
        'registration_url': r.registration_url, 'results_url': r.results_url,
        'year': r.year, 'disputed': r.disputed,
    } for r in regattas])

@app.route('/api/news')
def api_news():
    news = News.query.filter_by(published=True).order_by(News.publish_date.desc()).all()
    return jsonify([{
        'id': n.id, 'title': n.title, 'content': n.content,
        'image_url': n.image_url,
        'publish_date': n.publish_date.isoformat() if n.publish_date else None,
    } for n in news])

@app.route('/api/gallery')
def api_gallery():
    images = GalleryImage.query.order_by(GalleryImage.order).all()
    return jsonify([{
        'id': g.id, 'title': g.title, 'category': g.category,
        'image_url': g.image_url, 'description': g.description,
    } for g in images])

# ─── INIT DB ──────────────────────────────────────────────────────────────────

def init_db():
    with app.app_context():
        db.create_all()
        if User.query.count() == 0:
            admin = User(email='admin@rcrgalicia.com', full_name='Administrador', role='admin')
            admin.set_password('rcrg2024admin')
            db.session.add(admin)
            db.session.commit()
        from seed_data import seed
        seed(db)

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
