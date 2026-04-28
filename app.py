import os, io
import pandas as pd
import plotly.express as px
from flask import (Flask, render_template, redirect,
                   url_for, Response, flash)
from models import db, Individu
from forms import IndividuForm

app = Flask(__name__)
app.config['SECRET_KEY']                     = os.environ.get('SECRET_KEY', 'dev-key-inf232')
app.config['SQLALCHEMY_DATABASE_URI']        = os.environ.get('DATABASE_URL', 'sqlite:///insomnie.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# ── ACCUEIL ───────────────────────────────────────────────────
@app.route('/')
def index():
    total = Individu.query.count()
    insomnie = Individu.query.filter_by(souffre_insomnie='Oui').count()
    taux = round((insomnie / total * 100), 1) if total > 0 else 0
    return render_template('index.html',
                           total=total,
                           insomnie=insomnie,
                           taux=taux)

# ── FORMULAIRE ───────────────────────────────────────────────
@app.route('/formulaire', methods=['GET', 'POST'])
def formulaire():
    form = IndividuForm()
    total = Individu.query.count()
    if total >= 100:
        flash('Les 100 individus ont déjà été enregistrés.', 'warning')
        return redirect(url_for('donnees'))
    if form.validate_on_submit():
        individu = Individu(
            age                 = form.age.data,
            sexe                = form.sexe.data,
            profession          = form.profession.data,
            duree_sommeil       = form.duree_sommeil.data,
            difficulte_endormir = form.difficulte_endormir.data,
            souffre_insomnie    = form.souffre_insomnie.data,
            niveau_stress       = form.niveau_stress.data,
            ecrans_avant_lit    = form.ecrans_avant_lit.data,
            fatigue_diurne      = form.fatigue_diurne.data,
            impact_travail      = form.impact_travail.data,
        )
        db.session.add(individu)
        db.session.commit()
        reste = 100 - Individu.query.count()
        flash(f'Individu enregistré ! Il reste {reste} individu(s) à saisir.', 'success')
        return redirect(url_for('formulaire'))
    return render_template('formulaire.html', form=form,
                           total=Individu.query.count())

# ── DONNÉES ──────────────────────────────────────────────────
@app.route('/donnees')
def donnees():
    individus = Individu.query.order_by(Individu.created_at.desc()).all()
    return render_template('donnees.html', individus=individus)

# ── SUPPRESSION ──────────────────────────────────────────────
@app.route('/supprimer/<int:id>')
def supprimer(id):
    individu = Individu.query.get_or_404(id)
    db.session.delete(individu)
    db.session.commit()
    flash('Entrée supprimée.', 'warning')
    return redirect(url_for('donnees'))

# ── DASHBOARD ────────────────────────────────────────────────
@app.route('/dashboard')
def dashboard():
    rows = [i.to_dict() for i in Individu.query.all()]
    if not rows:
        return render_template('dashboard.html',
                               graphiques=[], stats={})

    df = pd.DataFrame(rows)

    # Statistiques descriptives
    total       = len(df)
    nb_insomnie = (df['souffre_insomnie'] == 'Oui').sum()
    stats = {
        'total':          total,
        'nb_insomnie':    int(nb_insomnie),
        'taux_insomnie':  round(nb_insomnie / total * 100, 1),
        'age_moyen':      round(df['age'].mean(), 1),
        'sommeil_moyen':  round(df['duree_sommeil'].mean(), 1),
        'pct_stress_eleve': round(
            (df['niveau_stress'] == 'Élevé').mean() * 100, 1),
        'pct_ecrans':     round(
            (df['ecrans_avant_lit'] == 'Oui').mean() * 100, 1),
    }

    graphiques = []

    # 1. Taux d'insomnie global (camembert)
    fig1 = px.pie(df, names='souffre_insomnie',
                  title="Taux d'insomnie global",
                  color='souffre_insomnie',
                  color_discrete_map={'Oui': '#e74c3c', 'Non': '#2ecc71'},
                  hole=0.4)
    graphiques.append(fig1.to_html(full_html=False))

    # 2. Insomnie par sexe
    fig2 = px.histogram(df, x='sexe',
                        color='souffre_insomnie',
                        barmode='group',
                        title="Insomnie par sexe",
                        color_discrete_map={'Oui': '#e74c3c', 'Non': '#2ecc71'},
                        labels={'sexe': 'Sexe',
                                'count': 'Nombre',
                                'souffre_insomnie': 'Insomnie'})
    graphiques.append(fig2.to_html(full_html=False))

    # 3. Insomnie par niveau de stress
    fig3 = px.histogram(df, x='niveau_stress',
                        color='souffre_insomnie',
                        barmode='group',
                        title="Insomnie selon le niveau de stress",
                        color_discrete_map={'Oui': '#e74c3c', 'Non': '#2ecc71'},
                        labels={'niveau_stress': 'Niveau de stress',
                                'count': 'Nombre',
                                'souffre_insomnie': 'Insomnie'},
                        category_orders={'niveau_stress':
                                         ['Faible', 'Modéré', 'Élevé']})
    graphiques.append(fig3.to_html(full_html=False))

    # 4. Durée de sommeil par insomnie (boîte à moustaches)
    fig4 = px.box(df, x='souffre_insomnie', y='duree_sommeil',
                  title="Durée de sommeil selon l'insomnie",
                  color='souffre_insomnie',
                  color_discrete_map={'Oui': '#e74c3c', 'Non': '#2ecc71'},
                  labels={'souffre_insomnie': 'Insomnie',
                          'duree_sommeil': 'Durée (heures)'})
    graphiques.append(fig4.to_html(full_html=False))

    # 5. Insomnie par profession
    fig5 = px.histogram(df, x='profession',
                        color='souffre_insomnie',
                        barmode='stack',
                        title="Insomnie par profession",
                        color_discrete_map={'Oui': '#e74c3c', 'Non': '#2ecc71'},
                        labels={'profession': 'Profession',
                                'count': 'Nombre',
                                'souffre_insomnie': 'Insomnie'})
    graphiques.append(fig5.to_html(full_html=False))

    # 6. Impact sur le travail
    fig6 = px.pie(df[df['souffre_insomnie'] == 'Oui'],
                  names='impact_travail',
                  title="Impact sur le travail (insomniaques uniquement)",
                  hole=0.4)
    graphiques.append(fig6.to_html(full_html=False))

    return render_template('dashboard.html',
                           graphiques=graphiques,
                           stats=stats)

# ── EXPORT CSV ───────────────────────────────────────────────
@app.route('/export')
def export():
    rows = [i.to_dict() for i in Individu.query.all()]
    df   = pd.DataFrame(rows)
    buf  = io.StringIO()
    df.to_csv(buf, index=False, sep=';', encoding='utf-8-sig')
    return Response(buf.getvalue(),
                    mimetype='text/csv',
                    headers={'Content-Disposition':
                             'attachment; filename=insomnie.csv'})

if __name__ == '__main__':
    app.run(debug=True)