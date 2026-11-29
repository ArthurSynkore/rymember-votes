# Compteur — propositions (chat « logos »)

## Ce que teste ce lot
Plan `compteur` (scène `scenes/compteur.js`, fiche `catalogue/plans/compteur.json`) : n'importe quel nombre (entier ou décimal,
préfixe, suffixe, légende), tenu dans le cadre quelle que soit sa longueur. seul le style varie dans ce lot (halo, pastille, géant, rouleaux ; 2 exemplaires chacun, marque Discord) ; autres réglages : fond, placement de légende,
réglages continus : montée (0,5–1,4 s), taille, intensité du halo, force de caméra.
Contenu : celui du plan `compteur` (`textes.compteur_prefixe / compteur_valeur / compteur_suffixe`), ou 98 par défaut.

## Ce que j'ajouterais ensuite
1. **Compteur à décompte** (Shipper 14,3 s, n° 11) : la valeur DESCEND (45 → 1) puis coupe sur un mot seul ; aujourd'hui seule la montée existe.
2. **Pièces / objets qui tombent sur le nombre** (Shipper « millions ») et **portraits posés sur le nombre géant** (Elevia « 20 bêta testeurs ») :
   le style `geant` est la base, il manque les objets du kit (photos, icônes) qui s'y posent.
3. **Frise de mois + compteur de pertes** (Looweb, Vixaldigital) : le nombre monte pendant que la caméra glisse sur une frise.
4. **Chiffres en volume traversés par la caméra** (`vixal_annees`, déjà dans le moteur) : l'exposer comme 5e style de `compteur`
   au lieu d'un plan à part, pour que les votes se cumulent.
5. **Son** : un tic par valeur affichée (2 images), un impact quand le chiffre se pose — à brancher quand le son sera dans le générateur.
6. **Rouleaux** : style inventé, aucune référence d'agence. S'il est gardé, le confirmer sur une vidéo de `references/` ; sinon l'exclure.

## Ce qui manque encore par rapport aux vidéos d'agence
- `references/catalogue.json` est vide : aucun passage de chiffre n'a été mesuré image par image dans la nouvelle bibliothèque.
  Les sources citées viennent de la Banque de mouvements (10 vidéos, 28 recettes) ; il faut 2 ou 3 passages « chiffre » analysés
  (Shipper 14,3 s, Upster 2,9 s, Elevia 25 s) pour caler la vitesse de défilement et la durée du halo au lieu de les estimer.
- Pas de flou de mouvement par calque sur le nombre qui défile (le rendu floute toute la scène) : les agences floutent le chiffre, pas la légende.
- Les placements « légende avant » ne sont pas toujours parfaitement centrés sur des phrases longues (léger décalage à droite) : à corriger si ce placement est gardé.
- Le fond « accent » est inventé : aucune vidéo d'agence ne pose un chiffre sur un aplat plein de la couleur de marque.

## Recouvrement à trancher
Le chat « réalisateur » traduit aussi F5 (compteur de `mecaniques/lot1/`). Pour éviter deux compteurs : F5 devrait devenir un style
de `compteur` : idéalement `compteur` et `compteur_styles` deviennent UN plan avec deux modèles (le générateur sait tirer un modèle, pas encore `lot_plan.py`) — Pour l'orchestrateur.
- Lots suivants prévus (un réglage chacun) : `fond`, `legende_pos`, `montee`.
