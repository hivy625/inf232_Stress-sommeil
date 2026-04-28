from flask_wtf import FlaskForm
from wtforms import IntegerField, SelectField, FloatField
from wtforms.validators import DataRequired, NumberRange

class IndividuForm(FlaskForm):

    age = IntegerField('Âge',
                       validators=[DataRequired(),
                                   NumberRange(min=1, max=120)])

    sexe = SelectField('Sexe',
                       choices=[('M', 'Masculin'), ('F', 'Féminin')],
                       validators=[DataRequired()])

    profession = SelectField('Profession',
                             choices=[
                                 ('Étudiant',       'Étudiant'),
                                 ('Fonctionnaire',  'Fonctionnaire'),
                                 ('Commerçant',     'Commerçant'),
                                 ('Enseignant',     'Enseignant'),
                                 ('Santé',          'Personnel de santé'),
                                 ('Chômeur',        'Sans emploi'),
                                 ('Autre',          'Autre'),
                             ],
                             validators=[DataRequired()])

    duree_sommeil = FloatField('Durée moyenne de sommeil (heures)',
                               validators=[DataRequired(),
                                           NumberRange(min=0, max=24)])

    difficulte_endormir = SelectField('Difficulté à s\'endormir',
                                      choices=[
                                          ('Jamais',   'Jamais'),
                                          ('Parfois',  'Parfois'),
                                          ('Souvent',  'Souvent'),
                                          ('Toujours', 'Toujours'),
                                      ],
                                      validators=[DataRequired()])

    souffre_insomnie = SelectField('Souffre d\'insomnie',
                                   choices=[('Oui', 'Oui'), ('Non', 'Non')],
                                   validators=[DataRequired()])

    niveau_stress = SelectField('Niveau de stress',
                                choices=[
                                    ('Faible',  'Faible'),
                                    ('Modéré',  'Modéré'),
                                    ('Élevé',   'Élevé'),
                                ],
                                validators=[DataRequired()])

    ecrans_avant_lit = SelectField('Utilisation d\'écrans avant le coucher',
                                   choices=[('Oui', 'Oui'), ('Non', 'Non')],
                                   validators=[DataRequired()])

    fatigue_diurne = SelectField('Fatigue diurne',
                                 choices=[
                                     ('Jamais',   'Jamais'),
                                     ('Parfois',  'Parfois'),
                                     ('Souvent',  'Souvent'),
                                     ('Toujours', 'Toujours'),
                                 ],
                                 validators=[DataRequired()])

    impact_travail = SelectField('Impact sur le travail',
                                 choices=[
                                     ('Aucun',   'Aucun'),
                                     ('Léger',   'Léger'),
                                     ('Modéré',  'Modéré'),
                                     ('Sévère',  'Sévère'),
                                 ],
                                 validators=[DataRequired()])