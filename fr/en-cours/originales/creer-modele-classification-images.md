---
title: "Création d'un modèle de classification d’images"
slug: creer-modele-classification-images
collection: lessons
layout: lesson
date: YYYY-MM-DD
authors:
- Pierre Brochard
reviewers:
- Félix Alié
- Lola Pottier
editors:
- Émilien Schultz
difficulty:
review-ticket: https://github.com/programminghistorian/ph-submissions/issues/685
activity:
topics:
abstract: "Short abstract of this lesson"
avatar_alt: Visual description of lesson image
doi: XX.XXXXX/phen0000
---

Ce tutoriel a pour objectif de présenter les étapes pour fine-tuner un modèle de classification d’images permettant de distinguer quatre catégories : les cartes géographiques, les dessins, les photographies et les tableaux. Le modèle sera ensuite appliqué sur des collections de données volumineuses, telles que des livres numériques contenant plusieurs milliers d’images.


Ce modèle répond à un besoin du projet TOPAMA: repérer, dans de grands corpus de livres numériques, les cartes susceptibles d'enrichir ses sources. Le projet TOPAMA est un système d’information géographique couvrant l’Europe occidentale et l’Afrique du Nord entre l’Antiquité et le Moyen Âge. Il permet de localiser et d’analyser des données historiques (évêchés, monastères, territoires, etc.). Il propose plus d’une centaine de cartes géographiques au format ouvert, modifiables par tous les utilisateurs. Ces cartes géographiques sont en partie issues de la vectorisation de grandes séries documentaires, comme le livre *Géographie de la Gaule au VIe siècle*, écrit par Auguste Longnon (1878). Toutes les données intégrées font l’objet d’une validation scientifique rigoureuse.

Ce modèle a avant tout une vocation pédagogique et vise à détailler les différentes étapes de création d’un modèle de classification, de la constitution d'un jeu de données, à son évaluation et à son application sur un corpus d’images. Bien qu’une classification binaire distinguant les cartes des images non cartographiques puisse suffire à répondre aux besoins techniques du projet, le choix d’une classification en quatre catégories permet d’approfondir les mécanismes d’apprentissage du modèle. Cela vise notamment à mieux comprendre la manière dont le modèle exploite les caractéristiques visuelles des images et les erreurs de classification qu’il peut produire.

Dans ce tutoriel, nous constituerons donc un corpus d’images à partir de la base de connaissances Wikidata et de la médiathèque multilingue de contenus [Commons Wikimedia](https://commons.wikimedia.org/wiki/Main_Page). Nous détaillerons les différentes étapes permettant d'extraire des images correspondant aux catégories recherchées et présentant des caractéristiques variées. Nous diviserons ce corpus en trois sous-ensembles nécessaires à la construction et à la validation du modèle (entraînement, validation et test). Puis nous appliquerons le modèle créé à un corpus d'images et nous évoquerons les limites et les biais de ce modèle créé. Le jeu de données utilisé dans le cadre de ce tutoriel reste toutefois trop limité et ne permet pas une utilisation en production. Les pistes d'amélioration possibles (augmentation de la taille et de la diversité du corpus) sont présentées dans la conclusion.


> **Connaissances préalables recommandées**
>
> Le tutoriel s’appuyant sur des commandes Unix, vous devez disposer d’un accès à un terminal et d’un environnement permettant d’exécuter des commandes shell. Nous préciserons également les principaux prérequis logiciels nécessaires au lancement du fine-tuning, notamment Python, ainsi que les dépendances du projet. Vous pouvez consulter les leçons consacrées à [l'introduction à Python et installation](https://programminghistorian.org/fr/lecons/introduction-et-installation), à [l’installation de modules Python avec pip](https://programminghistorian.org/fr/lecons/installation-modules-python-pip), au [Compter et exploiter ses données de recherche avec Unix](https://programminghistorian.org/fr/lecons/compter-exploiter-donnees-unix) et enfin [La vision par ordinateur pour les sciences humaines : introduction à la classification d'images par apprentissage profond (partie 1)](https://programminghistorian.github.io/ph-submissions/fr/en-cours/originales/creer-modele-classification-images).

> **Matériel requis**
>
>Pour suivre ce tutoriel, il est recommandé de disposer d’une carte graphique (GPU) avec au moins 8 Go de VRAM.
>
---

## Création du modèle de classification

L’objectif est de développer un modèle capable de classifier automatiquement les images. Concrètement, cela consiste à calculer un score d'appartenance pour chacune des catégories prédéfinies, afin de déterminer celle qui correspond le mieux à l'image.

Pour cela, nous avons choisi de nous appuyer sur un modèle de classification de la famille **YOLO**, proposé par **Ultralytics**, plutôt que de construire et d’entraîner un réseau de neurones à partir de zéro. Ces modèles de classification sont pré-entraînés sur le corpus [ImageNet]( https://www.image-net.org/index.php), corpus d'images annotées destiné à la recherche en vision par ordinateur.

Le modèle utilisé `yolo26n-cls.pt` est un modèle pré-entraîné à **poids ouverts (*open weights*)** destiné à la classification d’images pour un usage généraliste (voitures, chats, aliments). Nous avons opté pour le modèle le plus récent dans sa configuration la plus légère (nano), parmi les différentes tailles proposées (nano, small, medium, large, xlarge). Ce choix permet au tutorial d'être exécuté sur un maximum de configurations matérielles. De plus, une tâche de classification d'images est possible sur une architecture légère.

Pour chaque image, le modèle fine-tuné attribuera une probabilité d’appartenance uniquement à chacune des quatre nouvelles catégories suivantes:

- carte géographique
- dessin
- photographie
- tableau

Ainsi ce nouveau modèle permettra d’identifier rapidement les cartes géographiques dans un grand volume d’images.

### Installation du framework Yolo

Pour entraîner et déployer notre modèle, nous utiliserons la bibliothèque Ultralytics YOLO26, un framework d’intelligence artificielle modulaire et performant, spécialisé dans les tâches de vision par ordinateur. La bibliothèque **Ultralytics** fournit l'environnement nécessaire pour charger ce modèle, configurer son entraînement, effectuer le fine-tuning sur notre jeu de données et évaluer ses performances.

Bien que le framework YOLO puisse fonctionner sur des configurations modestes, l’utilisation d’une carte graphique (GPU) est fortement recommandée pour accélérer les phases d’entraînement du modèle. Cependant, il est tout à fait possible de réaliser ce tutoriel avec le processeur de son ordinateur (CPU) standard, même si les temps de calcul seront plus longs.

Ultralytics YOLO26 nécessite un environnement Python 3.8 ou supérieur, ainsi que la bibliothèque PyTorch 1.8 ou version ultérieure pour fonctionner de manière optimale.

Étapes pour configurer l’environnement :

#### Création d’un environnement virtuel Python (recommandé pour isoler les dépendances) :

```python
python3 -m venv .
```

#### Activation de l’environnement :

```python
source bin/activate
```

#### Installation des bibliothèques nécessaires au projet :

```python
pip install ultralytics==8.4.6 split-folders==0.6.1
```
La bibliothèque ultralytics est nécessaire à la création du modèle et la bibliothèque splitfolders à la création des jeux de données.

### Validation de l'installation et test du modèle par défaut

Pour vérifier que l'installation s'est déroulée correctement, nous allons utiliser le modèle de classification par défaut. Ce modèle peut reconnaître une large variété de catégories d'images pour un usage généraliste (voitures, chats, aliments, etc).

**Exécution d'un test de démonstration**

```bash
yolo classify predict model=yolo26n-cls.pt source='https://ultralytics.com/images/bus.jpg'
```

Le modèle de classification attribue des scores de probabilité pour chaque catégorie. 

{% include figure.html filename="fr-or-creer-modele-classification-images-11.jpg" alt="Photographie d’un bus comme image de test." caption="Figure 1. Photographie d’un bus comme image de test" %}

Par exemple, pour l’image du [bus](https://ultralytics.com/images/bus.jpg), le modèle retourne les informations suivantes :

{% include figure.html filename="fr-or-creer-modele-classification-images-01.png" alt="Sortie dans une console de la commande de test proposée pour la bibliothèque YOLO avec l'analyse d'une photo comprenant un bus." caption="Figure 2. Test de la bibliothèque YOLO" %}

0.52 pour la catégorie mini-bus

0.37 pour la catégorie police_van

Ces scores indiquent la confiance du modèle dans sa prédiction. Plus le score est proche de 1, plus le modèle est certain que l'image appartient à cette catégorie.

---

## Constitution des données d'apprentissage

Pour entraîner notre modèle de classification pour notre usage sur des données patrimoniales, la deuxième étape consiste à construire un corpus d’images représentatif et équilibré destiné à trois usages : le jeu de données d’apprentissage permettant la spécialisation du modèle, le jeu de données de validation permettant de tester les performances du modèle et enfin le jeu de données de test permettant d'évaluer le modèle final.

De la qualité des données d'apprentissage va dépendre la qualité du modèle ainsi créé. Nous nous appuierons sur Wikimedia Commons pour plusieurs raisons :


- Wikimedia Commons est une médiathèque mettant à disposition des images de qualité, en haute résolution et bien documentées.
- Le contenu de Wikimedia Commons est très diversifié et son accès est gratuit.
- Wikimedia Commons permet de télécharger aisément un échantillon significatif d'images pour chaque catégorie.

Pour ce tutoriel, nous choisirons quatre catégories (Dessin, Tableau, Photo, Carte). Ces quatre catégories sont présentes dans les livres patrimoniaux que nous explorons et possèdent des caractéristiques facilement identifiables et la catégorie Carte répond au besoin initial.


### Introduction à Wikidata

Wikidata est une base de connaissances libre et collaborative qui permet d'interroger des données structurées grâce au langage SPARQL. À l'aide de différentes requêtes, nous allons utiliser Wikidata pour récupérer des listes d’images correspondant à nos quatre catégories.

Ces images sont hébergées sur Wikimedia Commons et librement accessibles.

>**Suivant la taille des images sélectionnées, le téléchargement peut être long. Il est possible de télécharger un jeu d'images déjà constitué sur [Zenodo : 10.5281/zenodo.25576088](https://zenodo.org/records/25576089).**

### Exécution de requêtes SPARQL et téléchargement des résultats

À partir des requêtes SPARQL, nous obtenons des fichiers CSV contenant des liens vers les images dans lesquels nous sélectionnons 500 éléments pour chaque catégorie.

Les images sont ensuite téléchargées dans des dossiers séparés (Dessin, Tableau, Photo, Carte).

Voici les étapes à suivre :

1. Dans un premier temps, il faut ouvrir [l'interface de requête SPARQL de Wikidata](https://query.wikidata.org/) dans son navigateur.
2. Exécuter les différentes requêtes SPARQL fournies ci-dessous pour chaque catégorie.
3. Télécharger les résultats des requêtes au format CSV.

Les requêtes SPARQL sont décrites dans la leçon [Introduction aux principes des données ouvertes liées](https://programminghistorian.org/fr/lecons/intro-donnees-ouvertes-liees)

Il est possible d'interroger la base Wikidata à travers une interface SPARQL.

#### Constitution des données d'apprentissage pour la catégorie Tableau

Pour constituer cette catégorie, nous nous appuierons sur la [base de données Joconde](https://www.culture.gouv.fr/espace-documentation/bases-de-donnees/Fiches-bases-de-donnees/Joconde-catalogue-collectif-des-collections-des-musees-de-France), gérée par le ministère de la Culture français.
Joconde est un catalogue collectif qui référence les collections des musées français, notamment des peintures. Cependant, ce choix introduit un biais dans le modèle, puisque les données proviennent majoritairement d'œuvres françaises.

**Requête SPARQL pour extraire des peintures référencées dans la base Joconde**

```sparql
SELECT ?image  WHERE {
  SERVICE wikibase:label { bd:serviceParam wikibase:language "[AUTO_LANGUAGE],mul,en". }
  ?paintings wdt:P18 ?image;  # Récupère l'URL de l'image
    wdt:P347 ?joconde. # Filtre : œuvres avec un identifiant de la base Joconde
  ?paintings wdt:P31 wd:Q3305213. # Filtre : entités de type "peinture"
  FILTER regex(STR(?image), "\\.jpg$")

}
LIMIT 1000
```
Exemple d'exécution de la requête :

{% include figure.html filename="fr-or-creer-modele-classification-images-02.png" alt="Requête en SPARQL exécutée sur l'interface Web de Wikidata permettant d'interroger les données de la base Joconde présente sur Wikidata" caption="Figure 3. Requête en SPARQL exécutée sur l'interface Web de Wikidata permettant d'interroger les données de la base Joconde présente sur Wikidata" %}

#### Constitution des données d’apprentissage pour la catégorie Dessin

Pour constituer cette catégorie, nous avons choisi de réutiliser les numérisations des œuvres de plusieurs artistes. La sélection porte sur les artistes dont les œuvres sont disponibles sur la plateforme Wikimedia et référencées dans Wikidata sous la catégorie « Dessin ». Ces critères restreignent le nombre d’images disponibles et diminuent la diversité des données sur lesquelles le modèle sera entraîné.

**Requête SPARQL pour extraire une liste des dessins de plusieurs auteurs**

Cette requête SPARQL permet de récupérer les images des œuvres de Sawrey Gilpin, Fúlvia Gonçalves, James Ensor, Johan Tobias Sergel, Thomas Hastings, Robert Smirke, John Flaxman, Jean-Louis Forain, Jean-Auguste-Dominique Ingres, Edme Bouchardon disponibles sur Wikimedia Commons.

```sparql
SELECT ?image
WHERE {
  SERVICE wikibase:label { bd:serviceParam wikibase:language "[AUTO_LANGUAGE],mul,en". }
  ?dessin wdt:P31 wd:Q93184. # nature dessin
  ?dessin wdt:P170 ?creator. # creator
  ?dessin wdt:P18 ?image. # afficher les images
  VALUES ?creator { wd:Q7428677 wd:Q108128364 wd:Q158840 wd:Q924618 wd:Q18672468 wd:Q983719 wd:Q366066 wd:Q719614 wd:Q23380 wd:Q987687 } # Liste des valeurs possibles pour le créateur
 FILTER regex(STR(?image), "\\.jpg$")
}
LIMIT 10000
```


#### Constitution des données d'apprentissage pour la catégorie Photo

Pour constituer cette catégorie, nous utiliserons la [base de données Mérimée](https://www.culture.gouv.fr/espace-documentation/bases-de-donnees/Fiches-bases-de-donnees/merimee-une-base-de-donnees-du-patrimoine-monumental-francais-de-la-prehistoire-a-nos-jours), dédiée au patrimoine monumental et architectural français, de la Préhistoire à nos jours.

Ce choix nous permet de disposer rapidement d’un corpus varié et exploitable. Cependant, il introduit un biais dans le modèle, puisque les données décrivent majoritairement des objets du patrimoine.

**Requête SPARQL pour extraire des photos de monuments référencés dans la base Mérimée**

```sparql
SELECT ?image WHERE {
  SERVICE wikibase:label { bd:serviceParam wikibase:language "[AUTO_LANGUAGE],mul,en". }
   ?photos wdt:P18 ?image;  # Récupère l'URL de l'image
        wdt:P380 ?merimee. # Filtre : éléments avec un identifiant de la base Mérimée
   FILTER regex(STR(?image), "\\.jpg$")

}
LIMIT 1000
```


#### Constitution des données d’apprentissage pour la catégorie Carte géographique

Pour constituer cette catégorie, nous utiliserons l’ensemble des cartes géographiques référencées dans Wikidata.


**Requête SPARQL pour extraire l'ensemble des cartes géographiques**

```sparql
SELECT ?image WHERE {
  SERVICE wikibase:label { bd:serviceParam wikibase:language "[AUTO_LANGUAGE],mul,en". }
  ?carte wdt:P31 wd:Q4006; # Filtre : entités de type "carte géographique"
    wdt:P18 ?image. # Récupère l'URL de l'image associée
 FILTER regex(STR(?image), "\\.jpg$")
}
LIMIT 10000
```

### Téléchargement des images depuis Wikimedia Commons

À l’issue de l’exécution des différentes requêtes SPARQL, nous avons téléchargé les résultats. Nous obtenons ainsi quatre fichiers au format CSV contenant les liens vers les images correspondant à chacune des catégories. Afin de faciliter leur identification, nous adopterons la nomenclature suivante :

- query_dessin.csv (Dessins)

- query_tableau.csv (Tableaux)

- query_photo.csv (Photographies)

- query_carte.csv (Cartes géographiques)

#### Sélection aléatoire et préparation des fichiers

Pour chaque catégorie, nous sélectionnons aléatoirement 500 images parmi les résultats issus des requêtes SPARQL grâce à la commande shuf.

```bash
tail -n +2 query_dessin.csv | shuf -n 500 > dessin_final.csv
tail -n +2 query_tableau.csv | shuf -n 500 > tableau_final.csv
tail -n +2 query_photo.csv | shuf -n 500 > photo_final.csv
tail -n +2 query_carte.csv | shuf -n 500 > carte_final.csv

```

#### Téléchargement respectueux des règles de Wikimedia

Pour télécharger les images, nous devons respecter la politique d’utilisation des robots de Wikimedia (Robot Policy), qui impose :

- Une limitation de la bande passante
- Un délai entre chaque téléchargement pour éviter de surcharger les serveurs.

Nous utiliserons la commande wget avec des paramètres adaptés pour respecter ces contraintes :

```bash
mkdir -p Data/Dessin; mkdir -p Data/Tableau; mkdir -p Data/Photo; mkdir -p Data/Carte
wget -i dessin_final.csv -P Data/Dessin/ -nc --limit-rate=1M --user-agent="tutoriel création d’un modèle de classification d’images /1.0 (https://programminghistorian.org/; archive@lamop.fr)" -w 1
wget -i tableau_final.csv -P Data/Tableau/ -nc --limit-rate=1M --user-agent="tutoriel création d’un modèle de classification d’images /1.0 (https://programminghistorian.org/; archive@lamop.fr)" -w 1
wget -i photo_final.csv -P Data/Photo/ -nc --limit-rate=1M --user-agent="tutoriel création d’un modèle de classification d’images /1.0 (https://programminghistorian.org/; archive@lamop.fr)" -w 1
wget -i carte_final.csv -P Data/Carte/ -nc --limit-rate=1M --user-agent="tutoriel création d’un modèle de classification d’images /1.0 (https://programminghistorian.org/; archive@lamop.fr)" -w 1
```

Explications des options :

- -i fichier.csv : Spécifie le fichier contenant les URLs à télécharger.
- -P Dossier/ : Enregistre les images dans un dossier dédié (ex : Dessin/, Tableau/).
- -nc : Évite de retélécharger les fichiers déjà présents (no-clobber).
- --limit-rate=1M : Limite la bande passante à 1 Mo/s.
- -w 1 : Attend 1 seconde entre chaque téléchargement.
- --user-agent : Champ permettant de s'identifier auprès des serveurs de la Fondation Wikimedia.


Un exemple des tableaux téléchargés

{% include figure.html filename="fr-or-creer-modele-classification-images-03.png" alt="Une capture d'écran de quelques miniatures des tableaux téléchargés présents dans le dossier" caption="Figure 4. Quelques exemples d'images de tableaux téléchargés" %}

Un exemple des dessins téléchargés

{% include figure.html filename="fr-or-creer-modele-classification-images-04.png" alt="Une capture d'écran de quelques miniatures des dessins téléchargés présents dans le dossier" caption="Figure 5. Quelques exemples d'images de dessins téléchargés" %}


Un exemple des photos téléchargées

{% include figure.html filename="fr-or-creer-modele-classification-images-05.png" alt="Une capture d'écran de quelques miniatures des photos téléchargées présentes dans le dossier" caption="Figure 6. Quelques exemples d'images de photos téléchargées" %}

Un exemple des cartes géographiques téléchargées

{% include figure.html filename="fr-or-creer-modele-classification-images-06.png" alt="Une capture d'écran de quelques miniatures des cartes téléchargées présentes dans le dossier" caption="Figure 7. Quelques exemples d'images de cartes téléchargées" %}


#### Organisation des données

À la fin de cette étape, vous obtiendrez une structure de dossiers claire :

```
Data/
├── Dessin/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── ...
├── Tableau/
│   ├── image1.jpg
│   └── ...
├── Photo/
│   ├── image1.jpg
│   └── ...
└── Carte/
    ├── image1.jpg
    └── ...
```

---

## Création de notre modèle à partir des images issues de Wikimedia Commons

Dans cette partie, nous répartissons les images en trois jeux (entraînement, validation, test), nous lançons le fine-tuning du modèle, c'est-à-dire nous réentraînons le modèle fourni par défaut sur nos propres données, puis nous l'évaluons sur des images inédites.

### Préparation et organisation du dataset

Pour entraîner efficacement notre modèle de classification, il est essentiel d’organiser les données selon une structure séparant les images destinées à l’entraînement de celles réservées à la validation et au test.

```
Yolo/
├── train/               # Dossier pour les données d'entraînement
│   ├── Photo/
│   ├── Carte/
│   ├── Tableau/
│   └── Dessin/
├── val/                 # Dossier pour les données de validation
│   ├── Photo/
│   ├── Carte/
│   ├── Tableau/
│   └── Dessin/
└── test/                 # Dossier pour les données de test
    ├── Photo/
    ├── Carte/
    ├── Tableau/
    └── Dessin/
```

Le dossier **train** et ses sous-dossiers regroupent les images utilisées pour l’entraînement du modèle. Le dossier **val** contient les images destinées à comparer les performances du modèle à chaque passage complet sur les images d'entraînement (époque) et à sélectionner la version la plus performante. Enfin, le dossier **test** et ses sous-dossiers contiennent les images utilisées pour évaluer le modèle final sur des données inédites. Ces trois dossiers correspondent aux trois ensembles de données utilisés lors du fine-tuning d’un modèle : l’entraînement (train), la validation (val) et le test (test).

### Construction du dataset :

Pour automatiser la répartition aléatoire des images entre les dossiers d'entraînement (train/), de validation (val/) et de test (test/), nous allons utiliser la commande suivante :

```bash
splitfolders --output Yolo --seed 42 --ratio .8 .1 .1 -- Data
```


### Entraînement du modèle YOLO26

Nous lançons en ligne de commande la spécialisation (fine-tuning) du modèle de classification `yolo26n-cls.pt`. Il s’agit de partir du modèle de base fourni par la société Ultralytics, puis de le spécialiser sur nos données d’apprentissage.

L’entraînement est réalisé sur 200 époques (epochs). À chaque époque, les poids du modèle créé sont progressivement ajustés puis évalués sur le jeu de données de validation. Le modèle obtenant les meilleures performances est sélectionné. Les métriques finales sont calculées avec le jeu de données de test indépendant.

```bash
yolo mode=train task=classify \
    model=yolo26n-cls.pt \
    data=Yolo/ \
    epochs=200 \
    imgsz=640 \
    batch=-1 \
    patience=100 \
    workers=8
```

**Explications des paramètres :**

mode=train task=classify : Nous entraînons un modèle pour une tâche de classification.

model=yolo26n-cls.pt : Spécifie le modèle de base utilisé pour le fine-tuning.

data=Yolo/ : Chemin vers le dossier contenant les données organisées selon la structure définie précédemment.

epochs=200 : Nombre d’époques sur l’ensemble des données pour affiner le modèle.

imgsz=640 : Taille des images en entrée (640 × 640 pixels), adaptée pour équilibrer précision et performance.

batch=-1 : Utilise la taille de lot maximale possible en fonction de la mémoire disponible sur votre machine.

patience=100 : Nombre d’époques à attendre avant d’arrêter l’entraînement si aucune amélioration n’est détectée (mécanisme d’early stopping).

workers=8 : Nombre de processus parallèles utilisés pour charger les données, optimisant ainsi la vitesse d’entraînement.

Il existe de nombreux autres [paramètres](https://docs.ultralytics.com/fr/usage/cfg) pour ajuster le processus de spécialisation.

---


### Suivi de l'entraînement et évaluation du modèle

L’entraînement, effectué sur une carte graphique (NVIDIA RTX 2060 SUPER, 8 Go de VRAM), a requis 108 epoques et 1,2 heure de calcul.

{% include figure.html filename="fr-or-creer-modele-classification-images-07.png" alt="Capture d'écran de la sortie console de la fin de l'entraînement du modèle" caption="Figure 8. Fin de l'entraînement du modèle" %}

À l'issue de chaque époque, le modèle est évalué sur le jeu de validation. La bibliothèque YOLO conserve automatiquement les poids correspondant à l'époque ayant obtenu les meilleures performances. Ce modèle est sauvegardé dans le fichier best.pt, qui sera utilisé pour l'évaluation finale sur le jeu de test (le fichier runs/classify/train7/weights/best.pt, le nom du dossier trainXXX dépend du nombre d'éxecutions effectuées).

Le graphique produit par la bibliothèque YOLO à la fin du fine-tuning permet d'analyser le meilleur modèle à l'aide de différents indicateurs.

{% include figure.html filename="fr-or-creer-modele-classification-images-09.png" alt="Les graphiques produits par la bibliothèque YOLO" caption="Figure 9. Les graphiques produits par la bibliothèque YOLO" %}

L’accuracy Top-1 est le pourcentage d’images que le modèle classe correctement.
L’accuracy Top-5 est le pourcentage d’images dont la bonne catégorie figure parmi les cinq premières prédictions du modèle. Cet indicateur n'est pas utile dans le cadre de notre tutoriel, puisque notre modèle de classification ne comporte que quatre catégories.

Les champs train/loss et val/loss permettent de suivre l’évolution de l’erreur du modèle pendant l’apprentissage et la validation.

Une loss qui diminue indique que le modèle s’améliore, et une accuracy Top-1 qui monte vers 1 indique qu’il classe de mieux en mieux les images du jeu de validation.

### Évaluation finale du modèle

L’évaluation finale est réalisée sur le jeu de test, qui est constitué d’images qui n’ont été utilisées ni pour la phase d'entraînement du modèle, ni pour la phase de validation. Ces nouvelles données permettent d’évaluer les capacités de prédiction du modèle.

```bash
yolo task=classify mode=val \
    model=runs/classify/train7/weights/best.pt \
    data=Yolo/ \
    split=test
```
{% include figure.html filename="fr-or-creer-modele-classification-images-13.png" alt="Lancement de la commande d'évaluation" caption="Figure 10. Lancement de la commande d'évaluation du modèle" %}

Cette commande génère plusieurs graphiques permettant d’analyser les performances du modèle, dont une matrice de confusion, disponible dans le répertoire runs/classify/val.

La matrice de confusion normalisée (confusion_matrix_normalized.png) permet de visualiser la répartition des prédictions pour chacune des quatre catégories et de mettre en évidence les éventuelles confusions entre elles. La valeur 1 sur la diagonale de la matrice correspond aux prédictions correctes. Les éléments « background » sont inutiles et proviennent des autres usages de la bibliothèque.

{% include figure.html filename="fr-or-creer-modele-classification-images-10.png" alt="Matrice de confusion sur le jeu de données test" caption="Figure 11. Matrice de confusion sur le jeu de données test" %}

Dans notre cas, les résultats montrent une faible confusion entre les catégories « Tableaux » et « Cartes géographiques ». En effet, certaines images de tableaux sont incorrectement classées comme des cartes géographiques.

### Application du modèle sur une nouvelle image

Une fois l’entraînement terminé, nous testons les performances du modèle sur une carte géographique : une [carte de l'Europe](https://magrit.cnrs.fr/example_map_europe_1.png).

{% include figure.html filename="fr-or-creer-modele-classification-images-12.jpg" alt="Carte de l'Europe utilisée comme test." caption="Figure 12. Carte de l'Europe utilisée comme test" %}

```bash
yolo classify predict \
    model=runs/classify/train7/weights/best.pt \
    source='https://magrit.cnrs.fr/example_map_europe_1.png'
```

Réponse :

{% include figure.html filename="fr-or-creer-modele-classification-images-08.png" alt="Capture d'écran de la sortie console du test du modèle sur une carte" caption="Figure 13. Test du modèle sur un fichier représentant une carte de l'Europe" %}

**Interprétation des résultats**

Carte 1.00 : le modèle attribue un score de confiance de 1,00 à la catégorie Carte.

Tableau 0.00, Photo 0.00, Dessin 0.00 : Aucune probabilité n’est attribuée aux autres catégories.

43,6 ms : Temps nécessaire pour traiter l’image.

---

## Application du modèle à des EPUB téléchargés

Nous procédons à l’application du modèle créé sur les fichiers EPUB téléchargés à l'aide d'un script Python. Ce script nous permettra de classer chaque image et d'enregistrer sa catégorie prédite ainsi que son score de confiance.

### Le projet Gutenberg

Dans le cadre de ce tutoriel, nous examinerons le contenu de deux livres d'histoire disponibles au format EPUB au sein du projet Gutenberg.

- [Cassell's History of England, Vol. 1](https://www.gutenberg.org/ebooks/48451)

- [Cassell's History of England, Vol. 2](https://www.gutenberg.org/ebooks/50710)

Ces deux volumes retracent l’histoire de l’Angleterre, de l’invasion romaine jusqu’à la dynastie des Tudors.

Le [projet Gutenberg](https://www.gutenberg.org) est une bibliothèque virtuelle qui propose des milliers de livres électroniques, disponibles dans divers formats (EPUB, TXT, HTML). Ces ouvrages sont numérisés à partir de livres physiques, appartenant principalement au domaine public.

### Le format EPUB : structure et intérêt

Un fichier EPUB est en réalité un fichier ZIP contenant :

- du texte : fichiers .xhtml
- des feuilles de style : .css
- des métadonnées : content.opf
- des images : .png, .jpg, .jpeg, .svg, etc.

Les images sont généralement situées dans le répertoire OEBPS.

**Commande d’extraction :**

Les commandes suivantes permettent de télécharger les fichiers EPUB et d'en extraire les images.

```bash
wget https://www.gutenberg.org/ebooks/48451.epub3.images

unzip 48451.epub3.images -d Epub/48451.epub3

wget https://www.gutenberg.org/ebooks/50710.epub3.images

unzip 50710.epub3.images -d Epub/50710.epub3
```

Après extraction, les répertoires OEBPS associés à chaque fichier EPUB contiendront un total de 1 862 images sur lesquelles nous appliquerons le modèle de classification.


### Le script Python pour le traitement

Le script final permet :

- de parcourir les dossiers EPUB
- d’identifier les images
- de les classer automatiquement
- d’enregistrer les résultats dans un fichier JSON

Chaque image est associée à :

- son chemin
- sa catégorie prédite
- un score de confiance

```python
from ultralytics import YOLO
import os
import json

def main():

    liste_data = []
    dossier_epub = "./Epub/"
    dossier_json = "./Json/"
    repertoires_epub = [os.path.join(dossier_epub, dir, "OEBPS") for dir in os.listdir(dossier_epub)]
    model = YOLO("./runs/classify/train7/weights/best.pt")
    for repertoire_epub in repertoires_epub:
        fichiers_jpg = [os.path.join(repertoire_epub, f) for f in os.listdir(repertoire_epub) if f.lower().endswith(('.jpg', '.png'))]
        if len(fichiers_jpg) > 0:
            results = model(fichiers_jpg, stream=True)
            for result in results:
                dict_data = {}
                dict_data["name"] = result.path
                dict_data["result"] = result.summary()[0]
                liste_data.append(dict_data)

    os.makedirs(dossier_json, exist_ok=True)

    with open(os.path.join(dossier_json, "data.json"), "w") as f:
        json.dump(liste_data, f, indent=4)


if __name__ == "__main__":
    main()
```

La structure des résultats :

Le fichier JSON généré contient pour chaque image :

```
    {
        "name": "./Epub/48451.epub3/OEBPS/6209511897615429371_i_106big.jpg",
        "result": {
            "name": "Carte",
            "class": 0,
            "confidence": 1.0
        }
    },
```

### Limites et biais liés au jeu de données d’apprentissage

Les images utilisées pour l’entraînement proviennent majoritairement de Wikimedia Commons et sont sélectionnées à partir de bases patrimoniales (Joconde, Mérimée, œuvres d’art documentées).

Ce choix introduit plusieurs biais :

- Les dessins proviennent d'un nombre limité d'artistes.

- Les tableaux correspondent majoritairement à des œuvres muséales françaises.

- Les photographies représentent surtout du patrimoine architectural.

- Les cartes géographiques issues de Wikimedia Commons sont souvent bien contrastées, centrées et propres. Les cartes géographiques anciennes, manuscrites ou fortement décorées peuvent être sous-représentées.

Le modèle apprend donc des éléments visuels propres aux sources utilisées, et non une définition abstraite et universelle des catégories. Un score de confiance élevé indique que l’image ressemble fortement aux exemples appris, mais ne garantit pas l’exactitude de la classification.

## Conclusion

Dans ce tutoriel, nous avons constitué un jeu d'images annotées à partir de la base de connaissances Wikidata et de la médiathèque multilingue de contenus Commons Wikimedia, puis nous avons réparti ces données selon trois ensembles (entraînement, validation, test). Nous avons ensuite fine-tuné un modèle pour qu'il soit capable de distinguer quatre catégories. Enfin, nous l'avons appliqué aux images disponibles dans deux livres au format numérique.

Cependant les résultats du modèle sont à nuancer. Pour améliorer les performances de notre modèle, il est nécessaire d’enrichir le jeu de données :

- en intégrant davantage d’exemples variés.

- en prenant en compte les cas limites et en intégrant les erreurs de classification repérées avec l'utilisation de la première version du modèle, afin de ré-entraîner une version améliorée sur l’ensemble de ces données.

Des jeux de données complémentaires peuvent être utilisés comme [Gallica : jeu d'images annotées pour la classification](https://api.bnf.fr/fr/node/181) ou [Nubis – Carte (Version 1). https://doi.org/10.34847/NKL.9E96QOS6](https://doi.org/10.34847/NKL.9E96QOS6).

Une version améliorée du modèle est disponible à cette [URL](https://huggingface.co/LaMOP/Yolo26n-Cls-Carte).

Ce modèle a été utilisé pour analyser un corpus important de fichiers EPUB issus du projet Kiwix [World History (Europe, Asia, Africa, Australia)](https://browse.library.kiwix.org/viewer#gutenberg_en_lcc-d_2025-12/Home).
Les résultats de cette analyse ont été enrichis de métadonnées et publiés dans un [entrepôt de données](https://nakala.fr/10.34847/nkl.264878np).
