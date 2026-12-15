---
title: Créer un jeu de cartes Timeline pour une utilisation sur table et dans Tabletop Simulator
slug: creer-jeu-timeline-tabletop-simulator
original: designing-a-timeline-tabletop-simulator
layout: lesson
collection: lessons
date: 2024-03-18
translation_date: YYYY-MM-DD
authors:
- Mita Williams
reviewers:
- Chris Young
- Adam Porter
editors:
- Rolando Rodriguez
translator:
- Émeline Dandeu
translation-editor:
- 
translation-reviewer:
-
review-ticket: https://github.com/programminghistorian/ph-submissions/issues/650
difficulty: 1
activity: transforming
topics: [website, creative-coding]
abstract: "Cette leçon explique comment utiliser nanDECK pour créer et partager un jeu de cartes, en version papier ou numérique, et l'utiliser pour tester les connaissances d'un groupe sur des événements historiques grâce à une mécanique de jeu de type *Timeline*. Cette leçon met également en avant les bonnes pratiques liées à la gestion d’images historiques numérisées."
avatar_alt: Image en noir et blanc représentant une carte à jouer as de pique, fabriquée par la National Playing Card Company
doi:  
---

{% include toc.html %}

## Mise en garde — Prérequis techniques

Cette leçon nécessite l’utilisation d’un logiciel dont la prise en main peut être techniquement exigeante, notamment pour les personnes qui ne sont pas familières avec les outils informatiques ou la programmation.

L’installation et l’utilisation du logiciel peuvent également être plus complexes sur les systèmes Linux et macOS, notamment parce qu’elles peuvent nécessiter le recours à une solution d’émulation. La procédure proposée dans cette leçon est principalement conçue pour Windows et peut ne pas être directement transposable à d’autres systèmes d’exploitation.

Les solutions d’émulation et leurs alternatives étant susceptibles d’évoluer ou de ne plus être maintenues, leur présentation détaillée dépasse le cadre de cette leçon. Les utilisateurs et utilisatrices sont invité·es à vérifier au préalable la compatibilité de leur système d’exploitation et les prérequis nécessaires à l’installation du logiciel.

## Introduction

Les élèves ne sont plus systématiquement invité·es à mémoriser par cœur des tableaux d'événements historiques et leurs dates, comme cela pouvait être le cas aux États-Unis au milieu du XIXe siècle[^1]. Sans entrer dans les débats[^2] sur l’intérêt d’enseigner la chronologie en classe, cette leçon part du principe qu'il est utile &laquo;&nbsp;d'aider les élèves à développer de solides connaissances de base dans nos disciplines&nbsp;&raquo;[^3] et que les jeux peuvent constituer un outil intéressant pour y parvenir. 

Inviter les élèves à créer un jeu — ou à modifier un jeu existant (un &laquo;&nbsp;mod&nbsp;&raquo;) — peut également leur permettre d'apprendre à manipuler et à transformer des objets numériques en objets physiques, lesquels sont ensuite réutilisables dans d'autres expériences pédagogiques. Ce tutoriel propose ainsi de créer un jeu, en version papier ou numérique, en s’appuyant sur la mécanique de construction chronologique popularisée par *Timeline*, le jeu de Frédéric Henry.

Tout comme les auteurs et autrices utilisent des traitements de texte pour concevoir des livres imprimés, les concepteurs et conceptrices de jeux disposent eux aussi d’outils spécialisés pour préparer leurs créations. Deux de ces outils numériques spécialisés sont présentés dans ce tutoriel&nbsp;: nanDECK d'Andrea Nini et Tabletop Simulator développé et édité par Berserk Games.

Enfin, la possibilité de créer un même jeu sous forme physique et numérique offre l’occasion de comparer ces deux supports et d’interroger leur influence sur l’expérience de jeu. La modification des règles ou des éléments d’un jeu familier permet également d’explorer les effets de ces transformations et d’envisager le jeu comme un objet que les élèves peuvent elles et eux-mêmes analyser, créer et transformer[^4].

## Aperçu de la leçon

Cette leçon débute par une brève réflexion sur les jeux, envisagés comme un moyen d’expression et de communication permettant aux élèves de comprendre, d’interpréter et de créer des expériences interactives, tout en insistant sur l’importance d’enseigner la conception de jeux au plus grand nombre. 

La leçon présente ensuite *Timeline*, un jeu éducatif sur le thème de l'histoire, ainsi que certaines de ses variantes. Les mécaniques de jeu n'étant pas protégées par le droit d'auteur, vous pouvez utiliser celles de *Timeline* pour créer votre propre jeu, que ce soit pour jouer ou pour explorer l'histoire. Après avoir posé ce cadre, deux outils numériques couramment utilisés par les personnes qui conçoivent des jeux, qu’elles soient amatrices ou professionnelles, sont présentés&nbsp;: nanDECK et Tabletop Simulator. Les différentes étapes permettant de créer un jeu de cartes inspiré de *Timeline* sont ensuite décrites&nbsp;: d'abord à l'aide du modèle de jeu fourni, consacré à l’histoire de l’île de La Réunion (France), puis à partir des éléments d’un prototype de six cartes que les lecteurs et lectrices peuvent télécharger et imprimer elles et eux-mêmes.

## Jouer durant le &laquo;&nbsp;Siècle ludique&nbsp;&raquo;

En 2013, le concepteur de jeux Eric Zimmerman publie &laquo;&nbsp;Manifesto for a Ludic Century&nbsp;&raquo;[^5] (Manifeste pour un Siècle ludique). Il y défend l’idée que les jeux occupent une place de plus en plus importante dans notre culture et que cette évolution nous amène à développer de nouvelles compétences pour comprendre et créer des expériences ludiques. 

Trois idées de son manifeste sont particulièrement utiles pour cette leçon&nbsp;:

**Les jeux sont de plus en plus présents dans notre manière de communiquer et de nous divertir**. Ils permettent de manipuler des informations, d’expérimenter et de participer activement, plutôt que de se contenter de recevoir un contenu.

**Comprendre les jeux est une forme de littératie**. De la même manière que savoir lire et écrire permet de comprendre et de produire des textes, comprendre les règles et les mécanismes d’un jeu permet de mieux appréhender les systèmes ludiques et, progressivement, d’apprendre à en créer soi-même.

**Jouer peut aussi conduire à concevoir**. Lorsque l’on cherche à comprendre pourquoi un jeu fonctionne, à modifier ses règles ou à imaginer de nouvelles façons d’y jouer, on commence déjà à adopter une démarche de conception. Cette dernière idée est particulièrement intéressante dans le cadre pédagogique&nbsp;: créer ou modifier un jeu ne consiste pas seulement à apprendre à jouer, mais aussi à réfléchir à ses règles, à ses mécanismes et aux choix qui façonnent l’expérience des joueurs et des joueuses. C’est dans cette perspective que cette leçon propose aux élèves de concevoir leur propre jeu.

Ces principes clés soulignent l’intérêt d’utiliser les jeux en classe et d’impliquer les élèves dans leur conception, en leur donnant la possibilité de les modifier et d’en créer de nouveaux.

Il n'est pas nécessaire, pour suivre cette leçon, d'être convaincu de l’importance que les jeux peuvent continuer à avoir dans l’enseignement et l’apprentissage de l’histoire[^6]. Néanmoins, les personnes qui s'interrogent sur la place des jeux dans l'éducation sont invitées à lire la partie &laquo;&nbsp;Why Games&nbsp;&raquo; de l'article &laquo;&nbsp;Interactive Fiction in the Humanities Classroom: How to Create Interactive Text Games Using Twine&nbsp;&raquo;[^7].

## Présentation de *Timeline*

*Timeline* est un jeu de cartes conçu par Frédéric Henry, publié pour la première fois en 2012 et toujours disponible à l'achat auprès de l'éditeur mondial de jeux [Asmodee](https://perma.cc/993M-GRFZ) et de sa filiale [Zygomatic](https://perma.cc/6D8J-PMMY). *Timeline* se joue de 2 à 8 personnes. Parce qu’il est facile à prendre en main et idéal pour jouer à plusieurs, *Timeline* est fréquemment présenté à la fois comme un jeu d’ambiance et comme un jeu éducatif. Le jeu est édité en plusieurs langues et décliné en différentes versions thématiques, notamment *Timeline&nbsp;: Inventions*, *Timeline&nbsp;: Musique et cinéma*, *Timeline&nbsp;: Histoire américaine*, et *Timeline&nbsp;: Star Wars*.

> Dans **Timeline**, chaque carte représente un événement historique, une invention ou une découverte, mais une seule de ses faces indique l’année au cours de laquelle cet événement a eu lieu. À tour de rôle, les personnes participantes placent une carte de leur main dans la rangée de cartes sur la table. Une fois la carte posée, la personne qui l'a placée la retourne pour révéler la date au verso. Si la carte a été placée dans l'ordre chronologique par rapport à toutes les autres cartes sur la table, elle reste en place&nbsp;; sinon, la carte est retirée du jeu et la personne qui l'a jouée prend une autre carte de la pioche. La première personne à avoir placé correctement toutes ses cartes remporte la partie[^8].

La mécanique de jeu consistant à ajouter des cartes à une série chronologique n'est pas exclusive à Timeline. En 2020, Tom James Watson a lancé [Wikitrivia](https://perma.cc/9RPB-U9VP), un jeu en ligne à jouer seul, dans lequel les joueurs et joueuses cherchent à battre leur propre &laquo;&nbsp;série&nbsp;&raquo; de cartes correctement ajoutées à une frise chronologique d'événements historiques tirés de Wikidata et de Wikipedia. En août 2023, le New York Times a lancé une version bêta d'un quiz historique hebdomadaire appelé [Flashback](https://perma.cc/DDE5-9FFU), dans lequel les personnes participantes doivent classer huit événements historiques par ordre chronologique[^9].

Des jeux comme *Wikitrivia* et *Flashback*, qui reprennent cette mécanique de *Timeline*, sont compatibles avec le principe selon lequel le droit d’auteur français ne protège pas les règles d’un jeu. Dans un arrêt du 29 novembre 2005, n° 04-12.721, la Cour de cassation a expressément affirmé&nbsp;: &laquo;&nbsp;La propriété littéraire et artistique ne protège pas les idées ou concepts, mais seulement la forme originale sous laquelle ils se sont exprimés.&nbsp;&raquo; [^10]

## Pourquoi jouer à *Timeline* en classe ?

Jouer en classe peut permettre aux élèves de tester leurs connaissances en dehors d'un cadre d'évaluation formel et de la pression qui l'accompagne. *Timeline* met les joueurs et joueuses au défi non seulement en leur demandant de mobiliser leurs connaissances de la chronologie des événements représentés sur les cartes, mais aussi en faisant appel à des compétences métacognitives, puisque les élèves doivent évaluer leur propre degré de certitude à l'égard des connaissances qu’ils mobilisent pour jouer[^11].

### Comment créer votre propre version de *Timeline* ?

Pour créer un jeu qui reprend la mécanique de *Timeline*, seul un petit ensemble de cartes est nécessaire. Il est possible de fabriquer ses propres cartes en pliant une feuille de papier en deux, trois fois de suite, puis en découpant le papier le long des plis pour obtenir huit cartes. Il est également possible d'acheter et d'utiliser un paquet de fiches bristol (papier cartonné au format A8). Chaque carte comporte uniquement le nom de l'événement au recto, tandis que le verso indique le nom de l’événement et l’année correspondante.

Pour ce type de jeu occasionnel, les cartes faites à la main étaient tout à fait suffisantes pour créer une expérience agréable. Cela dit, les cartes ainsi fabriquées pourraient être améliorées par l'ajout de photographies, ce qui fournirait des indices contextuels supplémentaires pour aider à réfléchir et à estimer la date à laquelle chaque photographie avait été prise. Cependant, rassembler les images, les imprimer, les découper et les transférer sur les cartes demanderait beaucoup de temps et d’efforts. Heureusement,  plusieurs outils numériques permettent aujourd’hui de faciliter ce travail.

## Pourquoi concevoir et partager en classe votre propre version de *Timeline* à l’aide d’outils numériques  ?

Il existe de nombreuses raisons d'apprendre à concevoir, modifier et créer des cartes imprimées à l'aide d'outils numériques. Les modèles numériques peuvent être facilement modifiés ou ajustés, par exemple en cas de confusion ou de réactions inattendues de la part des personnes qui participent au jeu. L’enregistrement du modèle de conception d’un jeu de cartes sous forme numérique permet, si nécessaire, de le retrouver et de le reproduire rapidement.

Un modèle numérique (template) peut également être partagé au sein d’un groupe de personnes, par exemple dans une classe, afin que chaque personne puisse créer ses propres cartes. Une fois terminées, ces cartes peuvent être rassemblées et imprimées en une seule fois pour former un seul et même jeu. Par exemple, chaque élève peut être invité à créer un petit ensemble de cartes *Timeline* portant sur les événements d'une période donnée de l'histoire, éventuellement limité à un certain sujet ou à une certaine zone géographique. Le paquet de cartes d’une classe peut ainsi combiner une variété de cartes portant sur l'histoire locale du sport, l'histoire de la médecine, les moments clés de l'architecture ou encore une sélection de peintures. C’est ce &laquo;&nbsp;mélange d'histoires&nbsp;&raquo; qui rend le jeu *Timeline* particulièrement amusant, et c'est un aspect que le jeu met particulièrement en avant&nbsp;:

>Pouvait-on boire du champagne lorsque Darwin posa les bases de la théorie de l'évolution ? Le fer à repasser a-t-il été inventé avant ou après le premier voyage de l'homme dans l'espace ? Combinez votre intuition et vos connaissances historiques avec le jeu *Timeline*[^12].

S'il est utilisé en classe, ce tutoriel peut être complété par les conseils d’un bibliothécaire pour trouver sur Internet des images historiques pertinentes[^13]. Cette occasion peut également être mise à profit pour apprendre aux élèves à reconnaître et à comprendre les mentions de droits d’auteur liées aux licences Creative Commons, afin de déterminer si les images trouvées peuvent être utilisées en dehors des &laquo;&nbsp;exceptions pédagogiques&nbsp;&raquo; prévues par le droit français.[^14]

## Comment créer votre propre version de *Timeline* à l'aide d'outils numériques ?
Au moment de la publication de cet article, Microsoft met gratuitement à disposition les versions web de Word et d'Excel pour toute personne disposant d’une adresse e-mail et créant un compte sur sa plateforme. Il est possible de générer et d'imprimer des cartes à jouer grâce à la fonctionnalité de publipostage de Word, qui permet d'importer du texte et des images stockées localement à partir d'un fichier Excel dans des &laquo;&nbsp;étiquettes&nbsp;&raquo; (cartes) personnalisées dans Word. Des solutions libres et gratuites telles que LibreOffice et Apache OpenOffice proposent également des fonctionnalités de publipostage entre leur tableur et leur traitement de texte, permettant de générer des documents ou des étiquettes à partir de données structurées. Pour concevoir des cartes simples, cette solution, à la fois largement accessible et fonctionnelle, peut tout à fait répondre aux besoins.

Cela étant, la création de prototypes de cartes peut également se faire avec nanDECK, un outil couramment utilisé par les personnes qui créent des jeux, qu’elles soient amatrices ou professionnelles — c’est le cas notamment d’[Elizabeth Hargrave](https://fr.wikipedia.org/wiki/Elizabeth_Hargrave), autrice de jeux de société[^15].

## Présentation de nanDECK et mode d’emploi
Un aspect fondamental de la conception d’un jeu réside dans l’ajustement progressif de ses cartes, à travers un processus itératif de tests et d’observation des effets des modifications apportées au design. nanDECK est un logiciel développé pour Windows et conçu pour aider les personnes qui créent des jeux à concevoir et à imprimer des jeux de cartes pour le prototypage et les phases de test.

L'outil a été créé et mis à disposition gratuitement par Andrea 'Nand' Nini. Le logiciel est en cours de développement depuis sa version 1.0 sortie en avril 2006. La version la plus récente (au moment de la rédaction de cet article) est NanDECK 1.28.2 ou ultérieure, publiée en avril 2025.

Bien qu’initialement conçu pour créer des cartes à jouer, nanDECK peut également être utilisé pour générer des graphismes destinés à d’autres éléments de jeu, tels que les jetons ou les tuiles.

### Installation de nanDECK

#### Windows
nanDECK est compatible avec toutes les versions de Windows. [Le logiciel peut être téléchargé](https://nandeck.com/archives/199), décompressé, puis exécuté sans installation préalable. Il peut ainsi être lancé directement depuis une clé USB.

#### Linux
Sous Linux, il est possible d’utiliser nanDECK en installant l'émulateur Windows [Wine](https://www.winehq.org/), ainsi que les [polices de base Microsoft](https://sourceforge.net/projects/corefonts/files/the%20fonts/).

#### macOS
nanDECK peut être téléchargé et exécuté sur macOS grâce à l'émulateur Windows [Wine](https://www.winehq.org/). Cependant, sur les ordinateurs Apple fonctionnant sous macOS Catalina ou une version ultérieure, des étapes supplémentaires sont nécessaires, puisque Wine n’est plus compatible avec les systèmes qui ne prennent plus en charge les applications 32 bits.

Le manuel officiel de nanDECK[^16] propose une solution de contournement qui consiste à [installer Winebottler](https://winebottler.kronenberg.org/) et [XQuartz](https://www.xquartz.org/) afin de faire fonctionner la version Windows sur un ordinateur Mac. Winebottler n'étant plus activement maintenu depuis 2022, les personnes utilisant une version récente de macOS (Sequoia ou Tahoe) peuvent également utiliser [CrossOver](https://www.codeweavers.com/crossover?srsltid=AfmBOoouNU_wC3vvgShtcZh7CN1aqxy6eTOrqzTmExXJkI3ivJ6W0nol) (un logiciel commercial et propriétaire) ou [Whisky](https://getwhisky.app/fr/) (un logiciel gratuit, basé sur Wine 8/9, compatible Apple Silicon). Par ailleurs, il est possible d'installer et d'utiliser nanDECK dans un environnement Windows virtualisé, avec un logiciel tel que [Virtual Box](https://www.virtualbox.org/) ou de recourir à une application payante telle que [Parallels](https://www.parallels.com/products/desktop/).

### Problèmes d'installation
En cas de problème d’installation, plusieurs forums en ligne permettent de trouver de l’aide et d’échanger avec des personnes susceptibles de répondre aux questions. Le développeur de nanDECK, Andrea Nand, très actif sur le [forum des utilisateurs de nanDECK sur BoardGameGeek](https://perma.cc/FJ9V-N4VA). Il existe également une communauté plus restreinte, mais toujours active, de [personnes qui utilisent nanDECK sur Reddit](https://www.reddit.com/r/nanDECK/).

## Comment utiliser nanDECK pour créer des cartes
Cette partie débute par une présentation de l'interface de nanDECK et de ses principaux éléments. Elle propose ensuite un script de 12 lignes, accompagné d’explications détaillées pour chaque ligne, afin d'expliquer les différentes instructions et leur fonctionnement. L'exemple présenté provient d’un projet réalisé par la traductrice de la version française de cet article, destiné à générer un jeu *Timeline* de 59 cartes portant sur l’histoire de l’île de La Réunion (France). Ce cas pratique repose sur un fichier Excel stocké localement, contenant les libellés de chaque carte ainsi que les chemins d'accès aux fichiers image utilisés pour les illustrer. Des instructions spécifiques sont également fournies pour les personnes qui préfèrent utiliser Google Sheets plutôt qu'Excel. Enfin, cette partie propose des liens vers un ensemble de fichiers nécessaires pour générer son propre jeu de six cartes *Timeline*.

Cette leçon se limite à l’analyse d’un script permettant de générer un jeu de cartes de type Timeline&nbsp;; elle ne fournit pas d'instructions générales sur l’utilisation de nanDECK. Pour découvrir nanDECK en vidéo, la [série de cinq tutoriels de Ryan Langewisch sur YouTube](https://www.youtube.com/watch?v=I1IPl3nT1Og&list=PLdHW9On5G8NJm5m1mULabskVYsM84M_SL) constitue une ressource particulièrement utile. Le manuel de nanDECK, rédigé par Andrea Nini et disponible en ligne sous la forme d'un [document PDF de 198 pages](https://perma.cc/49KL-BJA6), est également une ressource précieuse.

### L'interface principale de nanDECK
Le manuel de nanDECK présente l’outil de la manière suivante&nbsp;:


>nanDECK est un programme capable de générer des éléments graphiques à partir de scripts&nbsp;: chaque ligne du script correspond à une commande permettant d’afficher du texte, des rectangles ou d’autres formes graphiques. Bien qu’il ait été conçu principalement pour la création de cartes, il peut également être utilisé pour générer une grande variété d’objets graphiques. Chaque carte est gérée comme une page indépendante sur laquelle vous pouvez dessiner différents éléments. Pour commencer, il suffit de rédiger le script dans la grande zone d’édition située au centre de la fenêtre&nbsp;:

{% include figure.html filename="fr-tr-creer-jeu-timeline-tabletop-simulator-01.png" alt="Capture d’écran de la fenêtre principale de l’interface de nanDECK version 1.28"  caption="Figure 1. Capture d’écran de la fenêtre principale de l’interface de nanDECK version 1.28" %}

Chaque commande d'un script dans nanDECK se compose d’un mot-clé, d’un signe égal (`=`) et d’une série de paramètres. Il est indispensable de consulter le manuel de nanDECK pour connaître les paramètres disponibles pour chaque commande. Par exemple, pour la commande `FONT`, le manuel indique&nbsp;:


>FONT
>
>Cette commande définit la police utilisée pour toute commande TEXT qui la suit (voir page 164). Notez qu’elle ne s’applique pas à une plage de cartes. Si vous souhaitez une consigne applicable à une plage, utilisez plutôt FONTRANGE (voir page 105).
>
>Syntaxe&nbsp;:
>
>FONT = "nom de la police", taille de la police, style, couleur html de la police, couleur html de l'arrière-plan, contour x, contour y, axe x, axe y, espace entre les caractères
>
>Paramètres&nbsp;:
>
>* &laquo;&nbsp;nom de la police&nbsp;&raquo;&nbsp;: nom de la police de caractères (chaîne)
>* taille de la police&nbsp;: taille de la police de caractères, en points typographiques (1 point = 1/72 de pouce)
> * style&nbsp;: style de la police et options de mise en forme (flag) utilisés&nbsp;; les valeurs acceptées sont&nbsp;: 
	* B&nbsp;: gras
	* I&nbsp;: italique
	* U&nbsp;: souligné
	* S&nbsp;: barré


Ces éléments étant définis, le code suivant permet d’illustrer leur fonctionnement&nbsp;:

```
FONT = Arial, 32, B, #0000FF
```

Il définit les paramètres suivants&nbsp;: police Arial, taille 32, style gras, et texte en couleur bleue (au format hexadécimal).

La commande `FONT` fait partie des rares instructions de nanDECK qui s’appliquent à l’ensemble des cartes du jeu. Pour la plupart des autres commandes de nanDECK, le premier paramètre sert à indiquer la plage de cartes à laquelle la commande s’applique. Par exemple, le premier paramètre de `FONT RANGE` est `range` (*plage*). Pour utiliser la police Arial, en bleu et en gras pour les 20 premières cartes, il faudrait utiliser le code suivant&nbsp;:

```
FONTRANGE = 1-20, Arial, 32, B, #0000FF
```

Parmi les éléments fréquemment utilisés pour la conception des cartes, on retrouve&nbsp;: `BORDER` (*bordure*), `TEXT` (*texte*), `IMAGE` (*image*), `COLOR` (*couleur*), `RECTANGLE` (*rectangle*) et `CIRCLE` (*cercle*).

Il est également possible, dans nanDECK, de définir des paramètres de manière dynamique, à l’aide d’expressions encadrées par `{` et `}`.

```
TEXT="1-{(EVENEMENT)}",\[EVENEMENT]
```

## Comprendre un script nanDECK destiné à créer un jeu de cartes
La possibilité de générer un jeu de cartes *Timeline* à partir de seulement douze lignes de script illustre bien la puissance de nanDECK.

{% include figure.html filename="fr-tr-creer-jeu-timeline-tabletop-simulator-02.png" alt="Capture d’écran de nanDECK montrant les douze lignes de script servant à créer un jeu de cartes Timeline."  caption="Figure 2. Capture d’écran de nanDECK montrant les douze lignes de script servant à créer un jeu de cartes Timeline." %}

La partie suivante détaille le script, ligne par ligne, afin de montrer comment les différents éléments sont combinés pour former les cartes. L'exemple utilisé est celui qui a servi à générer un jeu *Timeline* de 59 cartes représentant des événements historiques de l’île de La Réunion (France)&nbsp;:

### Ligne 1&nbsp;: COMMENTAIRES
Dans nanDECK, tout texte débutant par un point-virgule n’est pas pris en compte comme une commande, mais comme un &laquo;&nbsp;commentaire&nbsp;&raquo;, c’est-à-dire une note explicative destinée à la personne utilisant le programme.

```
1. ; Ceci est le Timeline_Reunion d’Émeline Dandeu, un mod inspiré du jeu _Timeline_ de Frédéric Henry
```

Il est également possible d’ajouter un commentaire en fin de ligne, après une instruction, en utilisant deux points-virgules&nbsp;:

```
2. PAGE=21,29.7,portrait,HV ;; ceci définit les dimensions de la page en centimètres
```

### Ligne 2&nbsp;: PAGE
La commande `PAGE` définit les dimensions et l’orientation de la page, ce qui s’avère utile pour la création et l’impression du PDF.


>Paramètres&nbsp;:
>
>* **width** (largeur)&nbsp;: largeur de la page (en cm)
>* **height** (hauteur)&nbsp;: hauteur de la page (en cm)
>* **orientation**&nbsp;: l'orientation peut être choisie entre&nbsp;:
>	* LANDSCAPE (paysage)&nbsp;: horizontal
>	* PORTRAIT&nbsp;: vertical
>* **Flags** (options)&nbsp;: pour spécifier un comportement spécial pour les pages, dont les valeurs possibles sont&nbsp;:
>* H&nbsp;: les cartes sont centrées horizontalement
>* V&nbsp;: les cartes sont centrées verticalement


```
2. PAGE=21,29.7,portrait,HV ;; ceci définit les dimensions de la page en centimètres
```

La ligne ci-dessus définit la taille de la page dans l’équivalent métrique du format standard américain 8,5" x 11" (21 x 29,7 cm), en orientation portrait. nanDECK interprète `HV` comme une instruction lui permettant d’effectuer les calculs nécessaires pour centrer les cartes à la fois horizontalement et verticalement.

### Ligne 3&nbsp;: TAILLE DE LA CARTE
L’instruction `CARDSIZE` permet de définir la largeur et la hauteur de chaque carte (en centimètres).

```
3. CARDSIZE=4,6.5
```

Si cette ligne est omise, nanDECK applique par défaut une taille de 6 x 9 cm. Toutefois, les cartes générées avec cette taille par défaut sont plus grandes que les cartes à jouer classiques, qui mesurent 2,5 x 3,5 pouces, soit environ 5,71 x 8,89 cm.

Pour le jeu donné en exemple, les cartes sont conçues dans des dimensions plus petites, proches de celles des cartes *Timeline* publiées par Asmodee.

### Ligne 4&nbsp;: LIEN
La commande `LINK` permet de connecter nanDECK à des données externes, soit à partir d'un fichier texte contenant des valeurs séparées par des virgules (format CSV), soit à partir d'un tableur Excel (`.xls` ou `.xlsx`). Le tableur utilisé dans cet exemple s'intitule `Reunion-Timeline.xlsx`.

Il est également possible de connecter nanDECK à un tableur Google Sheets en suivant les étapes supplémentaires décrites dans le manuel de nanDECK, dans la partie consacrée à la commande `LINK`[^16]. Ces étapes sont reproduites ci-dessous&nbsp;:


>Vous pouvez également connecter un document Google Sheets en utilisant l'identifiant (ID) du fichier à la place du paramètre &laquo;&nbsp;filename&nbsp;&raquo; (nom de fichier), mais vous devez d’abord le partager en suivant les étapes suivantes&nbsp;:

>* Ouvrez le fichier dans Google Drive, depuis un navigateur web
>* Cliquez sur l'icône Partager (en haut à droite)
>* Choisissez une option de partage par lien, par exemple &laquo;&nbsp;Tous les utilisateurs qui ont le lien&nbsp;&raquo;
>
>Google vous affichera alors un lien du type&nbsp;: `https://docs.google.com/spreadsheets/d/SAMPLE_ID/edit?usp=sharing`
>
>Copiez et collez l’identifiant figurant dans ce lien dans une ligne nanDECK, comme ceci&nbsp;: 
>LINK=SAMPLE_ID
>
>Vous pouvez aussi sélectionner une feuille spécifique avec la syntaxe suivante&nbsp;:
>LINK=ID!Nom_de_la_feuille
>Exemple&nbsp;:
>LINK=SAMPLE_ID!Beta
>
>Mais vous devez également activer la publication sur le Web en suivant ces étapes&nbsp;:
>* Ouvrez la feuille de calcul dans un navigateur
>* Dans le menu, sélectionnez Fichier → Partager → Publier sur le Web
>* Cliquez sur le bouton &laquo;&nbsp;Publier&nbsp;&raquo;


À noter&nbsp;: nanDECK part du principe que la première ligne du fichier lié contient les noms des champs à importer.

```
LINK = “Reunion-Timeline.xlsx”, “Année”, “Evénement”, “Images”
```

Si les noms des champs sont omis, ils sont automatiquement repris de la première ligne du fichier. C’est le cas dans notre exemple.

```
4. LINK = "Reunion-Timeline.xlsx"
```

Le tableau ci-dessous présente une version tronquée de la feuille de calcul, avec à la fois sa première et sa dernière ligne.

|                    | A                   | B                   | C                   |
| --------------------------- | --------------------------- | --------------------------- | --------------------------- |
| 1 | Année | Évènement | Images  |
| 2 | 1153 | Le géographe arabe Al Idrissi cartographie l'île sous le nom de &laquo;&nbsp;Dina Morgabin&nbsp;&raquo; | Dina-Morgabin.jpg |
| 3 | 1663 | Les français peuplent l’île pour la première fois | francais-peuplent-ile.jpg |
| 4 | 1730 | Le pirate La Buse est exécuté | pirate-calaisien-olivier-levasseur-dit-la-buse.jpg |
| 5 | 1811 | Révolte des esclaves de Saint-Leu | revolte-des-esclaves.jpg |
| 6 | 1841 | Edmond Albius découvre le processus de fécondation de la vanille | edmond-albius-764e6.jpg |
| 7 |  | Le géographe arabe Al Idrissi cartographie l'île sous le nom de &laquo;&nbsp;Dina Morgabin&nbsp;&raquo; | Dina-Morgabin.jpg |
| 8 |  | Les français peuplent l’île pour la première fois | francais-peuplent-ile.jpg |
| 9 |  | Le pirate La Buse est exécuté | pirate-calaisien-olivier-levasseur-dit-la-buse.jpg |
| 10 |  | Révolte des esclaves de Saint-Leu | revolte-des-esclaves.jpg |
| 11 |  | Edmond Albius découvre le processus de fécondation de la vanille | edmond-albius-764e6.jpg |

### Ligne 5&nbsp;: BORDURES
Les paramètres de la commande `BORDER` (bordures) sont les suivants&nbsp;:


>* **type**&nbsp;: le type de bordure peut être choisi parmi&nbsp;:
>	* RECTANGLE&nbsp;: dessine un rectangle (valeur par défaut)
>	* ROUNDED&nbsp;: dessine un rectangle aux coins arrondis
>	* MARK&nbsp;: dessine des traits de coupe
>* **couleur html**&nbsp;: noir si aucune couleur n’est spécifiée
>* **épaisseur**&nbsp;: en cm. L’épaisseur de la bordure est mesurée entre deux cartes. Par exemple, une épaisseur de 1 cm correspond à une bordure de 0,5 cm sur chaque carte. Les **repères** permettent de dessiner des traits qui dépassent des bords des cartes et facilitent leur découpe.


```
5. BORDER = RECTANGLE, #000000, 0.25, MARKDOT
```

Dans cet exemple, nanDECK doit tracer une bordure noire et rectangulaire autour de chaque carte, ainsi que des repères de coupe en pointillés.

{% include figure.html filename="fr-tr-creer-jeu-timeline-tabletop-simulator-03.png" alt="Exemple d’une page de cartes créée via nanDECK, avec les bordures noires souhaitées et les lignes de découpe en pointillés visibles."  caption="Figure 3. Exemple d’une page de cartes créée via nanDECK, avec les bordures noires souhaitées et les lignes de découpe en pointillés visibles." %}

### Ligne 6&nbsp;: IMAGE
nanDECK comprend un éditeur visuel de base qui permet de dessiner des formes ou d'importer des images sur les cartes. Dans ce jeu, des images `.jpg` externes sont ajoutées, issues de diverses collections numériques consacrées à l’histoire et stockées dans un répertoire local.

De nombreux paramètres et indicateurs sont associés à la commande `IMAGE`, comme en témoigne sa syntaxe&nbsp;:


>IMAGE = plage, fichier image, position x, position y, largeur, hauteur, angle, option, alpha, largeur de texture, hauteur de texture, inclinaison x, inclinaison y, largeur de l’image, hauteur de l’image, position x, position y, copie x, copie y.


Comprendre l’ordre des éléments dans la syntaxe peut aider à interpréter la commande IMAGE dans le script&nbsp;:

```
6. IMAGE="1-{(IMAGES)}",\[IMAGES],0%,0%,100%,60%,0,PTG
```

nanDECK peut calculer automatiquement le nombre d'éléments répertoriés dans un champ donné d'une feuille de calcul. Pour ce faire, il utilise une expression encadrée par des accolades. Dans ce cas, l'expression {(IMAGES)} indique à nanDECK de calculer le nombre d'éléments répertoriés dans le champ `IMAGE`. Ici, il y a 59 images, donc {(IMAGES)} renvoie `59`. La ligne 6 de la figure 4 ci-dessous, `IMAGE="1-{(IMAGES)}"` demande ainsi à nanDECK d'imprimer les images correspondant aux lignes 1 à 59.

Dans la fenêtre d'instruction, il peut parfois être difficile de déterminer précisément à quel paramètre correspondent les nombres ou les termes listés après chaque commande. Pour identifier le paramètre représenté par une variable, il suffit de passer le curseur de la souris dessus et de consulter le rappel de syntaxe&nbsp;: nanDECK affiche alors en surbrillance le nom du paramètre concerné.

{% include figure.html filename="fr-tr-creer-jeu-timeline-tabletop-simulator-04.png" alt="Le texte en surbrillance correspond à la variable sur laquelle le curseur de la souris est actuellement positionné."  caption="Figure 4. Le texte en surbrillance correspond à la variable sur laquelle le curseur de la souris est actuellement positionné." %}

Le script de la figure 4 demande à nanDECK d'insérer l'image indiquée dans le champ "Image" de la feuille de calcul, de la placer à la position 0,0, et de lui permettre de remplir 100 % de la largeur de la carte, si possible, mais seulement 60 % de sa hauteur, si possible. La sélection de l’option {(P)} indique à nanDECK de conserver les proportions originales de l'image. L’option {(G)} permet de convertir toutes les images en niveaux de gris, afin d’uniformiser l’apparence des cartes du jeu. Le résultat apparaît dans l'exemple ci-dessous, où nanDECK a inséré l'image correspondant au fichier {(Images/revolte-des-esclaves.jpg)}&nbsp;:

{% include figure.html filename="fr-tr-creer-jeu-timeline-tabletop-simulator-05.png" alt="Une carte générée avec nanDECK."  caption="Figure 5. Une carte générée avec nanDECK." %}

### Lignes 7 et 9&nbsp;: POLICE

nanDECK peut utiliser les polices de caractères installées sur votre machine. Le code ci-dessous définit la mise en forme de la police&nbsp;: 

```
7. FONT=Arial,14,BT,#000000
8. TEXT="1-{(ANNEE)}",\[ANNEE],25%,60%,52%,9%
9. FONT=Arial,7.5,,#000000
```
À la ligne 7, nanDECK est configuré pour utiliser la police Arial à la taille 14, en gras, sur un fond transparent. La ligne 8 demande à nanDECK de générer le texte du champ `ANNEE` avec cette police, et la ligne 9 réduit la taille de la police à 7,5 lorsqu'elle est appliquée au champ `EVENEMENT` (généré à la ligne 10). Les deux virgules consécutives de la ligne 9 indiquent à nanDECK que le paramètre de `style` est vide, ce qui laisse le texte sans mise en forme particulière.

### Lignes 8 et 10&nbsp;: TEXTE

nanDECK propose différentes options pour ajouter du `TEXTE` sur les cartes&nbsp;:


>TEXT = "plage", "texte", position x, position y, largeur, hauteur, alignement horizontal, alignement vertical, angle, alpha, épaisseur du contour, décalage circulaire, angle circulaire, facteur de largeur, facteur de hauteur.


Dans cet exemple, la mise en forme du texte est restée simple, mais son positionnement a posé quelques difficultés. La plupart des cartes à jouer ont deux faces&nbsp;: le recto et le verso. Dans de nombreux jeux, la majeure partie des informations pertinentes se trouve sur le recto de la carte, tandis que le verso est simplement décoratif ou indique le type de carte. Dans un jeu de *Timeline*, chaque carte possède ainsi deux faces&nbsp;: l’une indiquant le nom ou la description de l'événement, et l’autre portant le nom et la date de l'événement.

```
8. TEXT="1-{(ANNEE)}",\[ANNEE],25%,60%,52%,9%
10. TEXT="1-{(EVENEMENT)}",\[EVENEMENT],4.5%,68.5%,91%,30%,CENTER,WORDWRAP
```

La ligne 8 du script demande à nanDECK d'écrire l'année pour chaque carte dont le champ `ANNEE` de la feuille de calcul contient une valeur. La ligne 10 demande à nanDECK d'écrire une description de l'événement pour chaque carte dont le champ `EVENEMENT` de la feuille de calcul contient une valeur. Comment ce script permet-il alors de produire les cartes nécessaires pour jouer à *Timeline* ?

Plutôt que d'utiliser des scripts complexes pour s'assurer que l'année n'apparaisse que sur une seule face de chaque carte imprimée, il suffit de demander à nanDECK d'imprimer uniquement les informations renseignées dans la feuille de calcul Excel liée. Dans cette feuille de calcul (reproduite dans le tableau ci-dessous), les 59 premières lignes contiennent une image, une description et une année à imprimer sur la face de la carte. Les 59 lignes suivantes ne contiennent qu'une image et une description, le champ &laquo;&nbsp;année&nbsp;&raquo; étant laissé vide.

|                    | A                   | B                   | C                   |
| --------------------------- | --------------------------- | --------------------------- | --------------------------- |
| 1 | Année | Évènement | Images  |
| ... | ... | ... | ... |
| 57 | 1642 | Au nom du roi Louis XIII, les Français s'approprient le territoire, baptisé &laquo;&nbsp;île Bourbon&nbsp;&raquo; | Louis_XIII_par_de_Champaigne.jpg |
| 58 | 1668 | Anne Mousse est la première femme à naître sur l'île | Anne_Mousse.jpg |
| 59 | 1848 | L'abolition de l'esclavage est proclamée | garreau-abolition-esclavage-reunion.jpg |
| 60 | 1918 | Grippe espagnole&nbsp;: 10% de la population est décimée | grippeespagnole.jpg |
| 61 |  | La Réunion devient un département d’outre-mer | departementalisation.jpg |
| 62 |  | Nicole Robinet de la Serve crée l'association des Francs-Créoles | robinet-de-la-serve.jpg |
| 63 |  | Création du muséum d'histoire naturelle de La Réunion | Le_Muséum_dhistoire_naturelle_de_Saint-Denis_de_la_Réunion_(4128766888).jpg |

Cette méthode n'est certes pas la plus efficace, car les informations nécessaires à la génération de nouvelles cartes doivent être saisies deux fois dans la feuille de calcul (une entrée avec l'année et une autre sans), mais elle permet néanmoins d'obtenir le résultat souhaité.

### Ligne 11 et 12&nbsp;: RECTO/VERSO et IMPRESSION

L'un des principaux atouts de nanDECK est sa capacité à générer des faces et des dos de cartes parfaitement synchronisés. Il y parvient grâce aux commandes `DUPLEX` (recto/verso) et `PRINT` (impression).


>DUPLEX
>Cette commande permet de copier une carte (ou une plage de cartes) vers une autre position (ou plage de positions) calculée automatiquement par le logiciel. Elle est utile pour gérer les doublons ou synchroniser la face et le dos des cartes en vue d’une impression recto-verso.


```
DUPLEX = “plage de cartes face”, “plage de cartes dos”, numéro
```

Afin d'aligner les faces et les dos des cartes, il faut désigner la plage que vous souhaitez dupliquer. Dans le cas présenté en exemple, il y a 59 cartes uniques&nbsp;: les rectos sont générés à partir des cartes des plages 1 à 59, et les versos à partir des cartes des plages 60 à 118.

```
11. DUPLEX = 1-59,60-118
12. PRINT = DUPLEX
```

Avant de pouvoir imprimer le jeu de cartes, il faut d'abord sélectionner le bouton *Validate Deck* pour vérifier que la syntaxe de votre script est correcte. Il est ensuite possible de sélectionner le bouton *Build Deck* pour générer votre jeu de cartes&nbsp;: un aperçu des cartes générées s’affiche dans le panneau de droite. Dans cet aperçu, un nombre surprenant de cartes vierges peut apparaître, mais il ne faut pas s’en inquiéter. nanDECK insère ces cartes vierges dans le jeu afin de produire un document PDF correctement aligné lors de l'impression.

{% include figure.html filename="fr-tr-creer-jeu-timeline-tabletop-simulator-06.png" alt="Deux pages générées par nanDECK pour l'impression. Les pages sont orientées de manière à pouvoir être pliées ensemble afin d’obtenir des cartes recto-verso parfaitement alignées."  caption="Figure 6&nbsp;: Deux pages générées par nanDECK pour l'impression. Les pages sont orientées de manière à pouvoir être pliées ensemble afin d’obtenir des cartes recto-verso parfaitement alignées." %}

Enfin, le bouton *Print Deck* permet de demander à nanDECK de générer le jeu sous forme de fichier PDF, prêt à être imprimé. nanDECK peut générer le jeu de différentes manières&nbsp;: chaque carte générée par le programme peut être enregistrée sous forme d’image séparée, ou bien toutes les cartes peuvent être regroupées dans un seul PDF, prêt à être imprimé, assemblé, découpé et collé. Étant donné que la conception de jeux passe généralement par plusieurs phases de test en situation réelle — chacune donnant lieu à des ajustements successifs —, la capacité de nanDECK a régénérer facilement différentes versions d’un jeu de cartes est extrêmement précieuse[^15].

## Créer votre propre *Timeline*
Afin de faciliter la prise en main de nanDECK et de Tabletop Simulator, un kit (en anglais) de fichiers de démarrage [à télécharger sur GitHub](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/designing-a-timeline-tabletop-simulator.zip) est mis à disposition. Il contient deux sous-dossiers&nbsp;: l'un nommé `nanDECK` et l'autre `Tabletop-Simulator`.

Le sous-dossier `nanDECK` contient&nbsp;:

- [**PH_nandeck_Your_Timeline.txt**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/nanDECK/PH_nandeck_Your_Timeline.txt)&nbsp;: le script à ouvrir dans nanDECK
- [**Build-Your-Own-Timeline.xlsx**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/nanDECK/Build-Your-Own-Timeline.xlsx)&nbsp;: la feuille de calcul que le script utilise dans nanDECK pour localiser les éléments et construire le jeu de cartes
- Six images au format `.png` provenant du Noun Project et utilisées sous licence Creative Commons BY ou sous licence Pro (leur réutilisation nécessite donc de respecter les conditions de la licence, notamment en matière d’attribution).

Comme dans l'exemple précédent, [**PH_nandeck_Your_Timeline.txt**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/nanDECK/PH_nandeck_Your_Timeline.txt) commence par trois lignes de commentaires, suivies de onze lignes de commandes. Contrairement à l'exemple précédent, ce script est relié à un tableur Google Sheets plutôt qu'à un fichier Excel.

```
1   ; This is a template to create your own mod inspired by the game Timeline by Frederic Henry
2   ; This template generates a deck from a Google Sheet
3   ;
4   PAGE=21,29.7,portrait,HV
5   CARDSIZE=4,6.5
6   LINK = 1lP2mFRcxEsJeDniVy8byPMkwRe7JfkI78OR7NDe9zkU
7   BORDER = RECTANGLE, #000000, 0.25, MARKDOT
8   IMAGE="1-{(IMAGES)}",[IMAGES],0%,0%,100.299%,59.743%,0,PTG
9   FONT=Arial,14,BT,#000000
10  TEXT="1-{(YEAR)}",[YEAR],25%,60%,52%,9%
11  FONT=Arial,7.5,,#000000
12  TEXT="1-{(FACT)}",[FACT],4.5%,68.5%,91%,30%,CENTER,WORDWRAP
13  DUPLEX = 1-6,7-12
14  PRINT = DUPLEX
```

La ligne 4 indique à nanDECK que la taille de la page correspond à l'équivalent métrique du format 8,5 x 11 pouces, qu'elle doit être orientée en mode portrait, et que les cartes doivent être centrées sur la page, à la fois horizontalement et verticalement. La ligne 5 définit la taille de chaque carte, en centimètres.

La ligne 6 permet à nanDECK d’interpréter automatiquement le `LIEN` comme une URL vers une feuille de calcul Google. L’identifiant `1lP2mFRcxEsJeDniVy8byPMkwRe7JfkI78OR7NDe9zkU` est ainsi compris comme devant remplacer le paramètre `SAMPLE_ID`, dans ce format d'URL&nbsp;: `https://docs.google.com/spreadsheets/d/SAMPLE_ID/edit?usp=sharing`. nanDECK le traduira en https://docs.google.com/spreadsheets/d/1lP2mFRcxEsJeDniVy8byPMkwRe7JfkI78OR7NDe9zkU/edit?usp=sharing.

La capacité de nanDECK à utiliser des ressources provenant d’un dossier externe permet de développer une version personnalisée de *Timeline* (ou d'une autre variante d'un jeu de cartes) sans que chacun ait à y travailler individuellement. Une classe entière peut ainsi rassembler des images et des événements dans un même dossier et un même tableur. L’inconvénient est que les &laquo;&nbsp;secrets&nbsp;&raquo; des cartes de chaque personne deviennent visibles, ce qui enlève l’effet de surprise lors des futures parties. C'est pourquoi cette leçon recommande que chaque personne crée son propre jeu avant de les réunir, afin de découvrir par le jeu ce que les autres ont conçu.

La ligne 7 décrit la bordure&nbsp;: rectangulaire, noire, d'une épaisseur de 0,25 cm, avec des pointillés pour faciliter la découpe.

La ligne 8 indique que, dans la mesure du possible, les images doivent être placées sur les cartes à la position 0,0, occuper 100 % de la largeur et 60 % de la hauteur de la carte, tout en conservant les proportions de l'image, et être imprimées en niveaux de gris.

La ligne 9 indique à nanDECK quelle police utiliser pour le texte suivant&nbsp;: ici, Arial 14 points en gras et noir, sur un fond transparent.

La ligne 10 indique à nanDECK d'imprimer l'année (`YEAR`) pour chaque ligne de la feuille Google Sheets dont le champ &laquo;&nbsp;année&nbsp;&raquo; est renseigné, en la positionnant horizontalement au centre, mais un peu en dessous de la moitié de la hauteur de la carte.

La ligne 11 modifie la police, passant de 14 points à 7,5 points (Arial), en noir mais sans gras. Elle définit ainsi le style utilisé à la ligne 12, qui imprime, pour les cartes concernées, l’évènement (`FACT`), centré, sous l’année (`YEAR`). La ligne 12 indique également à nanDECK d'ajuster le texte s'il dépasse les dimensions de la carte.

Les lignes 13 et 14 indiquent que la page imprimée comportera les six premières faces des cartes d'un côté et leurs six dos de l'autre, de manière à ce qu'ils soient correctement alignés en cas d'impression recto-verso.

Une fois le script saisi dans la fenêtre d'édition, validé et exécuté à l’aide du bouton *Build* pour créer le jeu de cartes, le résultat devrait ressembler à celui présenté dans cette [image **.pdf**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/nanDECK/Your-Timeline-Duplex-Printing-Result.pdf). 

## Impression professionnelle de cartes avec nanDECK  

Il est également possible de faire imprimer les cartes par des professionnel·les&nbsp;: le créateur de nanDECK a établi un partenariat avec Game Crafter, une société américaine d'impression à la demande, spécialisée dans la production de cartes et d’autres composants pour jeux de société. Dans l'interface de nanDECK se trouve un bouton permettant de téléverser les fichiers directement sur le site de Game Crafter, pour une impression à l’unité ou en petite série.

Les éditeurs refusent généralement d’imprimer des images qu’ils estiment protégées par le droit d'auteur, même si le jeu est destiné à un usage personnel ou éducatif plutôt que commercial. Bien que la version de *Timeline* proposée en exemple s’appuie principalement sur des sources du domaine public ou sur des collections dont les licences autorisent explicitement la réutilisation, de nombreuses images restent soumises au droit d'auteur. Il est donc fort probable qu’un éditeur commercial refuse d’imprimer ne serait-ce qu’un seul exemplaire de ce jeu.

Il existe cependant d’autres moyens de faire découvrir ce nouveau jeu au public !

## Pourquoi importer son jeu dans Tabletop Simulator ?

nanDECK s’intègre parfaitement à une autre plateforme appelée Tabletop Simulator. [Tabletop Simulator](https://perma.cc/BKE8-DRRN) est un "bac à sable" virtuel, dans lequel jusqu'à dix personnes peuvent manipuler et jouer avec des pièces de jeu numériques. Il est actuellement disponible sur [Steam](https://store.steampowered.com/app/286160/Tabletop_Simulator/) au prix de 19,50€.

Bien que Tabletop Simulator (TTS) ne soit pas la seule plateforme numérique permettant à des personnes de jouer ensemble à des jeux de cartes ou de société, elle est bien connue et largement utilisée par les personnes qui conçoivent des jeux pour faire tester les premiers prototypes de leurs créations. Il peut être difficile de réunir, dans son entourage immédiat, suffisamment de volontaires pour tester un jeu en cours de développement. TTS permet ainsi aux personnes qui conçoivent des jeux de faire tester leurs nouvelles créations à des joueurs et joueuses répartis dans le monde entier[^17]. TTS n'est pas seulement un lieu de rencontre pour des personnes partageant des centres d’intérêt parfois très spécifiques&nbsp;: c'est aussi une excellente solution pour celles et ceux qui ne peuvent pas jouer en personne en raison de problèmes de santé, de contraintes de temps ou de budget, ou encore pendant une pandémie[^18].

## Créer des cartes virtuelles pour Tabletop Simulator

*À noter&nbsp;: Depuis la version 1.29, nanDeck propose une fonctionnalité intégrée permettant d’exporter directement les cartes vers Tabletop Simulator. Cette fonctionnalité peut simplifier la procédure présentée dans cette leçon et éviter certaines étapes décrites ci-dessous. Pour connaître les autres nouveautés et modifications apportées par cette version, consultez la [liste complète des changements](https://nandeck.com/).*

Il est également possible d’importer les cartes dans TTS afin de transformer le jeu en une sorte de jeu vidéo, sans avoir à coder ses règles. Bien que TTS ne requiert pas de connaissances en programmation pour utiliser sa boîte à outils, son environnement n’est pas pour autant simple ou intuitif. Berserk Games, la société qui développe TTS, propose une série de sept [tutoriels vidéo sur YouTube](https://www.youtube.com/watch?v=6e8RFMtAVac&list=PLA16SF2eexlUtH2AM4V8VF9rDpekW2uYA) pour permettre aux personnes débutantes d’apprendre à créer des jeux et à y jouer dans cet environnement.

La partie suivante explique comment convertir le jeu  &laquo;&nbsp;Timeline Réunion&nbsp;&raquo; en format numérique pour TTS. Des instructions générales indiquent comment appliquer le même procédé aux éléments utilisés précédemment pour créer le jeu de démarrage de six cartes.

### Créer séparément les faces et les dos des cartes pour &laquo;&nbsp;Timeline Réunion&nbsp;&raquo;

Contrairement à nanDECK, qui génère chaque carte séparément, Tabletop Simulator exige le téléversement de deux fichiers image (un pour chaque côté des cartes) dans un format standardisé, afin de pouvoir les diviser en plusieurs cartes. Un jeu de cartes classique comporte généralement une illustration au dos de la carte (par exemple un motif en mosaïque), tandis que les informations et les symboles apparaissent sur la face  (par exemple le 4 de Trèfle). En d'autres termes, TTS a besoin d'un fichier image représentant l’ensemble des faces des cartes et d'un autre représentant l’ensemble de leurs dos.

Avant de pouvoir importer le jeu *Timeline* dans TTS, il est nécessaire de générer les cartes au format requis. Pour cela, la feuille de calcul initiale doit être divisée en deux. La première feuille de calcul servira à générer les faces des cartes&nbsp;; elle contiendra donc les informations nécessaires pour afficher les événements, les illustrations et les années. Elle ne contiendra plus les lignes pour lesquelles la colonne &laquo;&nbsp;année&nbsp;&raquo; est vide. La deuxième feuille de calcul sera identique à la première, mais sans la colonne &laquo;&nbsp;année&nbsp;&raquo;.

Une fois les deux feuilles de calcul créées, il est nécessaire d'apporter quelques modifications au script dans l’interface de nanDECK avant d’exécuter les commandes.

Tout d'abord, il faut modifier la commande `LINK` afin qu'elle pointe vers la feuille de calcul qui générera les faces des cartes appelée, dans cet exemple, `Reunion-Timeline_pour_Tabletop_Face.xlsx`.

```
LINK = "Reunion-Timeline_pour_Tabletop_Face.xlsx"
```

Puisqu’aucun document n’est désormais généré pour être imprimé puis plié, il est possible de supprimer les lignes suivantes du code&nbsp;:

```
DUPLEX = 1-59,60-118
PRINT = DUPLEX
```

TTS exige que les fichiers images correspondant à chaque face du jeu de cartes soient fournis dans un format standardisé&nbsp;: une page contenant dix cartes à l’horizontale et sept à la verticale. Cette standardisation est nécessaire pour que le programme puisse isoler chaque carte sous forme d'image individuelle. (Si votre jeu comporte plus de 70 cartes, vous devrez répéter cette opération plusieurs fois, en générant à chaque fois des lots de 70 cartes ou moins. Par exemple, si vous souhaitez générer les faces de 200 cartes, vous devrez créer et traiter trois feuilles de calcul&nbsp;: deux feuilles de 70 lignes chacune, et une feuille de 60 lignes).

Voici le script qui génère ce format standardisé&nbsp;:

```
RECTANGLE=70,0,0,100%,100%,#000000
```

nanDECK crée ensuite une image individuelle à l'aide de sa commande `DISPLAY`, après avoir généré le jeu de cartes.
```
DISPLAY="Reunion_Timeline_TTS_Recto.png"
```

Après avoir cliqué sur *Validate* puis *Build Deck*, nanDECK devrait générer l'image `Reunion_Timeline_TTS_Recto.png`, nommée ainsi dans cet exemple, dans le répertoire courant.

Vous devrez ensuite répéter ce processus pour générer les dos des cartes. Les seules modifications à apporter consistent à remplacer le lien `LINK` par `Reunion-Timeline_for_Tabletop_Verso.xlsx` et la commande `DISPLAY` par `Reunion_Timeline_TTS_Verso.png`.

### Créer séparément les faces et les dos des cartes pour votre jeu de démarrage

Dans le [kit de fichiers de démarrage](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/designing-a-timeline-tabletop-simulator.zip), vous trouverez un sous-dossier nommé `Tabletop-Simulator`, qui contient&nbsp;:


- [**PH_nandeck_Your_Timeline_TTS_Face.txt**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/Tabletop-Simulator/PH_nandeck_Your_Timeline_TTS_Face.txt)&nbsp;: le script à ouvrir dans nanDECK pour générer les faces des cartes
- [**PH_nandeck_Your_Timeline_TTS_Back.txt**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/Tabletop-Simulator/PH_nandeck_Your_Timeline_TTS_Back.txt)&nbsp;: le script à ouvrir dans nanDECK pour générer les dos des cartes
- [**Build-Your-Own-Timeline-TTS-Face.xlsx**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/Tabletop-Simulator/Build-Your-Own-Timeline-TTS-Face.xlsx)&nbsp;: la feuille de calcul utilisée par nanDECK pour générer les faces des cartes
- [**Build-Your-Own-Timeline-TTS-Back.xlsx**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/Tabletop-Simulator/Build-Your-Own-Timeline-TTS-Back.xlsx)&nbsp;: la feuille de calcul utilisée par nanDECK pour générer les dos des cartes
- [**Your_Timeline_TTS_Face.png**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/Tabletop-Simulator/Your_Timeline_TTS_Face.png)&nbsp;: l’image des faces des cartes produite par nanDECK à partir des éléments ci-dessus, à importer dans TTS
- [**Your_Timeline_TTS_Back.png**)](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/Tabletop-Simulator/Your_Timeline_TTS_Back.png)&nbsp;: l’image des dos des cartes produite par nanDECK à partir des éléments ci-dessus, à importer dans TTS

Si l'on examine le script [**PH_nandeck_Your_Timeline_TTS_Face.txt**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/Tabletop-Simulator/PH_nandeck_Your_Timeline_TTS_Face.txt), on constate qu'il ne demande plus à nanDECK de générer un document recto-verso destiné à l'impression. À  la place, il génère un fichier `.png` unique, nommé [**Your_Timeline_TTS_Face.png**](https://programminghistorian.org/assets/designing-a-timeline-tabletop-simulator/Tabletop-Simulator/Your_Timeline_TTS_Face.png).

```
1   ; This is a template to create your own mod inspired by the game Timeline by Frederic Henry
2   ; This template generates the face of a deck of cards from a Google Sheet and images that are hosted on Google Drive
3   ; This script generates a PDF for uploading into Tabletop Simulator
4   ;
5   PAGE=21,29.7,portrait,HV
6   CARDSIZE=4,6.5
7   LINK = 19abmOKGPc6dixxi38cc1wVDqmMBOYI-2J59qim3wQFw
8   BORDER = RECTANGLE, #000000, 0.25, MARKDOT
9   IMAGE="1-{(IMAGES)}",[IMAGES],0%,0%,100.299%,59.743%,0,PTG
10  FONT=Arial,14,BT,#000000
11  TEXT="1-{(YEAR)}",[YEAR],25%,60%,52%,9%
12  FONT=Arial,7.5,,#000000
13  TEXT="1-{(FACT)}",[FACT],4.5%,68.5%,91%,30%,CENTER,WORDWRAP
14  RECTANGLE=70,0,0,100%,100%,#000000
15  DISPLAY="Your_Timeline_TTS_Face.png",1,55,10
```

Vous êtes désormais prêt à utiliser Tabletop Simulator !

## Créez votre propre *Timeline* dans Tabletop Simulator

Lorsque vous ouvrez Tabletop Simulator pour la première fois, il vous demande si vous souhaitez rejoindre une partie existante ou en créer une nouvelle&nbsp;: choisissez `Create` (créer). Vous êtes ensuite invité à charger un jeu classique, un jeu sous licence numérique, un jeu du workshop Steam, ou à `Save and Load` (sauvegarder et charger) votre propre contenu local. Choisissez `Save and Load`, puis quittez cet écran.

Vous vous retrouvez maintenant face à une table vide. Dans le menu supérieur, sélectionnez **Objects** (objets), puis **Components** (éléments), puis **Cards** (cartes). Parmi les options proposées, choisissez **Custom Deck** (jeu de cartes personnalisé). Cela ajoutera un jeu de cartes vierge à votre table virtuelle, et vous aurez alors la possibilité d'importer vos fichiers générés avec nanDECK pour créer votre propre jeu de cartes personnalisé (si cette option n’apparaît pas, faites un clic droit sur le jeu de cartes vierge).

Dans ce menu, vous pouvez sélectionner le fichier correspondant aux faces du jeu depuis votre disque local. Veillez à cocher la case située à côté de l'option **Unique backs** (dos uniques). Laissez la largeur sur 10 et la hauteur sur 7, mais ajustez le curseur pour indiquer le nombre exact de cartes dans votre jeu. Une fois ces étapes terminées, cliquez sur le bouton *Import* et votre jeu sera prêt à être utilisé dans une partie virtuelle.

Vous pouvez désormais jouer à votre version de Timeline en ligne avec jusqu'à neuf autres personnes. De plus, si vous décidez de téléverser et de partager vos éléments de jeu via le [workshop de Tabletop Simulator sur Steam](https://perma.cc/X5SQ-C87S), vous pourrez ajouter votre jeu à une collection de plus de 25 000 jeux de cartes accessibles à une communauté de plus de 2 millions de personnes utilisant TTS[^19].

{% include figure.html filename="en-or-designing-a-timeline-tabletop-simulator-07.png" alt="Capture d’écran de l’interface du simulateur de jeu de table montrant la distribution des cartes. Les cartes du jeu semblent flotter au-dessus d’une table hexagonale."  caption="Figure 7. Distribution des cartes avec Tabletop Simulator. Bien que l’une des fonctionnalités les plus amusantes de Tabletop Simulator soit de préparer la table, distribuer les cartes est également très plaisant. Le jeu de cartes en anglais présenté ici [a été créé par Mita Williams](https://programminghistorian.org/en/lessons/designing-a-timeline-tabletop-simulator)." %}


## Conclusion

Nous pouvons conclure cette leçon avec un autre principe tiré du &laquo;&nbsp;Manifesto for a Ludic Century&nbsp;&raquo; d'Eric Zimmerman&nbsp;:


>**La technologie numérique a donné une nouvelle pertinence aux jeux.**
>
>Dans notre culture, le développement de l’informatique a accompagné la résurgence des jeux. Ce n'est pas un hasard. Les jeux comme les échecs, le go, ou le parcheesi ont un point commun avec les ordinateurs&nbsp;: ce sont des machines créées pour générer et emmagasiner des états numériques. Si on considère les choses ainsi, ce ne sont pas les ordinateurs qui ont créé les jeux, mais les jeux qui ont créé les ordinateurs.


Zimmerman n'est pas le seul à le penser. Les jeux de société ont déjà été décrits comme des &laquo;&nbsp;ordinateurs en papier&nbsp;&raquo;, car ils sont conçus par des humains et &laquo;&nbsp;mettent en œuvre des systèmes de règles et de procédures&nbsp;&raquo;[^20].

Cette leçon a pour but d’aider les étudiants et étudiantes en histoire ainsi que les personnes qui débutent dans la conception de jeux à créer leurs propres variantes du jeu *Timeline*, en choisissant peut-être un thème ou un aspect spécifique de l'histoire, puis à partager leur travail avec d'autres personnes. Ces jeux de cartes peuvent être combinés pour mêler, par exemple, l'histoire locale et l'histoire internationale. Grâce à ce processus, les joueurs et joueuses découvriront des moments de simultanéité et de chevauchements entre différents événements historiques, à la fois surprenants et fascinants (saviez-vous que l'université d'Oxford est plus ancienne que l'empire aztèque ?)

Cette expérience pourra encourager la création de variantes de jeux existants. Il serait ainsi possible de créer et d’ajouter ses propres cartes à des jeux comme &laquo;&nbsp;Trivial Pursuit&nbsp;&raquo;, &laquo;&nbsp;Magic&nbsp;: The Gathering&nbsp;&raquo; ou même &laquo;&nbsp;Uno&nbsp;&raquo;. Ce processus pourrait également mener à la création de jeux entièrement nouveaux.

## Notes de fin

[^1]: Daniel Rosenberg, &laquo;&nbsp;Mark Twain Memory-Builder&nbsp;&raquo; _Time OnLine_, 2013, https://timeonline.uoregon.edu/twain/pleasures.php.
[^2]: Alan Hodkinson et Christine Smith, &laquo;&nbsp;Chronology and the New National Curriculum for History: Is It Time to Refocus the Debate?&nbsp;&raquo; _Education 3-13_, vol. 46, n° 6 (2018):  700–711. Taylor and Francis+NEJM, https://doi.org/10.1080/03004279.2018.1483804.
[^3]: James M. Lang, _Small Teaching: Everyday Lessons from the Science of Learning_ (San Francisco&nbsp;: Jossey-Bass, 2016).
[^4]: Eric Zimmerman, _The Rules We Break: Lessons in Play, Thinking, and Design_ (New York&nbsp;: Princeton Architectural Press, 2022).
[^5]: Eric Zimmerman, &laquo;&nbsp;Manifesto for a Ludic Century&nbsp;&raquo;, dans _The Gameful World: Approaches, Issues, Applications_, sous la direction de Steffen P. Walz et Sebastian Deterding (Cambridge, Massachussets&nbsp;: The MIT Press, 2015, 19–22.
[^6]: Jeremiah McCall, &laquo;&nbsp;Teaching History With Digital Historical Games: An Introduction to the Field and Best Practices&nbsp;&raquo;. _Simulation & Gaming_ 47, n°4 (2016): 517–542, https://doi.org/10.1177/1046878116646693.
[^7]: Gabi Kirilloff,  &laquo;&nbsp;Interactive Fiction in the Humanities Classroom: How to Create Interactive Text Games Using Twine&nbsp;&raquo;, _Programming Historian_ 10 (2021), https://doi.org/10.46430/phen0095, 2021.
[^8]: &laquo;&nbsp;Timeline&nbsp;&raquo;, BoardGameGeek, consulté le 21 février 2024, https://boardgamegeek.com/boardgame/128664/timeline.
[^9]: David Leonhardt, &laquo;&nbsp;A New Times Quiz&nbsp;&raquo;, _The New York Times_, 6 août 2023, https://www.nytimes.com/2023/08/06/briefing/a-new-times-quiz.html
[^10]: Cass. 1re civ., 29 novembre 2005, n° 04-12.721, Légifrance.
[^11]: Richard Malena-Webber, &laquo;&nbsp;Timeline & Stag Hunt&nbsp;&raquo;, épisode 8, 2017, vidéo YouTube, https://www.youtube.com/watch?v=dZbkxMuBR_I.
[^12]: Zygomatic, &laquo;&nbsp;Games—Dobble&nbsp;&raquo;, consulté le 26 janvier 2024, https://www.dobblegame.com/en/games/.
[^13]: R. A. Jones, &laquo;&nbsp;LibGuides: Free Images from Libraries, Museums, and Archives&nbsp;&raquo;, consulté le 26 janvier 2024, https://libguides.lib.msu.edu/c.php?g=138076&p=7641602.
[^14]: Code de la propriété intellectuelle, article L. 122-5, Légifrance.
[^15]: _Ludology_, épisode 203, &laquo;&nbsp;Winging It&nbsp;&raquo;, consulté le 8 octobre 2022, podcast audio, https://ludology.libsyn.com/ludology-episode-203-winging-it. 
[^16]: Andrea &laquo;&nbsp;Nand&nbsp;&raquo; Nini, manuel du logiciel NanDECK, version 1.28.3, 7 août 2025, https://www.nandeck.com/download/204/.
[^17]: Charlie Hall, &laquo;&nbsp;Tabletop gaming in 2021 will be defined by these last 12 months of chaos&nbsp;&raquo;, _Polygon_, 8 janvier 2021, https://www.polygon.com/2021/1/8/22178462/board-games-rpgs-2021-magic-dungeons-dragons-pandemic-black-lives-matter.
[^18]: Brian Boyle, &laquo;&nbsp;How Board Gamers Embraced Tabletop Sims During Lockdown&nbsp;&raquo;, _Vice_, 29 mai 2020, https://www.vice.com/en/article/pkybxv/board-games-tabletop-simulator-tabletopia-quarantine.
[^19]: Berserk Games, &laquo;&nbsp;Developer & Publisher Information&nbsp;&raquo;, Tabletop Simulator, 2023, https://tabletopsimulator.com/contact/publishers.
[^20]: Jentery Sayers, &laquo;&nbsp;Paper Computers&nbsp;&raquo;, programme de séminaire, 2018, https://jntry.work/archive/syllabi/508v4/.










