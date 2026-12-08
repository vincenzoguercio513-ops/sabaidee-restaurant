# Sabaidee — site du restaurant

Site statique du restaurant **Sa Bai Dee** (ສະບາຍດີ), cuisine du Laos,
71 avenue Charles Rouxel, 77340 Pontault-Combault. Ouvert du mardi au dimanche,
12h–14h30 et 19h–22h30.

Identité visuelle : noir et or, emblème au panier de riz gluant (tip khao), fleur de
frangipanier (dok champa), stupa That Luang. Typographies Cormorant Garamond, Montserrat,
Arvo (logotype) et Great Vibes (accroches).

- `index.html` : accueil (la maison, incontournables, formules, le lieu, avis, horaires, accès)
- `carte.html` : la carte complète, avec catégories, recherche et version imprimable
- `assets/` : styles, scripts, icônes et photos (WebP)

Aucune dépendance, aucun build : HTML, CSS et JavaScript natifs.

## Modifier la carte

Les plats et les prix sont dans `tools/build_menu.py` (liste `MENU`).
Après modification :

```bash
python tools/build_menu.py
```

`carte.html` est régénéré à partir de `tools/carte.template.html`.
Les prix viennent de la carte publiée sur Instagram (septembre 2026). Un prix laissé à `None` s'affiche « Prix au restaurant ».

## Lancer en local

```bash
python -m http.server 8000
```

Puis ouvrir http://localhost:8000.

## Hébergement

Déployé sur [Render](https://render.com) en site statique (plan gratuit), voir `render.yaml`.
Chaque push sur `main` redéploie automatiquement le site.
