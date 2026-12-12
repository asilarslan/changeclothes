# Textes d’interface français de changeclothes.app (Fashion Try On, iOS id6749896626).
# Angle du site : changer de tenue sur une photo de vous + styles (esthétiques) + associations de couleurs.
# Seulement des faits visibles dans l’app ou sur sa fiche App Store ; aucun prix, note, avis ou chiffre inventé.
# L’app est en anglais : les libellés de l’interface restent en anglais, entre guillemets.

HOME = dict(
    name="Français", locale="fr_FR", badge="fr-fr",
    hubs=dict(k1="/fr/styles/", k2="/fr/couleurs/", k3="/fr/guides/", t1="/fr/associer-couleurs/", t2="/fr/test-de-style/"),
    title="Changer de vêtements sur une photo avec l’IA : app pour iPhone",
    desc=("Importez une photo de vous en pied, choisissez un vêtement ou la photo de n’importe quelle pièce, et l’IA change "
          "votre tenue sur la photo. Plus des guides de style et de couleurs."),
    nav=dict(k1="Styles", k2="Couleurs", k3="Guides", t1="Associer les couleurs", get="Télécharger l’app"),
    eyebrow="Changeur de tenue par IA pour iPhone et iPad",
    h1="Changez de tenue sur votre photo.",
    sub=("Importez une photo de vous en pied, choisissez un vêtement dans la collection de l’app ou importez la photo "
         "d’une pièce qui vous plaît : Fashion Try On vous montre avec cette nouvelle tenue, en gardant votre visage, "
         "votre pose et votre décor."),
    compat="Téléchargement gratuit · achats intégrés · iPhone et iPad (iOS {min_os}+) · app en anglais",
    qr="Scannez avec l’appareil photo de votre téléphone pour obtenir l’app",
    ex_h2="Des tenues vraiment changées dans l’app",
    ex_lead="Votre photo + la photo d’un vêtement = une nouvelle tenue sur la même photo. Ce sont de vrais résultats, tels que l’app les affiche.",
    ex_labels=("Votre photo", "Vêtement", "Résultat"),
    ex=[("ex1", "Robe d’été rouge à volants"), ("ex2", "Blouse à imprimé fleuri"), ("ex3", "Haut jaune fleuri à manches bouffantes")],
    k1_h2="Styles et esthétiques", k1_lead="Old money, streetwear, minimaliste, bohème… Les pièces, les couleurs et les matières de chaque style, et comment l’essayer sur votre photo.",
    k2_h2="Associer les couleurs de vos vêtements", k2_lead="Quelle couleur avec du noir, avec du bleu marine, cercle chromatique, colorimétrie : des règles simples pour des tenues qui fonctionnent.",
    k3_h2="Guides",
    tools_h2="Outils gratuits",
    t1_h2="Associer les couleurs", t1_p="Choisissez votre couleur principale et voyez les associations faciles et les contrastes audacieux.", t1_btn="Trouver mes couleurs",
    t2_h2="Quel est mon style ?", t2_p="Six questions rapides pour savoir quelle esthétique vous ressemble le plus.", t2_btn="Faire le test",
    how_h2="Comment ça marche",
    steps=[("Importez votre photo", "Une photo nette de vous en pied, debout, bien éclairée (étape « Upload Your Photo »)."),
           ("Choisissez le vêtement", "Parcourez « Browse » (Shirts, Dresses, Jackets, Pants…) ou importez la photo de n’importe quelle pièce avec « Upload »."),
           ("Sélectionnez le genre et lancez", "Choisissez « Female », « Male » ou « None », touchez « Try On Outfit », puis enregistrez ou partagez.")],
    features_h2="Ce que vous obtenez",
    features=[("Vos propres photos de vêtements", "Une photo produit ou la photo d’une pièce que vous possédez : l’app la place sur vous."),
              ("Une collection intégrée", "Chemises, robes, vestes, pantalons et plus encore, à parcourir et essayer."),
              ("Votre photo reste la vôtre", "Le visage, la pose et l’arrière-plan sont conservés ; seul le vêtement change."),
              ("Enregistrer et partager", "« Save to Photos » ou « Share » pour demander l’avis de vos proches."),
              ("Historique", "Toutes les tenues essayées, réunies dans « View History »."),
              ("Une autre tenue", "« Try Another Outfit » : un vêtement par essai, à répéter autant que vous voulez.")],
    shots_h2="Dans l’app",
    shots_alt=["Étape 1 importer votre photo, étape 2 choisir le vêtement, étape 3 sélectionner le genre",
               "Tenue changée sur la photo : robe rouge",
               "Choix du vêtement : chemises, robes, vestes",
               "Tenue changée sur la photo : blouse fleurie",
               "Tenue changée sur la photo : haut jaune fleuri",
               "Historique des tenues essayées",
               "Importer la photo de votre propre vêtement"],
    faq_h2="Questions fréquentes",
    faq=[("Comment changer de vêtements sur une photo ?", "Dans Fashion Try On, importez une photo de vous en pied, choisissez un vêtement dans la collection ou importez la photo d’une pièce, sélectionnez « Female », « Male » ou « None » et touchez « Try On Outfit ». L’IA génère une image de vous portant ce vêtement."),
         ("Puis-je utiliser la photo d’un vêtement trouvé ailleurs ?", "Oui. À l’étape 2, « Upload » accepte n’importe quelle photo de vêtement : une photo produit, ou la photo d’une pièce de votre armoire. Une image nette, où le vêtement est entier et bien visible, donne le meilleur résultat."),
         ("Est-ce que l’app change toute la tenue d’un coup ?", "Non, elle change un vêtement par essai. Pour composer une tenue complète, enregistrez le résultat et recommencez avec « Try Another Outfit »."),
         ("Mon visage et mon décor sont-ils modifiés ?", "L’app conserve votre visage, votre pose et l’arrière-plan ; elle remplace le vêtement choisi. Elle ne change pas le décor."),
         ("Existe-t-il un bouton « old money » ou « streetwear » ?", "Non, il n’y a pas de filtres de style. Pour essayer une esthétique, importez la photo d’un vêtement dans ce style à l’étape 2. Nos guides de styles vous aident à choisir les bonnes pièces."),
         ("Puis-je changer les vêtements d’une autre personne ?", "Seulement s’il s’agit d’un adulte qui a donné son accord. N’importez que des photos de vous ou de personnes majeures consentantes."),
         ("Que deviennent mes photos ?", "Vos photos sont traitées pour créer votre résultat. Consultez la politique de confidentialité pour le détail."),
         ("L’app est-elle gratuite ? Existe-t-elle sur Android ?", "Le téléchargement est gratuit, avec un essai inclus et des achats intégrés pour en faire plus. L’app existe sur l’App Store pour iPhone et iPad ; il n’y a pas de version Android. Les guides et outils de ce site fonctionnent sur tous les appareils.")],
    cta_h2="Votre photo, une nouvelle tenue",
    cta_p="Choisissez un vêtement, gardez votre visage et votre pose : voyez le résultat en quelques secondes.",
    footer_app="App", footer_k1="Styles", footer_more="Couleurs et guides", footer_legal="Mentions légales",
    privacy="Politique de confidentialité", terms="Conditions d’utilisation", support="Assistance", copyright="Fashion Try On",
    sticky="Changer ma tenue",
    home="Accueil", related="À lire aussi", updated="Mis à jour",
    inline_cta="Envie de voir ce style sur vous ? Importez votre photo et la photo d’un vêtement : l’app change votre tenue sur la photo.",
    back="Retour à l’accueil",
    example="Tenue changée sur la photo avec Fashion Try On",
    consent="N’importez que des photos de vous, ou d’adultes qui ont donné leur accord.",
    hub=dict(
        k1=("Styles vestimentaires : old money, streetwear, minimaliste, bohème…", "Les esthétiques mode expliquées : old money, streetwear, minimaliste, bohème, Y2K, preppy, scandinave, dark academia, bord de mer, athleisure.",
            "Styles et esthétiques", "Les pièces, couleurs et matières de chaque style, et comment l’essayer sur votre photo."),
        k2=("Associer les couleurs de vêtements : règles et idées de tenues", "Quelle couleur avec du noir ou du bleu marine, cercle chromatique, tenues neutres, color block et colorimétrie : tous nos guides couleurs.",
            "Associer les couleurs", "Des règles simples pour des tenues harmonieuses."),
        k3=("Guides : changer de tenue sur une photo, trouver son style", "Changer de vêtements sur une photo avec l’IA, comparer avec la retouche, trouver son style et construire une garde-robe capsule.",
            "Guides", "Pour changer de tenue en photo et dans la vraie vie."),
    ),
    t1=dict(
        title="Associer les couleurs de vêtements : outil gratuit",
        desc="Choisissez votre couleur principale (noir, marine, beige, bordeaux, vert olive…) et découvrez quelles couleurs l’accompagnent facilement ou en contraste.",
        h1="Associer les couleurs de vos vêtements",
        intro="Choisissez la couleur de la pièce principale de votre tenue. L’outil vous propose des associations faciles et des contrastes plus audacieux, avec un conseil pour chaque couleur.",
        pick="Choisissez votre couleur principale",
        colors=dict(black="Noir", white="Blanc", navy="Bleu marine", beige="Beige", grey="Gris", brown="Marron",
                    red="Rouge", burgundy="Bordeaux", pink="Rose", orange="Orange", yellow="Jaune", olive="Vert olive",
                    green="Vert", teal="Bleu canard", blue="Bleu", lavender="Lavande", purple="Violet"),
        safe="Associations faciles", bold="Contraste audacieux", tip="Conseil",
        note="Ces suggestions sont des repères de style généraux, pas des règles absolues : votre goût et votre teint ont le dernier mot.",
        body="""<h2>Comment associer les couleurs de ses vêtements</h2>
<p>Une tenue réussie repose rarement sur plus de trois couleurs. La plus simple façon de s’y retrouver est de partir d’une <b>couleur principale</b>, celle de la pièce la plus visible (manteau, robe, pantalon), puis de choisir ce qui l’accompagne.</p>
<h3>Les neutres, votre base</h3>
<p>Noir, blanc, gris, beige, marron et bleu marine se marient entre eux et avec presque tout. Ils forment le socle d’une garde-robe : un pantalon beige ou un jean brut accepte aussi bien un pull bordeaux qu’une chemise bleu ciel. Si vous hésitez, associez une couleur vive à un seul neutre plutôt qu’à plusieurs couleurs.</p>
<h3>La règle 60-30-10</h3>
<p>Empruntée à la décoration, elle fonctionne très bien en mode : environ <b>60 %</b> de la tenue dans une couleur dominante (souvent un neutre), <b>30 %</b> dans une couleur secondaire, <b>10 %</b> dans une couleur d’accent (écharpe, sac, chaussures). Par exemple : manteau camel, pull crème, bonnet rouge. Ce n’est pas un calcul exact, plutôt un rappel de ne pas donner le même poids à toutes les couleurs.</p>
<h3>Couleurs complémentaires et analogues</h3>
<p>Sur le cercle chromatique, les <b>complémentaires</b> se font face (bleu et orange, vert et rouge, violet et jaune) : elles créent un contraste fort, à doser avec une couleur dominante et l’autre en touche. Les <b>analogues</b> sont voisines (bleu, bleu canard, vert) : le résultat est doux et harmonieux, idéal pour un look ton sur ton plus riche qu’un total look d’une seule teinte.</p>
<h3>Les métaux et les accessoires</h3>
<p>L’or réchauffe les tons chauds (camel, olive, bordeaux, rouille), l’argent accompagne bien les tons froids (gris, marine, lavande, noir). Une ceinture, des boucles d’oreilles ou une montre suffisent à relier la tenue. Le cuir marron adoucit, le cuir noir structure.</p>
<h3>Le sous-ton de peau, en bref</h3>
<p>Si les bijoux dorés vous éclairent davantage, les couleurs chaudes (crème, terracotta, vert olive) sont souvent flatteuses près du visage ; si c’est l’argent, essayez plutôt les tons froids (blanc pur, bleu roi, rose framboise). C’est surtout la couleur portée <b>près du visage</b> qui compte : une couleur moins flatteuse passe très bien en pantalon ou en jupe. Notre guide de colorimétrie détaille la méthode.</p>
<p>Le plus fiable reste de voir la combinaison sur vous : avec Fashion Try On, importez votre photo puis la photo d’un vêtement dans la couleur envisagée.</p>""",
        faq=[("Combien de couleurs mettre dans une tenue ?", "En général deux ou trois, en comptant les neutres. Au-delà, gardez une couleur dominante et réduisez les autres à des touches."),
             ("Quelles couleurs vont avec tout ?", "Les neutres : noir, blanc, gris, beige, marron et bleu marine. Le denim se comporte aussi comme un neutre."),
             ("Peut-on associer deux couleurs vives ?", "Oui, c’est le principe du color block. Choisissez des couleurs d’intensité proche et laissez le reste de la tenue neutre."),
             ("Faut-il assortir ses chaussures à son sac ?", "Ce n’est plus obligatoire. Il suffit que leurs couleurs appartiennent à la même famille ou rappellent une autre pièce de la tenue.")],
    ),
    t2=dict(
        title="Test de style : quel est mon style vestimentaire ?",
        desc="Répondez à six questions pour découvrir votre esthétique : old money, streetwear, minimaliste, bohème, Y2K, preppy, scandinave, dark academia et plus.",
        h1="Quel est mon style ?",
        intro="Six questions sur vos goûts, vos journées et vos pièces préférées. Choisissez la réponse qui vous ressemble le plus : le test vous indique l’esthétique la plus proche et le guide pour la construire.",
        btn="Voir mon style", result="Votre style", read="Lire le guide du style", retake="Refaire le test",
        qs=[("weekend", "Un samedi idéal, c’est plutôt…",
             [("Un brunch, puis une expo dans une galerie", "old-money"),
              ("Un drop de baskets et un café avec les potes", "streetwear"),
              ("Une balade en forêt, puis un plaid et un thé", "scandinavian"),
              ("Un cours de yoga, puis le marché", "athleisure")]),
            ("piece", "La pièce que vous rachèteriez les yeux fermés :",
             [("Un pull col roulé en maille fine", "minimalist"),
              ("Une robe longue fluide à imprimé", "boho"),
              ("Un blazer en tweed ou en velours côtelé", "dark-academia"),
              ("Une chemise Oxford bien repassée", "preppy")]),
            ("colors", "Votre palette de couleurs préférée :",
             [("Rose bonbon, argent et bleu ciel", "y2k"),
              ("Blanc, bleu marine et sable", "coastal-style"),
              ("Crème, camel et bleu marine", "old-money"),
              ("Noir, blanc et une couleur flashy", "streetwear")]),
            ("fabric", "La matière qui vous attire le plus :",
             [("Le lin froissé", "coastal-style"),
              ("Le crochet et la dentelle", "boho"),
              ("Le jersey technique qui bouge avec vous", "athleisure"),
              ("La laine bouillie et le coton épais", "scandinavian")]),
            ("shoes", "Vos chaussures du quotidien :",
             [("Des mocassins en cuir", "preppy"),
              ("Des baskets plateformes ou des mules à talons fins", "y2k"),
              ("Des bottines Chelsea ou des derbies patinés", "dark-academia"),
              ("Des baskets blanches tout simples", "minimalist")]),
            ("mood", "On vous décrit le plus souvent comme…",
             [("Discret(e) et élégant(e)", "minimalist"),
              ("Rêveur(se) et libre", "boho"),
              ("Joueur(se) et un peu nostalgique", "y2k"),
              ("Toujours en mouvement", "athleisure")])],
        body="""<h2>Comment trouver son esthétique</h2>
<p>Un style vestimentaire n’est pas une case dans laquelle il faudrait entrer. Les esthétiques (old money, streetwear, bohème…) servent surtout de <b>vocabulaire</b> : elles mettent des mots sur ce qui vous attire, ce qui vous aide ensuite à acheter moins et mieux. La plupart des gens se reconnaissent dans deux ou trois styles à la fois, et c’est très bien.</p>
<h3>Partez de ce que vous portez déjà</h3>
<p>Ouvrez votre armoire et sortez les cinq pièces que vous portez le plus. Notez leurs couleurs, leurs matières et leur coupe (ajustée, ample, structurée, fluide). Vos vrais goûts sont souvent là, plus que dans les tenues que vous admirez sur les réseaux.</p>
<h3>Faites un tableau d’inspiration</h3>
<p>Rassemblez une vingtaine d’images de tenues qui vous plaisent, sans réfléchir. Puis cherchez les points communs : une palette, une silhouette, un type de chaussures. Si les mêmes éléments reviennent, vous tenez votre style.</p>
<h3>Pensez à votre quotidien</h3>
<p>Un style doit vivre avec vous : trajet à vélo, bureau, enfants, climat. Le dark academia en tweed ne convient pas à tout le monde en juillet ; l’athleisure peut se décliner pour le travail. Adaptez l’esthétique, pas votre vie.</p>
<h3>Testez avant d’acheter</h3>
<p>Une fois votre résultat obtenu, lisez le guide du style : il liste les pièces clés et les erreurs à éviter. Pour voir si une pièce emblématique vous va, importez votre photo dans Fashion Try On puis la photo d’un vêtement dans ce style à l’étape 2 : l’app change le vêtement sur votre photo. Il n’y a pas de filtre « style » dans l’app, c’est le vêtement choisi qui crée le look.</p>
<h3>Mélangez les styles</h3>
<p>Si le test hésite entre deux résultats, c’est souvent le signe d’un style hybride : minimaliste et scandinave, preppy et old money, bohème et bord de mer. Gardez la palette de l’un et les pièces fortes de l’autre ; c’est ainsi qu’un style devient vraiment personnel.</p>
<p>Refaites le test dans quelques mois : les goûts évoluent, et c’est normal.</p>""",
        faq=[("Comment savoir quel est mon style vestimentaire ?", "Observez les pièces que vous portez le plus, rassemblez des images de tenues qui vous plaisent et cherchez les points communs : couleurs, matières, silhouettes. Ce test donne un premier point de départ."),
             ("Peut-on avoir plusieurs styles ?", "Oui. Beaucoup de garde-robes mélangent deux esthétiques, par exemple minimaliste et scandinave, ou preppy et old money."),
             ("Mes réponses au test sont-elles envoyées quelque part ?", "Non. Le test fonctionne dans votre navigateur ; aucune photo n’est demandée.")],
    ),
    disclaimer="Les résultats sont des images générées par IA : le vêtement peut différer légèrement du vrai. À utiliser pour s’amuser et s’inspirer.",
    not_found=("Page introuvable", "Cette page n’existe pas. Essayez nos guides de styles ou l’outil pour associer les couleurs."),
)
