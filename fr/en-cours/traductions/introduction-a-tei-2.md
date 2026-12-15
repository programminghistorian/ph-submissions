---
title: "Introduction à l'encodage des textes en TEI (partie 2"
slug: introduction-a-tei-2
original: introduccion-a-tei-2
layout: lesson
collection: lessons
date: 2021-07-27
translation_date: YYYY-MM-DD
authors:
- Nicolás Vaughan
reviewers:
- Rocío Méndez
- Iñaki Cano
editors:
- Jennifer Isasi
translator:
- Nataly Garzón Díaz
translation-editor:
- Forename Surname
translation-reviewer:
- Forename Surname
- Forename Surname
review-ticket: https://github.com/programminghistorian/ph-submissions/issues/721
difficulty: 2
activity: transforming
topics: [data-manipulation, website, text-encoding]
abstract: Cette leçon (la deuxième de deux parties) vous enseigne les rudiments de TEI-XML pour encoder des textes.
avatar_alt: Gravure montrant la coupe transversale de couches terrestres.
doi: XX.XXXXX/phen0000
previous: introduction-a-tei-1
series_total: 2 lessons
sequence: 2
---

{% include toc.html %}


<div class="alert alert-warning">
  <p><strong>Note de la traductrice :</strong></p>
 <p>
 Cette leçon est une adaptation en français de la deuxième partie de la leçon de Nicolás Vaughan sur l'encodage de textes en TEI. 
 </p>
 <p>
 Dans la leçon originale, l'auteur étudie deux exemples : une carte postale de Federico García Lorca et un manuscrit de Soledad Acosta de Samper. Pour cette version française, deux documents français ont été choisis : une carte postale de Frédéric Mistral à Camille Saint-Saëns, et un extrait du manuscrit des <em>Maîtres sonneurs</em> de George Sand.
 </p>
 <p>
 Cette leçon comporte la même démarche que celle de M. Vaughan : présentation des documents, encodage, explications, code complet, et transformation en HTML avec TEIGarage.
 </p>
 <p>
 Enfin, cette leçon est une première contribution à Programming Historian. Elle a été rédigée avec beaucoup de plaisir, et l'espoir est qu'elle soit utile au lecteur.
 </p>
</div>

## Introduction

Cette leçon est la deuxième partie de la leçon d'encodage des textes en langage de balisage [TEI (Text Encoding Initiative)](https://tei-c.org/). La [première](https://programminghistorian.org/fr/lecons/introduction-a-tei-1) consistait en une brève introduction au concept même d'encodage et son importance dans les Humanités numériques, ainsi qu'aux documents [XML](https://fr.wikipedia.org/wiki/Extensible_Markup_Language) et TEI.

Afin d'illustrer les possibilités offertes par la TEI, nous étudierons ici en détail deux exemples d'encodage de textes. 

Même si, en principe, ces deux leçons sont indépendantes l’une de l’autre, dans la mesure où elles peuvent être comprises séparément, il est recommandé de revoir [la première partie](https://programminghistorian.org/fr/lecons/introduction-a-tei-1) avant de passer aux exemples abordés dans celle-ci.


### Le logiciel que nous utiliserons

Comme dans la première partie, nous utiliserons l'éditeur de texte [Visual Studio Code](https://code.visualstudio.com/) (abrégé en VS Code) et l'extension (ou _plugin_) [Scholarly XML](https://marketplace.visualstudio.com/items?itemName=raffazizzi.sxml). Les détails de l'installation sont disponibles dans [la première partie](https://programminghistorian.org/fr/lecons/introduction-a-tei-1#le-logiciel-que-nous-utiliserons) de la leçon.

### La déclaration de la langue

En TEI, il est essentiel de déclarer la langue du contenu pour permettre aux outils de traitement linguistique, aux moteurs de recherche et aux lecteurs de mieux interpréter le texte. Dans le cas où un document est entièrement dans une langue, il suffit de le déclarer une fois sur la balise racine `<TEI>` avec l'attribut [@xml:lang](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/CH.html#CHSH). Ainsi, tous les éléments à l'intérieur héritent de cette langue automatiquement. Mais dans d'autres cas, on séparera les déclarations selon le besoin du projet d'encodage[^1].

## Premier exemple : une carte postale

Prenons [la carte postale](https://commons.wikimedia.org/wiki/File:Carte_postale_de_Fr%C3%A9d%C3%A9ric_Mistral_%C3%A0_Camille_Saint-Sa%C3%ABns_(manuscrit_autographe)_-_btv1b531998565_(1_of_4).jpg) suivante, de Frédéric Mistral :

{% include figure.html filename="fr-tr-introduction-a-tei-2-01.jpg" alt="Visual description of figure image" caption="Figure 1. Carte postale de Frédéric Mistral à Camille Saint-Saëns." %}

Les cartes postales ont deux faces : le recto, qui contient une image, et le verso, qui contient l'adresse du destinataire, le timbre et le corps du message.

En TEI, nous pourrions utiliser deux éléments [`<div>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-div.html) (« division ») pour chaque face. Ensuite, nous nous servirions de l’attribut [`@type`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-att.typed.html) (« type »)[^2] pour les distinguer avec respectivement les valeurs `recto` et `verso`, comme suit : 

```xml
<text>
  <body>
    <div type="recto">
      <!-- Ici, on encode les informations du recto de la carte postale. -->
    </div>
    <div type="verso">
      <!-- Et ici, on encode les informations du verso de la carte postale. -->
    </div>
  </body>
</text>
```

Pour ce premier exemple, nous nous concentrerons sur le verso. Le recto contient une image et nous ne pourrions pas l'encoder de manière adéquate pour l'instant. Nous pouvons donc identifier trois parties structurelles dans notre carte postale : 

- Le message
- L'adresse du destinataire
- Les timbres

Notre encodage ne doit pas être une représentation graphique du texte (c'est-à-dire qu'il ne doit pas imiter son aspect visuel), mais une représentation sémantique[^3].

Ainsi, nous utiliserons trois éléments `<div>` pour chaque partie de notre carte postale, sans tenir compte de leur position spatiale exacte.

Si leur position nous intéressait, nous pourrions utiliser les éléments TEI prévus pour encoder des [facsimilés numériques](https://tei-c.org/release/doc/tei-p5-doc/fr/html/PH.html#PHFAX), mais nous ne nous en occuperons pas pour l’instant. 

Nous pouvons donc commencer avec la structure suivante :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<TEI xmlns="http://www.tei-c.org/ns/1.0" xml:lang="fr">
  <teiHeader>
    <fileDesc>
      <titleStmt>
  <title>Carte postale de Frédéric Mistral à Camille Saint-Saëns</title>
  <author>Frédéric Mistral</author>
  <respStmt>
    <resp>Encodage TEI</resp>
    <persName>Yury Nataly GARZÓN DÍAZ</persName>
  </respStmt>
</titleStmt>
      <publicationStmt>
        <publisher>Yury Nataly GARZÓN DÍAZ</publisher>
        <date when="2026">2026</date>
<pubPlace>Mondeville, France</pubPlace>
        <availability>
          <p>Ce fichier d'encodage TEI peut être utilisé à des fins pédagogiques et non commerciales.</p>
        </availability>
      </publicationStmt>
      <sourceDesc>
        <biblStruct>
          <monogr>
            <author>Frédéric Mistral</author>
            <title>Carte postale de Frédéric Mistral à Camille Saint-Saëns</title>
            <imprint>
              <pubPlace>Maillane, France</pubPlace>
              <publisher>Ville de Dieppe</publisher>
<date when="1907">1907</date>
            </imprint>
          </monogr>
          <ref target="https://patrimoine.dieppe.fr/notices-gallica/item/16072-carte-postale-de-frederic-mistral-a-camille-saint-saens-manuscrit-autographe"/>
        <note type="rights">
<p>Mentions légales : Les documents de la bibliothèque numérique du réseau des bibliothèques-ludothèques de Dieppe sont des reproductions d’œuvres tombées dans le domaine public provenant des collections de la bibliothèque. Conformément à la loi n°78-753 du 17 juillet 1978 (version en vigueur au 16 juillet 2012 ) : La réutilisation non-commerciale est libre et gratuite dans le respect de la législation en vigueur et notamment du maintien de la mention de source : Réseau des bibliothèques-ludothèques de Dieppe.</p>
</note>
</biblStruct>
      </sourceDesc>
    </fileDesc>
  </teiHeader>
  <text>
    <body>
      <div type="message">
        <!-- Ici, on tapera le message de la carte postale. -->
      </div>
      <div type="adresse">
        <!-- Ici, on écrira l'adresse du destinataire. -->
      </div>
      <div type="timbres">
        <!-- Ici, on placera le texte correspondant aux timbres et aux cachets postaux. -->
      </div>
    </body>
  </text>
</TEI>
```

Le [`<teiHeader>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-teiHeader.html) de cet encodage contient les données de base de la carte postale [disponible sur le site du Fonds ancien et local de Dieppe](https://patrimoine.dieppe.fr/idurl/4/16072), ainsi que les métadonnées relatives à l’encodage.

Dans [`<text>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-text.html) (texte) nous avons inclus les trois éléments `<div>` correspondant aux parties que nous avons identifiées et auxquels nous avons adjoint l’attribut `@type` avec les valeurs `message`,`destinataire`, et `timbres`.

L'utilisation de cet attribut est facultative, il n'est donc pas nécessaire pour que l'encodage soit valide. Néanmoins, il permet de distinguer les différents types de `<div>` dans notre encodage. Il n’est utile de préciser le type de chacun comme nous l’avons fait que si nous comptons utiliser ces informations à des fins précises, par exemple, si nous souhaitons extraire seulement les informations relatives aux timbres.

Il est également courant d'utiliser l'attribut global [`@n`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-att.global.html#tei_att.n), qui sert à numéroter les éléments du même type, plutôt que l’attribut @type.

Par exemple : 

```xml
<text>
  <body>
    <div n="1">
      <!-- Ici, le texte du message. -->
    </div>
    <div n="2">
     <!-- Ici, le texte de l'adresse du destinataire. --> 
    </div>
    <div n="3">
       <!-- Et enfin, le texte correspondant aux timbres et aux cachets. -->
    </div>
    </body>
</text>
```

Cependant, dans le cas de notre carte postale, l’attribut `@type` nous convient.

### Notre premier `<div>` : le message

Premièrement, l'enfant direct du `<div>` est un élément de paragraphe [`<p>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-p.html). En effet, conformément aux [règles sémantiques de la TEI relatives aux éléments `<div>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-div.html), ceux-ci ne peuvent pas contenir directement du texte brut, mais doivent contenir d'autres éléments (par exemple `<p>`)[^5].

Deuxièmement, il est important de tenir compte des sauts de ligne de ce texte manuscrit. Pour cela, nous utiliserons l’élément auto-fermant [`<lb/>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-lb.html) (_line break_ ou saut à la ligne[^4]). Cet élément vide `<lb/>` se place au début de la ligne qu'il identifie, et non à la fin comme on pourrait s'y attendre. Ce type d'éléments — appelés « bornes » (_milestones_) — sert à indiquer des endroits précis dans le texte (ici, des sauts de ligne, mais aussi, par exemple, des sauts de page ou de colonne).

>[!NOTE]
>La date « 4 juin 1907 » écrite de la main de Mistral, en haut de la partie « Correspondance » de la carte sera encodée plus tard.

Ce message est écrit sur cinq lignes. Transcrivons-le d'abord fidèlement, en marquant chaque saut de ligne avec `<lb/>` :

```xml
<div type="message">
  <p>
    <lb n="1"/>mes félicitations et mes
    <lb n="2"/>très vifs remerciements
    <lb n="3"/>pour le discours superbe
    <lb n="4"/>et juste en l'honneur
    <lb n="5"/>de Gounod !
  </p>
</div>
```

Notons que nous n'avons corrigé ni l'orthographe ni la ponctuation du texte. Nous avons voulu restituer le texte tel qu'il apparaît sur la carte, sans intervention éditoriale : ce que l'on appelle une transcription diplomatique.

Cependant, nous pouvons aussi souhaiter apporter des modifications éditoriales au texte. Par exemple, ici, au début du message, Mistral a écrit « mes » avec une minuscule alors que, selon les règles orthographiques, on attendrait une majuscule. Avec la TEI, il est possible de présenter la forme originale et la forme régularisée.

Pour cela, nous utilisons deux éléments :

-   [`<orig>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-orig.html) (_original form_, « forme originale ») pour la forme telle qu'écrite par Mistral.
-   [`<reg>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-reg.html) (_regularization_, « régularisation ») pour la forme normalisée.

Ces deux éléments doivent être placés dans un élément [`<choice>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-choice.html), afin de les relier :

```xml
<choice>
  <orig>Mot original</orig>
  <reg>Mot regularisé</reg>
</choice>
```

Nous pouvons maintenant normaliser le premier mot du message :

```xml
<div type="message">
 <p>
	 <lb n="1"/>
		 <choice>
			 <orig>mes</orig>
			 <reg>Mes</reg>
		 </choice> félicitations et mes
 <lb n="2"/>très vifs remerciements
 <lb n="3"/>pour le discours superbe
 <lb n="4"/>et juste en l'honneur
 <lb n="5"/>de <persName>Gounod</persName> !
 </p>
</div>
```

Dans son message, Mistral mentionne un nom de personne « Gounod », qui fait référence au compositeur Charles Gounod (1818-1893). Ce nom peut être encodé avec l’élément [`<persName>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-persName.html) (_person name_, « nom de personne ») :

```xml
<div type="message">
  <p>
    <lb n="1"/>mes félicitations et mes
    <lb n="2"/>très vifs remerciements
    <lb n="3"/>pour le discours superbe
    <lb n="4"/>et juste en l'honneur
    <lb n="5"/>de <persName>Gounod</persName> !
  </p>
</div>
```

Nous aurions également pu utiliser l'élément [`<name>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-name.html) (« nom »), mais `<persName>` est plus précis d’un point de vue sémantique en indiquant explicitement qu'il s'agit d'un nom de personne, ce qui pourrait être utile si, par exemple, nous souhaitions extraire automatiquement tous les noms de personnes mentionnés dans un document.

Et voilà, le message est maintenant encodé. Cependant, les informations qui suivent ne correspondent pas exactement à la même valeur sémantique que le message que nous venons d'encoder. Il s'agit en effet d'une clôture composée par la signature de F. Mistral et le lieu d'origine du message.   

La TEI nous offre l'élément [`<signed>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-signed.html) (_signed_, « signé ») pour encoder les signatures.

Selon la documentation de la TEI, cet élément ne peut pas être un enfant de `<p>`, mais uniquement des éléments mentionnés ci-dessous. 

```
Contained by:

core: lg list
drama: castList epilogue performance prologue
figures: figure table
textstructure: back body closer div div1 div2 div3 div4 div5 div6 div7 front group opener postscript
```

Parmi ces éléments, on trouve [`<closer>`](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/ref-closer.html) (« formule finale ») qui sert à encoder des informations à la fin d'un message, comme notre cas. Nous allons donc utiliser  :

```xml
<closer>
   <signed>
            F. Mistral
   </signed>
</closer>
```

La signature « F. Mistral » comprend à la fois :

1.  Un nom de personne (« F. Mistral »)
2.  Une abréviation (« F. »)

Commençons par encoder le nom de personne avec `<persName>`, comme nous l'avons fait pour « Gounod ». :

```xml
    <closer>
          <signed>
            <persName>
              F. Mistral
</persName>
          </signed>
</closer>
 ```

Intéressons-nous maintenant à l'abréviation « F. ». Elle correspond au prénom « Frédéric ». La TEI nous offre deux éléments pour encoder ce type d'information :

-   [`<abbr>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-abbr.html) (_abbreviation_, « abréviation ») pour la forme abrégée.
-   [`<expan>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-expan.html) (_expansion_, « expansion ») pour la forme développée.

Comme pour `<orig>` et `<reg>` (utilisés dans le message), ces deux éléments doivent être placés dans un élément [`<choice>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-choice.html) qui les met en relation :

```xml
<choice>
  <abbr></abbr>
  <expan></expan>
</choice>
```

Nous pouvons donc encoder l'abréviation « F. » comme suit :

```xml
<closer>
    <signed>
	    <persName>
	      <choice>
	        <abbr>F.</abbr>
	        <expan>Frédéric</expan>
	      </choice>
      Mistral
	    </persName>
    </signed>
</closer>
```

La signature est ainsi codée : « F. » est reconnu comme une abréviation de « Frédéric », et « Mistral » complète le nom de personne.

Comme information additionnelle à la signature, le lieu a une fonction de clôture qui indique la localisation géographique depuis laquelle la carte postale est écrite : Frédéric Mistral écrit depuis Maillane, en Provence, où il a vécu et écrit une grande partie de son œuvre. 

La TEI nous offre l'élément [`<dateline>`](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/ref-dateline.html)(« mention de date »), qui contient une brève description des lieux, date, etc. concernant la production d’un texte et il se place aussi dans `<closer>`. De cette manière, nous pouvons inclure les deux informations manquantes de cette partie de la carte postale : le lieu et la date (que nous n'avions pas abordée au début de la leçon) grâce aux deux éléments suivants :

- [`<placeName>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-placeName.html) (_place name_, « nom de lieu »)
- [`<date>`](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/ref-date.html) (« date »)

Nous aurions également pu utiliser l'élément `<name>` (« nom »), mais `<placeName>` est plus précis d’un point de vue sémantique en indiquant explicitement qu'il s'agit d'un nom de lieu, ce qui pourrait être utile si nous souhaitions par la suite extraire automatiquement tous les lieux mentionnés dans la carte postale[^7].

Par rapport à l'encodage de la date, l'élément `<date>` possède un attribut @when qui permet d'enregistrer la forme normalisée de la date, au format `AAAA-MM-JJ`.  

```xml
<date when="1907-06-04">4 juin 1907</date>
```
Dans notre encodage, le texte affiché est « 4 juin 1907 », mais la machine comprend qu'il s'agit du 4 juin 1907. Cette distinction entre forme affichée (le contenu de l'élément) et forme normalisée (la valeur de @when) est essentielle. Elle permet de conserver la graphie originale du document en rendant la date exploitable pour le tri, la recherche ou l'analyse. Sans @when, la date resterait un simple texte que l'ordinateur ne pourrait pas interpréter.

L'encodage de notre premier `<div>` est donc composé par 
- le contenu du message structuré avec des lignes (`<lb>`) dans un paragraphe (`<p>`)
- et la clôture du message dans un `<closer>` qui contient une balise `<signed>` pour la signature et une balise `<dateline>`.

```xml
<div type="message">
      <p>
          <lb n="1"/><choice>
            <orig>mes</orig>
            <reg>Mes</reg>
          </choice> félicitations et mes
          <lb n="2"/>très vifs remerciements
          <lb n="3"/>pour le discours superbe
          <lb n="4"/>et juste en l'honneur
          <lb n="5"/>de <persName>Gounod</persName> !
        </p>
        <closer>
          <signed>
            <persName>
              <choice><abbr>F.</abbr><expan>Frédéric</expan></choice>
              Mistral
            </persName>
          </signed>
          <dateline>
            <placeName>Maillane (Provence)</placeName>
            <date when="1907-06-04">4 juin 1907</date>
          </dateline>
        </closer> 
      </div>
```

### Notre deuxième `<div>` : l'adresse du destinataire

Pour encoder une adresse, la TEI nous offre l'élément spécifique [`<address>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-address.html) (« adresse »), avec des éléments enfants comme [`<addrLine>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-addrLine.html) (_address line_, « ligne d'adresse ») pour chaque ligne d'adresse.

Conformément à la documentation de la TEI, `<address>` doit être intégré dans un élément [`<opener>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-opener.html) (« ouverture »), qui sert à encoder le début d'une lettre ou d'une carte postale.

Voici ce que cela donne :

```xml
<div type="destinataire">
	<opener>
	 <address>
		 <addrLine>Monsieur Saint-Saëns,</addrLine>
		 <addrLine>Membre de l'Institut,</addrLine>
		 <addrLine>Paris</addrLine>
	 </address>
	</opener>
</div>
```

Comme nous l'avons vu plus haut, nous pouvons encoder les éléments : le nom « Saint-Saëns », qui est un nom de personne avec `<persName>` et le nom « Paris », qui est un nom de lieu avec `<placeName>`.

```xml
<div type="destinataire">
 <opener>
 <address>
 <addrLine>Monsieur <persName>Saint-Saëns</persName>,</addrLine>
 <addrLine>Membre de l'Institut,</addrLine>
 <addrLine><placeName>Paris</placeName></addrLine>
<addrLine>17, Rue du Longchamp</addrLine>
 </address>
 </opener>
</div>
```

Prenons maintenant la 4ème ligne de cette adresse[^8], écrite complètement en rouge et ayant deux traits sous les mots « Rue » et « champ » (de « Longchamp »). Comment encoder cela ?

Pour encoder ces mises en valeur du texte, nous pouvons utiliser l’élément [`<hi>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-hi.html) (_highlight_, « mise en évidence ») avec l'attribut [`@rend`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-att.global.rendition.html) (_rendition_, « rendu ») pour préciser la nature de la mise en valeur. Ici, nous lui donnons deux valeurs `red` (« rouge »)  et `underline` (« souligné ») pour rendre compte de la couleur rouge et du soulignement de quelques lettres[^rend].

Nous encodons donc la ligne concernée ainsi :

```xml
<addrLine><hi rend="red">17, <hi rend="underline">Rue</hi> du Long<hi rend="underline">champ</hi></hi></addrLine>
```
Avec cet encodage, nous disons à la machine que la ligne complète est en rouge et quels sont les parties soulignées dans la même ligne. C'est pour cela que nous ajoutons deux éléments `<hi>`. Ainsi, notre deuxième `<div>` de l'adresse du destinataire complet est :

```xml
<div type="destinataire">
 <opener>
	 <address>
		 <addrLine>Monsieur <persName>Saint-Saëns</persName>,</addrLine>
		 <addrLine>Membre de l'Institut,</addrLine>
		 <addrLine><placeName>Paris</placeName></addrLine>
		 <addrLine><hi rend="red">17, <hi rend="underline">Rue</hi> du Long<hi rend="underline">champ</hi></hi></addrLine>
	 </address>
 </opener>
</div>
```

### Notre troisième `<div>` : les timbres et les cachets

Le dernier `<div>` de notre carte postale contient les timbres et les cachets postaux. Ici, les timbres et cachets sont dispersés un peu partout sur la carte postale et ne forment pas un ensemble ordonné. Cependant, nous les regroupons au sein d’un même élément [`<ab>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-ab.html) (_anonymous block_, « bloc anonyme »).

L'élément [`<stamp>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-stamp.html) (« cachet », « timbre ») permet d'encoder les marques apposées sur un document : timbres-poste, cachets de la poste, cachets administratifs, etc. Chaque marque est encodée dans un `<stamp>` distinct et nous les distinguerons à l'aide de l'attribut @n. Son utilisation est optionnelle, mais utile.

```xml
<div type="timbres">
  <ab>
    <stamp n="1">REPUBLIQUE FRANÇAISE 10c POSTES</stamp>
    <stamp n="2">MAILLANE B.-DU-RHÔNE</stamp>
<stamp n="3">ILLANE B. U-RHÔNE</stamp>
    <stamp n="4">MUSÉE DE DIEPPE</stamp>
    <stamp n="5">8/4</stamp>
  </ab>
</div>
```

Parmi ces cachets, deux proviennent de Maillane. Le premier, qui se trouve en bas de la carte postale, est bien lisible dans son intégralité. Mais le second est partiellement illisible car il manque une partie du cachet. Dans ce cas, on ne peut pas être sûr de ce qui est écrit.

Nous transcrivons uniquement ce que nous lisons réellement et pour signaler les lacunes dans notre `<stamp n="3">`, nous utilisons l'élément  [`<gap/>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-gap.html) (« lacune »), qui sert à indiquer une partie du texte qui n'est pas lisible ou qui n'a pas été transcrite. Comme cet élément n'a pas de contenu, on utilise sa forme auto-fermante[^9].

```xml
<stamp n="3"><gap/>ILLANE <gap/>U-RHÔNE</stamp>
```

La TEI nous offre les attributs pour documenter l'étendue de la perte et facilite l'interprétation ultérieure du document.

1. @unit pour préciser l'unité de mesure : chars pour des caractères et @quantity la quantité approximative de caractères. On peut affirmer qu'il manque 2 caractères au début du cachet, et 4 caractères au milieu, ainsi :

```xml
<stamp n="3"><gap unit="chars" quantity="2"/>ILLANE <gap unit="chars" quantity="4"/>U-RHÔNE</stamp>
```
  
2. @atLeast et @atMost permettent de donner une fourchette. Dans l'exemple suivant, nous disons qu'il manque au moins un caractère, et au plus, trois caractères :

```xml
<gap unit="chars" atLeast="1" atMost="3"/>
```
 
Cette précision n'est pas obligatoire, un simple `<gap/>` suffirait. Nous choisissons les attributs @unit et @quantity car nous avons une idée du contenu du cachet. L'encodage du dernier `<div>` est donc :

```xml
<div type="timbres">
  <ab>
    <stamp n="1">REPUBLIQUE FRANÇAISE 10c POSTES</stamp>
    <stamp n="2">MAILLANE B.-DU-RHÔNE</stamp>
<stamp n="3"><gap unit="chars" quantity="2"/>ILLANE <gap unit="chars" quantity="4"/>U-RHÔNE</stamp>
    <stamp n="4">MUSÉE DE DIEPPE</stamp>
    <stamp n="5">8/4</stamp>
  </ab>
</div>
```

Notons que nous avons conservé la casse originale des cachets et du timbre en majuscules, car elle fait partie de leur apparence graphique. Ce choix éditorial est assumé par la traductrice[^10].

### Code complet de notre document : la carte postale 

Le [code complet](https://github.com/programminghistorian/ph-submissions/tree/gh-pages/assets/introduction-a-tei-2/carte-postale.xml) du document TEI de la carte postale est le suivant :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<TEI xmlns="http://www.tei-c.org/ns/1.0" xml:lang="fr">
  <teiHeader>
    <fileDesc>
      <titleStmt>
        <title>Carte postale de Frédéric Mistral à Camille Saint-Saëns</title>
        <author>Frédéric Mistral</author>
        <respStmt>
          <resp>Encodage TEI</resp>
          <persName>Yury Nataly GARZÓN DÍAZ</persName>
        </respStmt>
      </titleStmt>
      <publicationStmt>
        <publisher>Yury Nataly GARZÓN DÍAZ</publisher>
        <date when="2026">2026</date>
        <pubPlace>Mondeville, France</pubPlace>
        <availability>
          <p>Ce fichier d'encodage TEI peut être utilisé à des fins pédagogiques et non commerciales.</p>
        </availability>
      </publicationStmt>
      <sourceDesc>
        <biblStruct>
          <monogr>
            <author>Frédéric Mistral</author>
            <title>Carte postale de Frédéric Mistral à Camille Saint-Saëns</title>
            <imprint>
              <pubPlace>Maillane, France</pubPlace>
              <publisher>Ville de Dieppe</publisher>
              <date when="1907">1907</date>
            </imprint>
          </monogr>
          <ref target="https://patrimoine.dieppe.fr/idurl/4/16072"/>
          <note type="rights">
            <p>Mentions légales : Les documents de la bibliothèque numérique du réseau des bibliothèques-ludothèques de Dieppe sont des reproductions d’œuvres tombées dans le domaine public provenant des collections de la bibliothèque. Conformément à la loi n°78-753 du 17 juillet 1978 (version en vigueur au 16 juillet 2012 ) : La réutilisation non-commerciale est libre et gratuite dans le respect de la législation en vigueur et notamment du maintien de la mention de source : Réseau des bibliothèques-ludothèques de Dieppe.</p>
          </note></biblStruct>
      </sourceDesc>
    </fileDesc>
  </teiHeader>
  <text>
    <body>
      <div type="message">
      <p>
          <lb n="1"/><choice>
            <orig>mes</orig>
            <reg>Mes</reg>
          </choice> félicitations et mes
          <lb n="2"/>très vifs remerciements
          <lb n="3"/>pour le discours superbe
          <lb n="4"/>et juste en l'honneur
          <lb n="5"/>de <persName>Gounod</persName> !
        </p>
        <closer>
          <signed>
            <persName>
              <choice><abbr>F.</abbr><expan>Frédéric</expan></choice>
              Mistral
            </persName>
          </signed>
          <dateline>
            <placeName>Maillane (Provence)</placeName>
            <date when="1907-06-04">4 juin 1907</date>
          </dateline>
        </closer> 
      </div>
      <div type="destinataire">
        <opener>
          <address>
            <addrLine>Monsieur <persName>Saint-Saëns</persName>,</addrLine>
            <addrLine>Membre de l'Institut,</addrLine>
            <addrLine><placeName>Paris</placeName></addrLine>
            <addrLine><hi rend="red">17, <hi rend="underline">Rue</hi> du Long<hi rend="underline">champ</hi></hi></addrLine>
          </address>
        </opener>
      </div>
      <div type="timbres">
        <ab>
          <stamp n="1">REPUBLIQUE FRANÇAISE 10c POSTES</stamp>
          <stamp n="2">MAILLANE B.-DU-RHÔNE</stamp>
          <stamp n="3"><gap unit="chars" quantity="2"/>ILLANE <gap unit="chars" quantity="4"/>U-RHÔNE</stamp>
          <stamp n="4">MUSÉE DE DIEPPE</stamp>
          <stamp n="5">8/4</stamp>
        </ab>
      </div>
    </body>
  </text>
</TEI>
```

Bien que VS Code nous indique que notre code est valide syntaxiquement en XML, nous pouvons vérifier qu'il est également valide sémantiquement en TEI à l'aide du [TBE Validation Service](https://teibyexample.org/tools/TBEvalidator.htm) :

{% include figure.html filename="fr-tr-introduction-a-tei-2-02.png" alt="Visual description of figure image" caption="Figure 2. Validation TEI de notre encodage de la carte postale sur *TBE Validation Service*. La couleur verte après *Validation Result* indique que notre validation est réussie. S'il y avait des erreurs, nous aurions un message en rouge." %}


## Le deuxième exemple : un manuscrit de George Sand

> **Note de la traductrice :**
>Pour ce deuxième exemple, nous étudierons un extrait du manuscrit des _Maîtres sonneurs_ de George Sand (1857). Dans la leçon originale en espagnol, l'auteur travaille sur un manuscrit de Soledad Acosta de Samper particulièrement riche : sur une même page, il y trouve des notes marginales, des corrections, des citations et plusieurs mains. 
>Nous avons choisi ici un manuscrit qui permet de retrouver la plupart de ces éléments. Certains aspects, propres au document d'Acosta de Samper, ne seront pas repris directement dans l'encodage de Sand. Nous les signalerons dans les notes de bas de page, où le lecteur trouvera des réflexions sur ces éléments.
>

Pour ce deuxième exemple, nous étudierons un extrait du manuscrit de _Les Maîtres sonneurs_, un roman de George Sand publié en 1857. Ce fragment est intéressant pour nos propos, car il comporte des corrections, des ratures et une citation, entre autres particularités textuelles.

L'image de la première page du manuscrit, où figurent le titre de l'œuvre et de la veillée, est la suivante :

{% include figure.html filename="fr-tr-introduction-a-tei-2-03.png" alt="Visual description of figure image" caption="Figure 3. Première page du manuscrit des Maîtres sonneurs de la seizième veillée où nous pouvons observer le titre de l’œuvre, la mention du second volume et le titre présentant la seizième veillée." %}

Nous travaillerons sur un extrait de la 16<sup>e</sup> veillée, correspondant à la page 6 du manuscrit. Voici l'image de cette page :

{% include figure.html filename="fr-tr-introduction-a-tei-2-04.png" alt="Visual description of figure image" caption="Figure 4. Page six du manuscrit des Maîtres sonneurs (seizième veillée)." %}

### Le `<teiHeader>`

Comme nous n'encodons qu'une seule page pour cet exercice, nous l'avons indiquée explicitement dans les métadonnées de notre document. Si nous voulions encoder l'intégralité du texte des _Maîtres sonneurs_, il ne serait pas nécessaire de préciser cette information. Par ailleurs, étant donné que notre texte est un manuscrit dont nous connaissons le lieu et la date de rédaction (Paris, 1857), nous les indiquons dans le `<sourceDesc>`. Dans notre cas, le  `<teiHeader>` de ce document sera le suivant : 

```xml
<teiHeader>
 <fileDesc>
 <titleStmt>
 <title>Les Maîtres sonneurs, 16e veillée, page 6 du manuscrit</title>
 <author>George Sand</author>
 </titleStmt>
 <publicationStmt>
        <publisher>Y. Nataly Garzón Díaz</publisher>
        <date when="2026">2026</date>
<pubPlace>Mondeville, France</pubPlace>
        <availability>
          <p>Ce fichier d'encodage TEI peut être utilisé à des fins pédagogiques et non commerciales.</p>
        </availability>
      </publicationStmt>
 <sourceDesc>
 <biblStruct>
 <monogr>
 <author>George Sand</author>
 <title>Les Maîtres sonneurs</title>
 <imprint>
 <pubPlace>Paris</pubPlace>
 <date when="1857">1857</date>
 </imprint>
 </monogr>
 <ref target="https://gallica.bnf.fr/ark:/12148/btv1b525107009/f23.item.r=george%20sand%20les%20maitres%20sonneurs"/>
 <note>Conditions d'utilisation : Cette œuvre est tombée dans le domaine public et provient des collections de la BnF. Ces contenus sont considérés, en vertu du code des relations entre le public et l’administration, comme étant des informations publiques et leur réutilisation s'inscrit dans le cadre des dispositions prévues aux articles L. 321-1 à L. 327-1 de ce code.</note>
</biblStruct>
 </sourceDesc>
 </fileDesc>
</teiHeader>
```

### Le `<text>`

L'élément [`<text>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-text.html) contient tout le texte du document. Il est composé d'un élément [`<body>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-body.html) (corps), qui contient le corps principal du texte.

Avant d’encoder le dialogue lui-même, nous plaçons le texte de la page dans un élément [`<div>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-div.html) (« division »), lui-même placé dans le [`<body>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-body.html), comme nous l'avons fait pour la carte postale de l'exemple précédent. Nous lui associons deux attributs : 

1. Le premier, `@type`, prend la valeur `veillee`, pour indiquer qu'il s'agit d'une veillée du roman.
2. Le second, `@n`, prend la valeur `16`, pour indiquer qu'il s'agit de la 16<sup>e</sup> veillée. Cela nous permet de situer le passage dans l'œuvre.

```xml
<text>
 <body>
 <div type="veillee" n="16">
 <p>
 ...
 </p>
 </div>
 </body>
</text>
```

À première vue, nous pouvons distinguer plusieurs phénomènes sémantiques intéressants dans notre page, illustrés avec des couleurs sur l'image suivante :

{% include figure.html filename="fr-tr-introduction-a-tei-2-05.png" alt="Visual description of figure image" caption="Figure 5. Page six du manuscrit des Maîtres sonneurs, avec les différents phénomènes sémantiques à aborder lors de la leçon, signalés par des couleurs." %}


Les phénomènes identifiés sont les suivants :

1. Le numéro de page (cercle bleu turquoise)
2. Le texte principal (encadré vert clair)
3. Une citation (encadré marron)
4. Des ratures avec mot visible (encadré jaune)
5. Des ratures illisibles (encadré rouge)
6. Des substitutions (encadré noir)
7. Des graphies anciennes (encadré orange)
8. Un mot illisible (encadré pourpre)


Maintenant, nous verrons comment encoder chacun de ces phénomènes.

#### 1. La pagination (bleu turquoise)

Dans le manuscrit de George Sand, il y a une seule forme de pagination. Nous trouvons le numéro tapé à la machine à écrire à droite, en haut de la page. Ce numéro ne fait pas partie du texte manuscrit. Probablement, il a été ajouté ultérieurement, par une personne autre que l'auteure (un archiviste ou un bibliothécaire, par exemple).

En TEI, l'élément `<pb/>` (*page break*, saut de page) permet de marquer le passage d'une page à une autre. Cet élément, placé au début de la nouvelle page, c'est une borne (*milestone*), comme `<lb/>` (déjà mentionné dans notre exercice de la carte postale).

La première, c'est la manière la plus simple et la plus courante d'encoder une pagination et consiste à utiliser `<pb/>` avec l'attribut `@n`. Dans ce cas, `<pb/>` marque le début de la page et `@n` précise son numéro. Cela donnerait :

```xml
<pb n="6"/>
```

La deuxième manière nous permet de montrer le fait que cette pagination n’ait pas été écrite par George Sand mais qu'elle vienne d’un archiviste. Nous pourrions utiliser l’élément [`<ab>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-ab.html) (« bloc anonyme ») avec l'attribut `@hand` (main). La TEI (Text Encoding Initiative) propose en effet [plusieurs façons](https://tei-c.org/release/doc/tei-p5-doc/fr/html/PH.html#PHDH) d’indiquer l’identité des personnes qui ont rédigé un document. En critique textuelle, on parle de « mains » lorsqu’il s’agit d’un texte manuscrit. L'attribut `@hand` peut-être utilisé dans de nombreux éléments TEI pour préciser cette responsabilité.

Pour l'utiliser, il faut d'abord définir à qui chaque « main » fait référence, dans un endroit du document prévu à cet effet. On peut utiliser pour cela l'élément [`<standOff>`](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/ref-standOff.html) (_stand-off_, « à l'écart »), qui contient les informations qui ne font pas partie du texte lui-même mais qui sont nécessaires à son interprétation, comme la liste des personnes ayant contribué au document. Voici où il se situe et comment il se compose dans le schéma d'encodage :

```xml
<TEI xmlns="http://www.tei-c.org/ns/1.0">
  <teiHeader>
    <!-- Métadonnées : informations sur le document, l'œuvre, la source, etc. -->
  </teiHeader>

  <standOff>
    <!-- Liste des personnes (mains) définies pour le document -->
    <listPerson>
      <person xml:id="GS">
        <persName>George Sand</persName>
      </person>
      <person xml:id="LA">
        <name>L'archiviste</name>
      </person>
    </listPerson>
  </standOff>

  <text>
    <body>
      <div type="veillee" n="16">
<!-- Contenu du document  -->
</body>
  </text>
</TEI>
```

Comme nous pouvons observer, l'élément `<standOff>` se place entre le `<teiHeader>` et le `<text>`, et il est composé d'une liste de personnes ([`<listPerson>`](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/ref-listPerson.html)).

Cette liste permet de définir deux références auxquelles est attribué un identifiant unique avec l’attribut @xml:id ayant pour valeurs les initiales de chacun : 

1. La première est George Sand. Ici, il s'agit d'un nom de personne, nous l'encodons avec `<persName>`.
2. La seconde est l'archiviste. Comme il ne s’agit pas d’une personne identifiée par un nom propre, nous l’encodons donc avec `<name>`.

À noter que si nous souhaitions inclure des informations supplémentaires à leur sujet (années de naissance et de décès, profession, localisation géographique, etc.), nous pourrions le faire avec d’autres éléments[^11].

Une fois ces définitions établies, on peut y faire référence ailleurs dans le document en utilisant leur valeur dans l'attribut, avec le signe `#` qui renvoie à un identifiant déjà défini. On écrira ainsi `@hand="#GS"` ou `@hand="#LA"`. Cette seconde manière nous permet de distinguer précisément qui a écrit quoi[^12].

Pour cet exercice, nous utiliserons donc `<ab>` (bloc anonyme) plutôt que `<pb/>` car `<ab>` peut contenir du texte (ici le numéro « 6 ») et porter l'attribut @hand, ce qui permet d'attribuer explicitement ce numéro à l'archiviste, alors que <pb/> est un élément vide qui ne peut pas contenir de contenu textuel. Pour le numéro de page ajouté par l'archiviste, nous encodons :

 ```xml
<ab hand="#LA">6</ab>
```

Dans la partie suivante, nous pourrons utiliser ce que nous venons d'apprendre pour indiquer la main de George Sand dans le texte principal.

#### 2. Le texte principal (vert clair)

Le texte principal est constitué de l'ensemble des 28 lignes de la page 6 du manuscrit. Il forme une unité structurelle, encadrée en vert clair sur l'image de la présentation du document. Cette écriture est celle de George Sand donc nous utiliserons l'attribut @hand avec la valeur #GS qui pointe vers l'identifiant déjà défini dans notre `<standOff>`. 

Ensuite, nous continuons avec l'encodage des éléments que nous connaissons déjà : 
- [`<p>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-p.html) (« paragraphe »),
- [`<lb/>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-lb.html) (« saut de ligne »). Chaque ligne est numérotée avec l'attribut `@n`.

```xml
<text>
 <body>
 <div type="veillee" n="16" @hand="#GS">
<p>
  <lb n="1"/>—non, répondit <persName>Huriel</persName>, avec une grande assurance
  <lb n="2"/>à moins que Joseph ne soit mort si bien guéri
  <lb n="3"/>de son amour et de sa maladie qu'il puisse
  <lb n="4"/>renoncer à elle. J'aime <persName>Joseph</persName> autant que vous
  <lb n="5"/>l'aimez, mes bons enfans ; et d'ailleurs, il m'a fait
  <lb n="6"/>ses confidences, il m'a pris pour son conseil et
  <lb n="7"/>son soutien, je ne le veux pas tromper, ni
  <lb n="8"/>le contrecarrer.
  <lb n="9"/>—mais <persName>Brulette</persName> ne veut pas de lui pour amant
  <lb n="10"/>et mari, et peutêtre vaudrait-il mieux qu'il
  <lb n="11"/>le sut le plus tot possible. Je me chargerais
  <lb n="12"/>bien de le raisonner, si personne n'osai, et il
  <lb n="13"/>y a chez vous une personne qui pourrait rendre
  <lb n="14"/><persName>Joseph</persName> heureux, tandis qu'il ne le sera point par
  <lb n="15"/><persName>Brulette</persName>. Il aura beau attendre, plus il se flattera,
  <lb n="16"/>plus le coup lui paraîtra dur à porter : au lieu
  <lb n="17"/>que, s'il ouvrait les yeux sur la véritable attache
  <lb n="18"/>qu'il peut trouver ailleurs....
  <lb n="19"/>—Laissons cela, répondit <persName>Huriel</persName> en fronçant un peu
  <lb n="20"/>le sourcil, ce qui lui fit faire la grimace d'un homme
  <lb n="21"/>qui souffre d'un grand trou à la tête, comme il
  <lb n="22"/>l'avait justement tout frais sous son mouchoir
  <lb n="23"/>rouge : toutes choses sont en la main de Dieu ;
  <lb n="24"/>et, dans notre famille, personne n'est
  <lb n="25"/>pressé de faire son
  <lb n="26"/>bonheur aux dépens de celui des autres. Il faut, quant
  <lb n="27"/>à moi, que je parte, car je répondrais trop mal
  <lb n="28"/>aux gens qui me demanderaient où a passé <persName>Malzac</persName>
</p>
</div>
</body>
</text>
```

Plusieurs points méritent d'être soulignés concernant cette première version.

Premièrement, nous avons encodé le texte ligne par ligne avec [`<lb/>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-lb.html) et l'attribut `@n`, comme nous l'avons fait pour la carte postale. Cela permet de conserver la structure matérielle du manuscrit, et de retrouver chaque ligne dans la transcription.

Deuxièmement, nous avons encodé les noms « Huriel », « Joseph », « Brulette » et « Malzac » avec l'élément [`<persName>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-persName.html) (_person name_, nom de personne), afin d'identifier les noms de personnes dans le texte.

Enfin, si un mot est coupé en fin de ligne — ce qui n'est pas le cas dans notre page d'exemple, mais se produit sur d'autres pages de ce manuscrit —, on utilise l'attribut [`@break`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-att.global.html#tei_att.break) avec la valeur `no` pour indiquer que le mot continue sur la ligne suivante[^13]. Pour illustrer ceci, nous pouvons nous référér à la première page de la veillée seizième [disponible sur Gallica](https://gallica.bnf.fr/ark:/12148/btv1b525107009/f13.item) et et que nous pouvons voir dans l'image suivante.

{% include figure.html filename="fr-tr-introduction-a-tei-2-14.png" alt="Visual description of figure image" caption="Figure 14. Extrait de la première page du manuscrit des Maîtres sonneurs (seizième veillée) uniquement utilisée comme exemple de l'élément line break égal no." %}

Cet extrait est composé de cinq lignes, donc cinq éléments `<lb>`. Cependant, si nous regardons les mots en fin de ligne, nous remarquons que le mot « quelque » est divisé entre la quatrième et la cinquième ligne. Nous devons donc utiliser `<lb break="no"/>` pour l'indiquer à la machine.

```xml
<lb n="1"/>Huriel se signa en soupirant ; je fis comme lui, 
<lb n="2"/>et, nous détournant de ce mauvais arbre, nous 
<lb n="3"/>passâmes notre chemin.
<lb n="4"/>J'aurais voulu lui dire, comme le carme, quel
<lb n="5" break="no"/>que bonne parole pour le tranquilliser, car
```

Dans cet encodage, `<lb break="no"/>` de la cinquième ligne indique le saut de ligne qui ne marque pas une fin de mot car le mot « quelque » continue sur la ligne suivante. Sans cet attribut, le processeur XML comprendrait que « quel » et « que » sont deux mots distincts.


#### 3. Les ratures avec mot visible (jaune)

Aux lignes 2 et 8, nous trouvons des ratures sous lesquelles un mot reste visible. Ces ratures sont encadrées en jaune sur l'image.

La TEI nous offre l'élément [`<del>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-del.html) (deletion, suppression) pour encoder un passage qui a été supprimé. Cet élément peut contenir du texte, ou d'autres éléments.

Lorsque le mot raturé est difficile à lire, on peut l'encoder avec l'élément [`<unclear>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-unclear.html), qui signale des difficultés pour transcrire avec certitude ce qui apparaît dans la source.

À la ligne 2, le mot raturé est « mort », alors notre encodage serait :

```xml
<del><unclear>mort</unclear></del>
```

À la ligne 8, le mot raturé est « le » :

```xml
<del><unclear>le</unclear></del>
```

Ces deux ratures s'intègrent dans le texte principal de la manière suivante :

```xml

<lb n="2"/>à moins que Joseph ne soit <del><unclear>mort</unclear></del> si bien guéri
...
<lb n="8"/><del><unclear>le</unclear></del> contrecarrer.
```

Nous verrons dans la partie suivante comment encoder les ratures dont le contenu est complètement illisible.

#### 4. Les ratures illisibles (rouge)

Aux lignes 24 et 25, nous trouvons une rature dont le contenu est impossible à déchiffrer. Cette rature commence au milieu de la ligne 24 et se termine au milieu de la ligne 25. Elle est encadrée en rouge sur l'image du manuscrit.

La TEI nous offre l'élément [`<gap/>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-gap.html) (« lacune ») que nous avons utilisé dans l'exercice de la carte postale. Il sert à signaler qu'un passage du texte n'est pas lisible, ou n'a pas été transcrit. Cet élément n'a pas de contenu : on utilise donc sa forme auto-fermante. Il peut être imbriqué dans [`<del>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-del.html) (_deletion_, « suppression ») pour indiquer qu'il s'agit d'un passage supprimé.

Nous pourrions également ajouter l'attribut [`@reason`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-att.global.html#tei_att.reason) (« raison ») est optionnel, mais il permet de documenter la raison de la lacune. Ici, il indique que la lacune est due à une rature illisible :

```xml
<del><gap reason="rature illisible"/></del>
```

Comme la rature s'étend sur deux lignes, nous utilisons un seul `<del>` qui englobe les deux fragments, avec le `<lb n="25"/>` à l'intérieur. 

Dans l'exercice de la carte postale, nous avions déjà utilisé les attributs @unit et @quantity, mais avec des caractères (unit="chars") pour le cachet de Maillane. Ici, ils nous aideront à préciser que la rature couvre deux lignes avec la valeur « lignes » (unit="lines"), comme suit :

```xml
<lb n="24"/>et, dans notre famille, personne n'est <del><gap reason="rature illisible" unit="lines" quantity="2"/>
<lb n="25"/></del> pressé de faire son
```

#### 5. Les substitutions (noir)

À la ligne 12, Georges Sand a modifié le texte de deux manières différentes. Ces modifications sont encadrées en noir sur l'image.

**Premier cas : une substitution**

Georges Sand a raturé « personne » et a ajouté « les autres » au-dessus. C'est une substitution.

La TEI nous offre trois éléments pour encoder une substitution :

-   [`<del>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-del.html) (deletion, suppression), pour le texte supprimé.
-   [`<add>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-add.html) (addition, ajout), pour le texte ajouté.
-   [`<subst>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-subst.html) (substitution), qui relie les deux parties.
    
Ces trois éléments s'imbriquent de la manière suivante :

```xml
<subst>
 <del>texte supprimé</del>
 <add>texte ajouté</add>
</subst>
```
On peut préciser l'emplacement de l'ajout avec l'attribut [`@place`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-att.global.place.html). Ici, « les autres » est écrit au-dessus de la rature, donc on utilise `@place="au-dessus"`.[^14]

Cela donne donc :

```xml
si <subst><del>personne</del><add place="au-dessus">les autres</add></subst>
```

**Second cas : un ajout**

George Sand n'a pas raturé « n'osai ». Elle a ajouté « ent » à la fin du mot, qui devient ainsi « n'osaient ». Elle a également repassé le verbe à l'encre d'une autre couleur, mais le mot d'origine reste lisible.

C'est un ajout, encodé avec l'élément [`<add>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-add.html) seul :

```xml
n'osai<add>ent</add>
```

La ligne 12 complète donne donc :

```xml
<lb n="12"/>bien de le raisonner, si <subst><del>personne</del><add>les autres</add></subst> n'osai<add>ent</add>, et il
```

#### 6. Les graphies anciennes (orange)

Aux lignes 5, 10 et 11, nous trouvons des graphies anciennes telles que « enfans », « peutêtre », « sut », « tot ». Il y aurait deux possibilités d'encoder ces formes. 

La première consisterait à utiliser les éléments 
- [`<sic>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-sic.html) (ainsi, en latin) pour indiquer la version originale,
- [`<corr>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-corr.html) (correction) pour la correction.

Ces deux éléments doivent être placés à l'intérieur d'un élément pour que le processeur XML comprenne qu'ils forment une unité. Cela donnerait :

```xml
<choice><sic>enfans</sic><corr>enfants</corr></choice>
```

La deuxième consiste à utiliser les éléments 
- [`<orig>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-orig.html) (forme originale),
- [`<reg>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-reg.html) (forme régularisée), que nous avons déjà vus dans l'exemple de la carte postale :

```xml
<choice><orig>enfans</orig><reg>enfants</reg></choice>
```

Le choix entre les deux paires d'éléments est une décision éditoriale :
`<sic>` et `<corr>` signalent une erreur ou une graphie que l'on corrige, alors que `<orig>` et `<reg>` signalent une variation orthographique que l'on normalise. 

Nous devons donc nous demander ce que nous voulons montrer. 
- le fait que l'écriture manuscrite de Sand comporte des erreurs selon les règles d'écriture actuelles, et que nous en apportons les corrections ?
- le fait que ces mots appartiennent à une écriture correspondant à une autre époque, et que nous voudrions faciliter leur compréhension dans le monde actuel ?

Por notre part, nous avons choisi `<orig>` et `<reg>`, parce que ces formes étaient en usage à l'époque de George Sand : « enfans », « peutêtre », « sut » et « tot » n'étaient pas des erreurs, mais des variantes orthographiques.

Nous encodons donc les quatre formes comme suit :

```xml
<choice><orig>enfans</orig><reg>enfants</reg></choice>
<choice><orig>peutêtre</orig><reg>peut-être</reg></choice>
<choice><orig>sut</orig><reg>sût</reg></choice>
<choice><orig>tot</orig><reg>tôt</reg></choice>
```

Cela donne, aux lignes 5, 10 et 11 :

```xml
<lb n="5"/>l'aimez, mes bons <choice><orig>enfans</orig><reg>enfants</reg></choice> ; et d'ailleurs, il m'a fait
<lb n="10"/>et mari, et <choice><orig>peutêtre</orig><reg>peut-être</reg></choice> vaudrait-il mieux qu'il
<lb n="11"/>le <choice><orig>sut</orig><reg>sût</reg></choice> le plus <choice><orig>tot</orig><reg>tôt</reg></choice> possible. Je me chargerais
```

#### 7. Le mot illisible (pourpre)

À la ligne 15, un mot est difficile à identifier. Il est encadré en pourpre sur l'image.

La TEI nous offre l'élément [`<unclear>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-unclear.html) pour signaler un passage dont la lecture est incertaine. Nous l'avons déjà utilisé au sein d'un élément `<del>` pour les ratures avec mot visible, et nous allons l'utiliser ici seul pour un mot qui n'est pas raturé mais qui est difficile à déchiffrer.

Nous devinons grâce au texte qui suit qu'il doit s'agir du mot « Il ». Nous encodons donc comme suit la ligne 15 :

```xml
<lb n="15"/>Brulette. <unclear>Il</unclear> aura beau attendre, plus il se flattera,
```

L'élément `<unclear>` peut prendre un attribut [`@cert`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-att.global.responsibility.html) (certainty, certitude) avec les valeurs `low`, `mid` ou `high` pour indiquer le degré de certitude de la l'interprétation. Cet attribut est optionnel et nous ne l'utilisons pas ici, car nous ne cherchons pas à quantifier notre incertitude.

#### 8. La citation (marron)

À la ligne 23, Huriel prononce une phrase qui est une citation biblique : « toutes choses sont en la main de Dieu ». Cette phrase est encadrée en marron sur l'image.

La TEI nous offre l'élément [`<quote>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-quote.html) (_quotation_, « citation ») pour encoder une citation, c'est-à-dire un passage de texte attribué à quelqu'un d'autre que l'auteur du document.

```xml
<quote>toutes choses sont en la main de Dieu</quote>
```

La TEI propose aussi l'élément [`<q>`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-q.html) (_quoted_), qui sert à encoder une citation en ligne (intégrée dans le fil du texte), contrairement à `<quote>` qui est généralement utilisé pour une citation en bloc. Dans notre cas, la citation est prononcée dans le dialogue, donc `<q>` serait également approprié. Cependant, nous analyserons le fonctionnement de `<quote>` car il permet d'associer la citation à sa source avec les éléments `<cit>` et `<bibl>`, ce qui enrichit notre documentation de l'encodage.

La balise [`<cit>`](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/ref-cit.html) (_cited quotation_, « citation ») regroupe la citation elle-même (`<quote>`) et sa référence bibliographique ([`<bibl>`](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/ref-bibl.html)). Par exemple :

```xml
<cit>
  <quote>toutes choses sont en la main de Dieu</quote>
  <bibl>Citation biblique</bibl>
</cit>
```

Si la source de la citation se trouvait directement dans le manuscrit, par exemple en note de bas de page, nous pourrions l'encoder avec un élément [`<note>`](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/ref-note.html) (« note »). Avec l'attribut @place, nous pourrions préciser où se trouve cette note dans le manuscrit à l'aide des valeurs `foot` et `bottom` si elle était en bas de page. L'attribut @type permet quant à lui d'indiquer qu'il s'agit d'une note de type bibliographique. Voici l'exemple hypothétique :

```xml
<quote>toutes choses sont en la main de Dieu</quote><note place="foot" type="ref-bibliographique">Citation biblique</note>
```

Cependant, dans le manuscrit de George Sand, il n'y a aucune source indiquée. C'est pourquoi, nous restons simplement avec `<quote>` qui suffit largement pour encoder notre citation.


Voici donc l'encodage de la ligne 23 :

```xml
<lb n="23"/>rouge : <quote>toutes choses sont en la main de Dieu</quote> ;
```

☺ Nous avons fait le tour de tous les phénomènes énoncés !

### Code complet du document

Voici [le code complet](https://github.com/programminghistorian/ph-submissions/tree/gh-pages/assets/introduction-a-tei-2/maitres-sonneurs.xml) en XML-TEI de la page 6 du manuscrit des _Maîtres sonneurs_ de George Sand :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<TEI xmlns="http://www.tei-c.org/ns/1.0">
    <teiHeader>
        <fileDesc>
            <titleStmt>
                <title>Les Maîtres sonneurs, 16e veillée, page 6 du manuscrit</title>
                <author>George Sand</author>
            </titleStmt>
            <publicationStmt>
                <publisher>Yury Nataly GARZÓN DÍAZ</publisher>
                <date when="2026">2026</date>
                <pubPlace>Mondeville, France</pubPlace>
                <availability>
                    <p>Ce fichier d'encodage TEI peut être utilisé à des fins pédagogiques et non commerciales.</p>
                </availability>
            </publicationStmt>
            <sourceDesc>
                <biblStruct>
                    <monogr>
                        <author>George Sand</author>
                        <title>Les Maîtres sonneurs</title>
                        <imprint>
                            <pubPlace>Paris</pubPlace>
                            <date when="1857">1857</date>
                        </imprint>
                    </monogr>
                    <ref target="https://gallica.bnf.fr/ark:/12148/btv1b525107009/f23.item.r=george%20sand%20les%20maitres%20sonneurs"/>
                        <note>Conditions d'utilisation : Cette œuvre est tombée dans le domaine public et provient des collections de la BnF. Ces contenus sont considérés, en vertu du code des relations entre le public et l’administration, comme étant des informations publiques et leur réutilisation s'inscrit dans le cadre des dispositions prévues aux articles L. 321-1 à L. 327-1 de ce code.</note>
                    </biblStruct>
                </sourceDesc>
            </fileDesc>
        </teiHeader>
 <standOff>
        <listPerson>
            <person xml:id="GS">
                <persName>George Sand</persName>
            </person>
            <person xml:id="LA">
                <name>L'archiviste</name>
            </person>
        </listPerson>
    </standOff>
<text>
 <body>
 <div type="veillee" n="16">
 <p>
 <lb n="1"/>—non, répondit <persName>Huriel</persName>, avec une grande assurance
 <lb n="2"/>à moins que <persName>Joseph</persName> ne soit <del><unclear>mort</unclear></del> si bien guéri
 <lb n="3"/>de son amour et de sa maladie qu'il puisse
 <lb n="4"/>renoncer à elle. J'aime <persName>Joseph</persName> autant que vous
 <lb n="5"/>l'aimez, mes bons <choice><orig>enfans</orig><reg>enfants</reg></choice> ; et d'ailleurs, il m'a fait
 <lb n="6"/>ses confidences, il m'a pris pour son conseil et
 <lb n="7"/>son soutien, je ne le veux pas tromper, ni
 <lb n="8"/><del><unclear>le</unclear></del> contrecarrer.
 <lb n="9"/>—mais <persName>Brulette</persName> ne veut pas de lui pour amant
 <lb n="10"/>et mari, et <choice><orig>peutêtre</orig><reg>peut-être</reg></choice> vaudrait-il mieux qu'il
 <lb n="11"/>le <choice><orig>sut</orig><reg>sût</reg></choice> le plus <choice><orig>tot</orig><reg>tôt</reg></choice> possible. Je me chargerais
 <lb n="12"/>bien de le raisonner, si <subst><del>personne</del><add place="au-dessus">les autres</add></subst> n'osai<add>nt</add>, et il
 <lb n="13"/>y a chez vous une personne qui pourrait rendre
 <lb n="14"/><persName>Joseph</persName> heureux, tandis qu'il ne le sera point par
 <lb n="15"/><persName>Brulette</persName>. <unclear>Il</unclear> aura beau attendre, plus il se flattera,
 <lb n="16"/>plus le coup lui paraîtra dur à porter : au lieu
 <lb n="17"/>que, s'il ouvrait les yeux sur la véritable attache
 <lb n="18"/>qu'il peut trouver ailleurs....
 <lb n="19"/>—Laissons cela, répondit <persName>Huriel</persName> en fronçant un peu
 <lb n="20"/>le sourcil, ce qui lui fit faire la grimace d'un homme
 <lb n="21"/>qui souffre d'un grand trou à la tête, comme il
 <lb n="22"/>l'avait justement tout frais sous son mouchoir
 <lb n="23"/>rouge : <corr>« </corr><quote>toutes choses sont en la main de Dieu</quote><corr> »</corr> ;
 <lb n="24"/>et, dans notre famille, personne n'est <del><gap reason="rature illisible"/></del>
 <lb n="25"/><del><gap reason="rature illisible"/></del> pressé de faire son
 <lb n="26"/>bonheur aux dépens de celui des autres. Il faut, quant
 <lb n="27"/>à moi, que je parte, car je répondrais trop mal
 <lb n="28"/>aux gens qui me demanderaient où a passé <persName>Malzac</persName>
 </p>
 </div>
 </body>
 </text>
</TEI>
```

Bien que Visual Studio Code nous indique que notre code est valide syntaxiquement en XML, nous pouvons vérifier qu'il est également valide sémantiquement en TEI à l'aide du [TBE Validation Service](https://teibyexample.org/tools/TBEvalidator.htm) :

{% include figure.html filename="fr-tr-introduction-a-tei-2-06.png" alt="Visual description of figure image" caption="Figure 6. Validation TEI de notre encodage des Maîtres sonneurs en TBE Validation Service. La couleur verte après *Validation Result* indique que notre validation est réussie. S'il y avait des erreurs, nous aurions un message en rouge." %}

## Conclusion

Dans cette deuxième partie de la leçon, nous avons étudié deux exemples d'encodage de textes en TEI.

Le premier exemple était une carte postale de Frédéric Mistral à Camille Saint-Saëns. Nous avons appris à :

-   structurer un document TEI en divisions (`<div>`),
-   encoder des noms de personnes (`<persName>`) et de lieux (`<placeName>`),
-   distinguer une forme originale d'une forme régularisée (`<orig>`, `<reg>`),
-   encoder une abréviation et son développement (`<abbr>`, `<expan>`),
-   encoder une signature (`<signed>`),
-   encoder une adresse (`<address>`, `<addrLine>`, `<opener>`),
-   encoder une mise en évidence graphique (`<hi rend="underline">`),
-   encoder des timbres et des cachets (`<stamp>`, `<ab>`, `<gap/>`),
    
Le second exemple était un extrait du manuscrit des _Maîtres sonneurs_ de George Sand. Nous avons appris à :

-   encoder une pagination (`<pb/>`),
-   encoder des ratures et des suppressions (`<del>`),
-   encoder des mots difficiles à lire (`<unclear>`),
-   encoder des lacunes (`<gap/>`),
-   encoder des substitutions (`<subst>`) et des ajouts (`<add>`),
-   encoder des graphies anciennes (`<orig>`, `<reg>`),
-   encoder une citation (`<quote>`),
-   signaler une intervention éditoriale (`<corr>`).

Nous avons également vu que la TEI peut offrir plusieurs manières d'encoder un même phénomène, et que le choix d'encodage dépend des objectifs du projet. C'est ce qui fait la richesse et la souplesse de la TEI.


## Épilogue : transformer un document TEI sans XSLT

Nous avons appris à encoder deux textes en TEI : une carte postale et un extrait du manuscrit des _Maîtres sonneurs_. Mais, que pouvons-nous faire avec ces encodages ?

L'encodage est un but en soi dans la mesure où il s'agit d'un travail d'analyse du texte. Cependant, l'encodage en TEI n'est qu'une étape dans une chaîne plus longue de traitement, d'analyse et de publication de textes. En soi, la TEI n'est qu'un langage d'encodage. Pour transformer un document TEI en d'autres formats (HTML, PDF, DOCX, ePub, etc.), il faut d'autres outils, comme le langage de transformation [XSLT](https://www.w3.org/TR/xslt/) (que nous n'aborderons pas dans cette leçon).

Il existe des outils gratuits pour convertir un document TEI dans d’autres formats. Parmi eux, on trouve [teiPublisher](https://tei-publisher.org/index.html?lang=fr) (avec [son extension pour VS Code](https://marketplace.visualstudio.com/items?itemName=e-editiones.tei-publisher-vscode)) et [CETEIcean](https://github.com/TEIC/CETEIcean), qui permettent de créer des applications web assez sophistiquées basées sur HTML et CSS. Ces deux outils ne seront pas abordés ici, mais la leçon consacrée à la publication en utilisant CETEIcean, rédigée par Gabriel Calarco et Gimena del Río Riande, [est disponible sur Programming Historian en espagnol](https://programminghistorian.org/es/lecciones/publicar-archivos-tei-ceteicean).

Cependant, il existe un autre outil gratuit appelé [TEIGarage](https://teigarage.tei-c.org/), mis à disposition par le consortium de la TEI et qui permet aussi de transformer un document TEI. Nous pouvons [l'installer sur notre ordinateur](https://github.com/TEIC/TEIGarage/) ou [l'utiliser directement en ligne](https://teigarage.tei-c.org/). Pour cette leçon, nous allons utiliser le service en ligne.

Avant de commencer, il faut s'assurer que le document TEI est valide syntaxiquement et sémantiquement car, sinon, TEIGarage ne pourra pas le traiter. Pour cela, on utilise un outil comme le [TBE Validation Service](https://teibyexample.org/tools/TBEvalidator.htm), que nous avons déjà mentionné. Nos deux documents ont été validés avec cet outil, nous pouvons donc passer à la transformation. Il faut également avoir sous la main le fichier *.xml* que nous avons créé dans Visual Studio Code (ou dans l'éditeur de votre choix), car c'est ce fichier que nous allons téléverser sur [le site de TEIGarage](https://teigarage.tei-c.org/).

Une fois [la page de TEIGarage](https://teigarage.tei-c.org/) ouverte, on clique sur l'option « Documents » :

{% include figure.html filename="fr-tr-introduction-a-tei-2-07.png" alt="Visual description of figure image" caption="Figure 7. Sur le site web TEIGarage *TEI Garage Conversion*, nous cliquons sur l'option Documents." %}

Ensuite, on sélectionne « TEI P5 XML Document » dans la colonne « Convert from » :

{% include figure.html filename="fr-tr-introduction-a-tei-2-08.png" alt="Visual description of figure image" caption="Figure 8. Sur le site web TEIGarage *TEI Garage Conversion*, nous choisissons le format d'entrée : « TEI P5 XML Document »." %}

On choisit le format de sortie parmi 19 possibilités : LaTeX, ePub, DOCX, PDF, XHTML, etc. Pour notre exemple, nous choisissons « xHTML » :

{% include figure.html filename="fr-tr-introduction-a-tei-2-09.png" alt="Visual description of figure image" caption="Figure 9. Sur le site web TEIGarage *TEI Garage Conversion*, nous choisissons le format de sortie xHTML." %}

Nous téléversons notre document TEI (notre fichier en *.xml*) en cliquant sur « Parcourir » à gauche. Nous vérifions que le nom de notre fichier s'affiche bien. Si notre document contenait des images, nous pourrions les téléverser dans une archive *.zip* avec l'option « Téléverser des images » (*Upload images*) à droite.

{% include figure.html filename="fr-tr-introduction-a-tei-2-10.png" alt="Visual description of figure image" caption="Figure 10. Sur le site web TEIGarage *TEI Garage Conversion*, nous téléversons le document TEI" %}

Enfin, on clique sur « Convert » et on attend que le serveur renvoie le résultat. Si rien ne se passe, il y a probablement une erreur dans le document TEI. Malheureusement, TEIGarage ne signale pas les erreurs.

{% include figure.html filename="fr-tr-introduction-a-tei-2-11.png" alt="Visual description of figure image" caption="Figure 11. Sur le site web TEIGarage *TEI Garage Conversion*, nous lançons la conversion en cliquant sur « Convertir »." %}

Essayons d'abord avec la carte postale, puis avec le manuscrit. On peut ouvrir les fichiers *.html* obtenus dans n'importe quel navigateur, en double-cliquant dessus.

Voici le résultat de la transformation pour notre carte postale :

{% include figure.html filename="fr-tr-introduction-a-tei-2-12.png" alt="Visual description of figure image" caption="Figure 12. Résultat de la conversion de notre encodage de la carte postale en XHTML, ouvert dans un navigateur." %}

Et voici le résultat pour le manuscrit :

{% include figure.html filename="fr-tr-introduction-a-tei-2-13.png" alt="Visual description of figure image" caption="Figure 13. Résultat de la conversion de notre encodage des Maîtres sonneurs en XHTML, ouvert dans un navigateur." %}

Comme on peut le voir, TEIGarage a transformé notre encodage en un document lisible, avec une traduction visuelle des éléments TEI. Par exemple, les mots encodés avec `<add>` apparaissent entre crochets (⟨⟩), et les mots encodés avec `<unclear>` sont suivis d'un point d'interrogation [?].

Ces deux exemples de conversion peuvent sembler assez simples. De fait, le moteur de conversion de TEIGarage effectue des transformations XSLT très élémentaires et génériques. Néanmoins, TEIGarage peut s’avérer très utile pour extraire le texte encodé contenu dans des documents volumineux, pour lesquels nous n’avons pas encore créé de transformations XSLT plus élaborées.

## Références recommandées

-   La documentation complète de la TEI (les _TEI Guidelines_) est disponible sur le site du consortium : [https://tei-c.org/guidelines/](https://tei-c.org/guidelines/). Bien qu'elle soit disponible en plusieurs langues, seule la version anglophone est complète.
    
-   L'ouvrage _Qu’est-ce que la Text Encoding Initiative ?_ de Lou Burnard (trad. Marjorie Burghart, OpenEdition Press, Marseille, 2015), disponible gratuitement en ligne : [https://doi.org/10.4000/books.oep.1237](https://doi.org/10.4000/books.oep.1237), est une bonne introduction à la TEI.
    
-   Un bon tutoriel pour XML est disponible en anglais sur : [https://www.w3schools.com/xml/](https://www.w3schools.com/xml/) et sur : [https://www.tutorialspoint.com/xml/index.htm](https://www.tutorialspoint.com/xml/index.htm)
    
-   Le consortium TEI offre aussi une bonne introduction à XML : [https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/SG.html](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/SG.html)
    
-   La documentation officielle de XML est disponible sur le site du consortium W3C : [https://www.w3.org/XML/](https://www.w3.org/XML/). La documentation pour toute la famille XSL (y compris XSLT) est également disponible : [https://www.w3.org/Style/XSL/](https://www.w3.org/Style/XSL/)
    
-   La Mozilla Foundation offre aussi une bonne page sur XSLT et les technologies associées : [https://developer.mozilla.org/fr/docs/Web/XSLT](https://developer.mozilla.org/fr/docs/Web/XSLT) (en français) et [https://developer.mozilla.org/en-US/docs/Web/XSLT](https://developer.mozilla.org/en-US/docs/Web/XSLT) (en anglais)
    
-   La page [TTHUB](https://tthub.io/) contient une excellente « Introducción a la Text Encoding Initiative » par Susanna Allés Torrent (2019) : [https://tthub.io/aprende/introduccion-a-tei/](https://tthub.io/aprende/introduccion-a-tei/)
    
-   Sur _Programming Historian_, une leçon d'introduction à XML et aux transformations XSL est déjà publiée : _[Transformer des données avec XML et XSL pour leur réutilisation](https://fr/lecons/transformer-des-donnees-avec-xml-et-xsl)_, de M. H. Beals.


## Notes de fin

[^1]: La déclaration de langue en TEI est souple et permet de gérer le multilinguisme de façon modulaire. On peut définir une langue par défaut pour l'ensemble, des déclarations séparées pour les grandes divisions, et des remplacements ponctuels pour les passages minoritaires. Par exemple, on peut : déclarer `@xml:lang` séparément sur `<teiHeader>` et sur `<text>`, plutôt qu'une seule fois sur `<TEI>`, lorsque les métadonnées et le texte principal sont dans des langues différentes ou nécessitent des traitements distincts.[^1]: La déclaration de langue en TEI est souple et permet de gérer le multilinguisme de façon modulaire. On peut définir une langue par défaut pour l'ensemble, des déclarations séparées pour les grandes divisions, et des remplacements ponctuels pour les passages minoritaires. Par exemple, on peut déclarer @xml:lang séparément sur `<teiHeader>` et sur `<text>`, plutôt qu'une seule fois sur `<TEI>`, lorsque les métadonnées et le texte principal sont dans des langues différentes ou nécessitent des traitements distincts; ajouter @xml:lang directement sur l'élément concerné pour un passage isolé dans une autre langue (une citation, un titre, etc.); ou utiliser @xml:lang à différents niveaux dans l'encodage selon le besoin.

[^2]: Le signe `@` n'apparaît pas dans le code lui-même, mais il est utilisé dans la documentation. Par exemple, dans la ligne de code `<div type="recto">`, `@type` désigne l'attribut `type`.

[^3]: Voir [la première leçon](https://programminghistorian.org/fr/lecons/introduction-a-tei-1).

[^4]: Un « élément autofermant » est un élément XML qui n'a pas de contenu. Par exemple : `<name></name>` devient `<name/>`. Ces deux écritures sont équivalentes.

    Notez la barre oblique `/` avant le > (chevron de fermeture). Elle est utilisée en TEI pour les éléments ou balises « bornes » (*milestones*). Comme le saut à la ligne (`<lb/>`), le saut de page (`<pb/>`) ou le saut de colonne (`<cb/>`), qui n'ont pas de contenu et sont uniquement utilisés pour marquer un endroit précis dans le texte.
    Les processeurs XML (comme les navigateurs web) développent automatiquement ces éléments sous leur forme longue (`<pb></pb>`), ces deux formes sont donc équivalentes.

[^5]: Certains préfèrent utiliser ici l'élément `<ab>` (*anonymous block*, « bloc anonyme ») plutôt que l'élément `<p>`. Ils considèrent en effet — non sans raison — que ce dernier ne correspond pas à proprement parler à un paragraphe, mais à un bloc de texte générique.

[^6]:  `<signed>` sert à encoder une signature. Il peut être utilisé seul, à l'intérieur d'un `<div>`, ou bien à l'intérieur d'un `<closer>` (qui encode la clôture d'une lettre, d'une carte postale ou de tout autre texte épistolaire). Cependant, la TEI impose des contraintes de hiérarchie : `<closer>` ne peut pas être le premier enfant d'un `<div>`. Comme notre `<div type="signature">` ne contient que la signature, nous utilisons `<signed>` seul. Dans d'autres contextes (par exemple, si la signature venait après un message dans le même `<div>`), il serait recommandé d'utiliser `<closer>`.

    La TEI offre souvent plusieurs manières d'encoder un même texte. Par exemple, on pourrait encoder la signature de Mistral :
    - comme un simple `<p>`,
    - ou comme un `<persName>` seul,
    - ou (comme nous l'avons fait) avec `<signed>`.

    Ces différentes options sont toutes valides en TEI, mais elles ne disent pas la même chose car elles n'ont pas la même valeur sémantique. Choisir une option plutôt qu'une autre, c'est interpréter le texte. Il est important de bien connaître la hiérarchie des éléments TEI  car certains éléments peuvent contenir d'autres éléments, mais pas l'inverse. Cette hiérarchie est définie par les règles de la TEI (le *schema*), que nous ne détaillerons pas ici, mais qu'il est utile de garder en tête.

[^7]: Il existe plusieurs façons d'encoder « Maillane (Provence) », et le choix dépend de ce que l'on souhaite mettre en valeur.

    - On pourrait par exemple écrire `<placeName>Maillane (Provence)</placeName>`, ce qui traite l'ensemble comme un seul nom de lieu.
    - On pourrait aussi écrire `<placeName>Maillane</placeName> (<placeName>Provence</placeName>)`, ce qui distingue deux entités géographiques : la commune (Maillane) et la région (Provence). 
    - Enfin, on pourrait imbriquer les deux : `<placeName>Maillane (<placeName>Provence</placeName>)</placeName>`, ce qui indique que la Provence est une précision à l'intérieur du nom de lieu principal. 

    Ces trois options sont toutes valides en TEI ; elles ne disent simplement pas exactement la même chose. C'est un choix éditorial, qui dépend de l'usage que l'on veut faire de l'information par la suite. Par exemple, si l'on souhaite indexer séparément les communes et les régions.

[^8]: La quatrième ligne de cette adresse (« 17, Rue du Longchamp ») ne fait probablement pas partie du texte écrit par Mistral. Elle est tracée dans une encre différente et d'une autre main, ce qui suggère qu'elle a été ajoutée plus tard, peut-être par le destinataire lui-même ou par un archiviste. En toute rigueur, on ne devrait donc pas l'encoder dans le même `<div>` que le reste de l'adresse, mais plutôt avec un élément spécifique pour les ajouts (comme `<add>`, que nous ne détaillerons pas ici). Nous choisissons cependant de l'inclure dans le même `<div>` à des fins pédagogiques, afin de disposer d'un cas concret pour introduire l'élément `<hi rend="underline">` et discuter du traitement des mises en évidence graphiques. Il s'agit donc d'un choix éditorial assumé, et non d'une description fidèle de la structure de la carte.

[^9]: Le cachet « 8/4 » est un marquage administratif dont la signification exacte n'est pas certaine. Il pourrait s'agir d'un numéro de tournée du facteur, d'un numéro de secteur postal, ou d'une cote d'archivage. Ce type de marquage est courant sur les cartes postales anciennes. On peut l'encoder avec `<stamp>` puisqu'il s'agit d'une marque apposée sur le document, mais on pourrait également le considérer comme une lacune (avec `<gap/>`) si l'on n'est pas sûr de sa nature. Nous choisissons ici de l'encoder comme un cachet, par simplicité.

[^10]: Choix éditorial pour cette version de la leçon : Contrairement à la version originale de la leçon, où les cachets et timbres sont transcrits en minuscules (la casse étant jugée non pertinente pour le contenu), nous avons choisi ici de conserver les majuscules telles qu'elles apparaissent sur la carte, afin de rester plus fidèle à la représentation visuelle du document. Ce choix n'a pas d'incidence sur le contenu sémantique. Pour plus de détails sur la distinction entre représentation visuelle et représentation sémantique, le lecteur pourra se reporter à [la première leçon](https://programminghistorian.org/fr/lecons/introduction-a-tei-1).

[^11]: Vous pouvez consulter [la documentation TEI à ce propos](https://www.tei-c.org/release/doc/tei-p5-doc/fr/html/ND.html) afin de voir d'autres éléments possibles qui servent à l'enrichissement des informations. Cependant, il est conseillé de bien prendre compte des objectifs de votre projet pour bien cerner les éléments TEI à utiliser.

[^12]: Dans le cas où un manuscrit contiendrait plusieurs mains, il faudrait définir ces mains dans un élément `<standOff>`, placé entre le `<teiHeader>` et le `<text>`. Cet élément contient une liste de personnes (`<listPerson>`), où chaque main est identifiée par un identifiant unique (`@xml:id`). C'est cet identifiant que l'on utilise ensuite dans l'attribut `@hand` pour indiquer qui a écrit quoi. C'est le cas de l'encodage du manuscrit d'Acosta de Samper, dans [la leçon originale en espagnol](https://programminghistorian.org/es/lecciones/introduccion-a-tei-2#la-paginaci%C3%B3n-texto-3).

[^13]: Exemple d'encodage avec break="no". Voici [documentation TEI par rapport à l'attribut `@break`](https://tei-c.org/release/doc/tei-p5-doc/fr/html/ref-att.breaking.html) pour plus d'informations.

[^14]: L'attribut `@place` accepte des valeurs en langue naturelle. Dans cette leçon, nous utilisons `@place="au-dessus"`, en français. La TEI recommande également des valeurs en anglais, comme `above`, `margin`, `inline`, etc. Mais les deux sont valides.

[^rend]: L'attribut `@rend` n'a pas de liste fermée de valeurs imposée par la TEI, et aucune contrainte de langue n'est fixée. Chaque projet définit ses propres conventions en fonction des caractéristiques visuelles qu'il souhaite documenter (`red`, `blue`, `italic`, `bold`, `underline`, `gothic`, etc.), à condition de les documenter. On peut combiner plusieurs valeurs en les séparant par un espace, comme ici `red underline` pour indiquer un texte à la fois rouge et souligné. Dans notre cas, nous utiliserons l'anglais, car il s'agit d'un exemple général et que cette convention est la plus répandue dans la communauté TEI. Mais si vous travaillez sur un projet qui a défini des conventions particulières ou une langue spécifique, il faudra suivre ces conventions et veiller à ce que toute l'équipe les applique de la même manière. C'est l'humain qui reste le maître. La TEI fournit un cadre, mais les choix concrets d'encodage appartiennent au projet et à ceux qui l'encodent.
