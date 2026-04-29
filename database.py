from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Marque(db.Model):
    __tablename__ = 'marques'
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False, unique=True)
    pays = db.Column(db.String(100))
    logo = db.Column(db.String(200))
    motos = db.relationship('Moto', backref='marque', lazy=True)

class Moto(db.Model):
    __tablename__ = 'motos'
    id = db.Column(db.Integer, primary_key=True)
    modele = db.Column(db.String(200), nullable=False)
    marque_id = db.Column(db.Integer, db.ForeignKey('marques.id'), nullable=False)
    annee = db.Column(db.Integer)
    cylindree = db.Column(db.Integer)
    puissance = db.Column(db.Integer)
    prix = db.Column(db.Float)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(500))
    duree_essai = db.Column(db.String(20))
    note_moyenne = db.Column(db.Float, default=0)  # Note moyenne sur 5
    nb_avis = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relations
    commentaires = db.relationship('Commentaire', backref='moto', lazy=True, cascade='all, delete-orphan')
    suggestions = db.relationship('Suggestion', backref='moto', lazy=True)

class Commentaire(db.Model):
    __tablename__ = 'commentaires'
    id = db.Column(db.Integer, primary_key=True)
    moto_id = db.Column(db.Integer, db.ForeignKey('motos.id'), nullable=False)
    pseudo = db.Column(db.String(100), nullable=False)
    note = db.Column(db.Integer, nullable=False)  # 1-5 étoiles
    commentaire = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)

class Suggestion(db.Model):
    __tablename__ = 'suggestions'
    id = db.Column(db.Integer, primary_key=True)
    moto_id = db.Column(db.Integer, db.ForeignKey('motos.id'), nullable=False)
    utilisateur = db.Column(db.String(100), nullable=False)
    suggestion_text = db.Column(db.Text, nullable=False)
    votes = db.Column(db.Integer, default=0)
    date = db.Column(db.DateTime, default=datetime.utcnow)

class PlaylistMoto(db.Model):
    __tablename__ = 'playlist_motos'
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    motos = db.relationship('Moto', secondary='playlist_moto_items', backref='playlists')

playlist_moto_items = db.Table('playlist_moto_items',
    db.Column('playlist_id', db.Integer, db.ForeignKey('playlist_motos.id')),
    db.Column('moto_id', db.Integer, db.ForeignKey('motos.id'))
)