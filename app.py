import plotly.express as px
import pandas as pd
import csv
from collections import defaultdict
import urllib.request
import io


URL_CSV="https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv"
données = pd.read_csv(URL_CSV)

# données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

#### Colonne pour récupérer les jeux de données 

données["ca_ligne"] = données["prix"] * données["qte"]
volume_par_produit = données.groupby("produit")["qte"].sum()
ca_par_produit = données.groupby("produit")["ca_ligne"].sum()
resume_produits = données.groupby("produit", as_index=False).agg(
    volume_total=("qte", "sum"),
    ca_total=("ca_ligne", "sum"),
)

#### Récupération de la moyenne + médiane : consigne 5.a

print("5.a : Moyenne + médiane")
print(f"Moyenne du CA par produit    : {ca_par_produit.mean():.2f} €")
print(f"Mediane du CA par produit   : {ca_par_produit.median():.2f} €")
print(f"Moyenne du volume par produit : {volume_par_produit.mean():.2f} unités")
print(f"Mediane du volume par produit: {volume_par_produit.median():.2f} unités")


#### Récupération de l'ecart-type + de la variance : consigne 5.b

print("Point 5.b : Volume vente par produit")
print(f"Écart-type : {volume_par_produit.std():.2f}")
print(f"Variance   : {volume_par_produit.var():.2f}")


#### Consigne 6, récupération du produit + et - vendu

print("6 : Produit le + / - vendu")

totaux = defaultdict(int)

with urllib.request.urlopen(URL_CSV) as response:
    contenu = response.read().decode("utf-8")
    lecteur = csv.DictReader(io.StringIO(contenu))
    for ligne in lecteur:
        produit = ligne["produit"]
        quantite = int(ligne["qte"])
        totaux[produit] += quantite
produit_max = max(totaux, key=totaux.get)
produit_min = min(totaux, key=totaux.get)

print(f"Plus vendu  : {produit_max} ({totaux[produit_max]} unités)")
print(f"Moins vendu : {produit_min} ({totaux[produit_min]} unités)")

#### Consigne 7, vente par produit
 
fig_ventes = px.bar(
    resume_produits,
    x="produit",
    y="volume_total",
    title="Quantité vendue par produit",
    labels={"produit": "Produit", "volume_total": "Unités vendues"},
    text="volume_total",
)
fig_ventes.update_traces(textposition="outside")
fig_ventes.write_html("ventes-par-produit.html")
print("ventes-par-produit.html généré avec succès !")


fig_ca = px.bar(
    resume_produits,
    x="produit",
    y="ca_total",
    title="Chiffre d'affaires par produit",
    labels={"produit": "Produit", "ca_total": "CA (€)"},
    text="ca_total",
)
fig_ca.update_traces(textposition="outside")
fig_ca.write_html("ca-par-produit.html")
print("ca-par-produit.html généré avec succès !")


##### Données du projet initiales. 

figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')

figure.write_html('ventes-par-region.html')

print('ventes-par-région.html généré avec succès !')
