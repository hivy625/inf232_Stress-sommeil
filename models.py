from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Individu(db.Model):
    __tablename__ = 'individus'

    id                  = db.Column(db.Integer, primary_key=True)
    age                 = db.Column(db.Integer, nullable=False)
    sexe                = db.Column(db.String(1), nullable=False)
    profession          = db.Column(db.String(50), nullable=False)
    duree_sommeil       = db.Column(db.Float, nullable=False)
    difficulte_endormir = db.Column(db.String(20), nullable=False)
    souffre_insomnie    = db.Column(db.String(3), nullable=False)
    niveau_stress       = db.Column(db.String(20), nullable=False)
    ecrans_avant_lit    = db.Column(db.String(3), nullable=False)
    fatigue_diurne      = db.Column(db.String(20), nullable=False)
    impact_travail      = db.Column(db.String(20), nullable=False)
    created_at          = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id':                   self.id,
            'age':                  self.age,
            'sexe':                 self.sexe,
            'profession':           self.profession,
            'duree_sommeil':        self.duree_sommeil,
            'difficulte_endormir':  self.difficulte_endormir,
            'souffre_insomnie':     self.souffre_insomnie,
            'niveau_stress':        self.niveau_stress,
            'ecrans_avant_lit':     self.ecrans_avant_lit,
            'fatigue_diurne':       self.fatigue_diurne,
            'impact_travail':       self.impact_travail,
        }