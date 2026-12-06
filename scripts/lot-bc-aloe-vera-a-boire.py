import sys, yaml
root = sys.argv[1] + '/src/content/'
L = '/blog/comment-boire-pulpe-aloe-vera/'
E = {}
E['blog/comment-boire-pulpe-aloe-vera.md'] = [
('title: "Aloe vera à boire : comment boire la pulpe, dose et conseils"',
 'title: "Aloe vera à boire : bienfaits, dose, comment le choisir et le boire"'),
('seoTitle: "Aloe vera à boire : dose, moment et conseils"',
 'seoTitle: "Aloe vera à boire : bienfaits, dose, lequel choisir"'),
('description: "Aloe vera à boire : pulpe ou jus, combien en boire par jour, à quel moment, ce qu\'on peut en attendre et les précautions. Le mode d\'emploi simple."',
 'description: "Aloe vera à boire : à quoi il sert, comment choisir une bonne pulpe, combien en boire par jour et à quel moment, où l\'acheter et les précautions. Le guide d\'un distributeur."'),
('updatedDate: 2026-12-01', 'updatedDate: 2026-12-06'),
('  - "dose aloe vera à boire"\n',
 '  - "dose aloe vera à boire"\n  - "meilleur aloe vera à boire"\n  - "aloe vera à boire bienfaits"\n'),
('''    reponse: "Une fois ouverte, la bouteille se garde au réfrigérateur et se termine sous 30 jours. Secouez-la avant chaque service."
draft: false''',
'''    reponse: "Une fois ouverte, la bouteille se garde au réfrigérateur et se termine sous 30 jours. Secouez-la avant chaque service."
  - question: "Jus ou gel d'aloe vera à boire : quelle différence ?"
    reponse: "Le gel (ou pulpe) à boire est la pulpe intérieure de la feuille, stabilisée, souvent à plus de 90 %. Le mot « jus » recouvre des produits très variés, de la pulpe presque pure à la boisson sucrée qui en contient peu. Dans les deux cas, lisez la composition : la pulpe d'aloe vera doit arriver en premier, avec son pourcentage."
  - question: "Quel est le meilleur aloe vera à boire ?"
    reponse: "Celui qui coche quatre cases : une forte teneur en pulpe affichée sur l'étiquette, une pulpe débarrassée de l'aloïne, peu ou pas de sucre ajouté, et un prix au litre qui vous permet de tenir une cure. Je compare les principales marques dans mon comparatif des pulpes d'aloe vera."
  - question: "L'aloe vera à boire fait-il maigrir ?"
    reponse: "Non. Aucune étude solide ne montre que l'aloe vera à boire fait perdre du poids, et je ne vous le promettrai pas. Il peut accompagner une meilleure hygiène de vie, mais ce sont l'alimentation et l'activité physique qui font la différence."
  - question: "Peut-on faire son propre aloe vera à boire avec une feuille ?"
    reponse: "Je le déconseille. Sous l'écorce, la feuille contient un latex jaune riche en aloïne, laxative et irritante. En 2018, la DGS et la DGCCRF ont recommandé d'éviter de consommer les feuilles fraîches, car il est très difficile d'en retirer tout le latex à la maison. Pour boire, prenez un produit fabriqué pour cela."
  - question: "Où acheter de l'aloe vera à boire ?"
    reponse: "On en trouve en magasin bio, en pharmacie, en grande surface et sur internet, avec de grands écarts de qualité. Les boissons Forever, elles, ne sont pas vendues en magasin : on les commande sur la boutique en ligne officielle, rattaché à un distributeur indépendant."
draft: false'''),
('## Quels bienfaits attendre du jus d\'aloe vera ?', '## À quoi sert l\'aloe vera à boire ?'),
('''lisez [Aloe vera et digestion : 5 points à connaître](/blog/aloe-vera-digestion-bienfaits/).
''',
'''lisez [Aloe vera et digestion : 5 points à connaître](/blog/aloe-vera-digestion-bienfaits/).

Et pour maigrir ? Aucune étude solide ne montre que l'aloe vera à boire fait perdre du poids. Il peut accompagner une hygiène de vie plus saine, mais ce n'est pas un produit minceur. Si c'est votre objectif, je vous explique ce qui marche vraiment dans [perdre du poids naturellement](/blog/perdre-du-poids-naturellement-forever-programmes-minceur/).

## Quel aloe vera à boire choisir ?

Les bouteilles se ressemblent, les compositions beaucoup moins. Quatre points à vérifier sur l'étiquette avant d'acheter :

1. **La teneur en pulpe.** La pulpe d'aloe vera doit arriver en premier dans la liste des ingrédients, avec son pourcentage. Méfiez-vous d'un « jus » où elle arrive après l'eau et le sucre.
2. **L'absence d'aloïne.** La pulpe doit venir de l'intérieur de la feuille, sans l'écorce ni le latex jaune. Une mention « sans aloïne » ou une certification de l'International Aloe Science Council (IASC) sont de bons repères.
3. **Le sucre ajouté.** Une version aromatisée aide à tenir la routine, mais regardez la quantité de sucre et la place des arômes.
4. **Le prix au litre.** À 60 à 90 ml par jour, un litre dure deux semaines environ. Comparez au litre, pas à la bouteille.

J'ai appliqué ces critères aux principales marques dans mon [comparatif des pulpes d'aloe vera](/blog/pulpe-aloe-vera-comparatif-marques/). Et si vous hésitez entre les boissons Forever (nature, pêche, Berry Nectar, mangue), lisez [quelle boisson aloe vera Forever choisir](/blog/quelle-boisson-aloe-vera-forever-choisir/).
'''),
('''Pour le détail des risques et de la réglementation, lisez [Les produits Forever sont-ils dangereux ?](/blog/aloe-vera-a-boire-danger-contre-indications/)
''',
'''Pour le détail des risques et de la réglementation, lisez [Les produits Forever sont-ils dangereux ?](/blog/aloe-vera-a-boire-danger-contre-indications/)

## Peut-on faire son aloe vera à boire soi-même ?

Avec une feuille du jardin ou du marché, c'est tentant, mais je le déconseille. Juste sous l'écorce, la feuille contient un latex jaune riche en aloïne. En 2018, la Direction générale de la santé et la DGCCRF ont recommandé d'éviter de consommer les feuilles fraîches, car il est très difficile d'en retirer tout le latex à la maison. Gardez votre plante pour la décoration ou, après un test, pour la peau. Pour boire, prenez un produit fabriqué pour cela.

## Où acheter de l'aloe vera à boire ?

Vous en trouverez en magasin bio, en pharmacie, en grande surface et sur internet, avec de grands écarts de qualité : appliquez les quatre critères ci-dessus. Les boissons Forever ne sont pas vendues en magasin. On les commande sur la boutique en ligne officielle, rattaché à un distributeur indépendant qui vous conseille. Tout est expliqué sur ma page [commander Forever en ligne](/commander/).
'''),
('''Une fois ouverte, la bouteille se garde au réfrigérateur et se termine sous 30 jours. Secouez-la avant chaque service.

## Ce qu'il faut retenir''',
'''Une fois ouverte, la bouteille se garde au réfrigérateur et se termine sous 30 jours. Secouez-la avant chaque service.

### Jus ou gel d'aloe vera à boire : quelle différence ?

Le gel (ou pulpe) à boire est la pulpe intérieure de la feuille, stabilisée, souvent à plus de 90 %. Le mot « jus » recouvre des produits très variés, de la pulpe presque pure à la boisson sucrée qui en contient peu. Dans les deux cas, lisez la composition : la pulpe d'aloe vera doit arriver en premier, avec son pourcentage.

### Quel est le meilleur aloe vera à boire ?

Celui qui coche quatre cases : une forte teneur en pulpe affichée sur l'étiquette, une pulpe débarrassée de l'aloïne, peu ou pas de sucre ajouté, et un prix au litre qui vous permet de tenir une cure. Je compare les principales marques dans mon [comparatif des pulpes d'aloe vera](/blog/pulpe-aloe-vera-comparatif-marques/).

### L'aloe vera à boire fait-il maigrir ?

Non. Aucune étude solide ne montre que l'aloe vera à boire fait perdre du poids, et je ne vous le promettrai pas. Il peut accompagner une meilleure hygiène de vie, mais ce sont l'alimentation et l'activité physique qui font la différence.

### Peut-on faire son propre aloe vera à boire avec une feuille ?

Je le déconseille. Sous l'écorce, la feuille contient un latex jaune riche en aloïne, laxative et irritante. En 2018, la DGS et la DGCCRF ont recommandé d'éviter de consommer les feuilles fraîches, car il est très difficile d'en retirer tout le latex à la maison. Pour boire, prenez un produit fabriqué pour cela.

### Où acheter de l'aloe vera à boire ?

On en trouve en magasin bio, en pharmacie, en grande surface et sur internet, avec de grands écarts de qualité. Les boissons Forever, elles, ne sont pas vendues en magasin : on les commande sur la boutique en ligne officielle, rattaché à un distributeur indépendant.

## Ce qu'il faut retenir'''),
('''- 60 à 90 ml par jour, le matin à jeun de préférence, pure ou diluée.''',
'''- Choisissez une pulpe riche en aloe vera, sans aloïne, avec peu de sucre ajouté.
- 60 à 90 ml par jour, le matin à jeun de préférence, pure ou diluée.'''),
]
E['produits/forever-pulpe-daloe-vera.md'] = [
('Pour creuser le sujet, lisez nos guides sur [l’aloe vera et la digestion]',
 f'Pour bien démarrer, tout est dans mon guide [aloe vera à boire : dose, moment et conseils]({L}). Pour creuser le sujet, lisez nos guides sur [l’aloe vera et la digestion]'),
]
E['produits/forever-aloe-vera-peche-bien-etre.md'] = [
('60 à 90 ml par jour, de préférence le matin. Secouez avant de servir, et gardez la brique au frais une fois ouverte.',
 f'60 à 90 ml par jour, de préférence le matin. Secouez avant de servir, et gardez la brique au frais une fois ouverte. Le reste du mode d\'emploi est dans mon guide de l\'[aloe vera à boire]({L}).'),
]
E['produits/forever-aloe-berry-nectar.md'] = [
('Vous pouvez aussi l\'alterner avec le Forever Aloe Vera Gel pour varier les saveurs.',
 f'Vous pouvez aussi l\'alterner avec le Forever Aloe Vera Gel pour varier les saveurs. Dose, moment, durée : je réponds à tout dans mon guide de l\'[aloe vera à boire]({L}).'),
]
E['blog/aloe-vera-a-boire-danger-contre-indications.md'] = [
('\nSi vous voulez voir comment je procède personnellement,',
 f'\nPour choisir une bonne pulpe et savoir combien en boire, lisez mon guide de l\'[aloe vera à boire]({L}).\n\nSi vous voulez voir comment je procède personnellement,'),
]
E['blog/forever-living-avis-produits-france.md'] = [
('Une bouteille dure environ 2 semaines à 60 ml par jour.',
 f'Une bouteille dure environ 2 semaines à 60 ml par jour (dose, moment et conseils dans mon guide de l\'[aloe vera à boire]({L})).'),
]
for f, subs in E.items():
    p = root + f; s = open(p).read()
    for o, n in subs:
        assert s.count(o) == 1, (f, o[:70], s.count(o))
        s = s.replace(o, n)
    yaml.safe_load(s.split('\n---\n')[0].lstrip('-\n') if False else s.split('---')[1])
    open(p, 'w').write(s)
    print('ok', f)
