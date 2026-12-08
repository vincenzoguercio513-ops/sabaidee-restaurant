# Sabaidee — site du restaurant

Site statique du restaurant **Sabaidee** (ສະບາຍດີ), cuisine laotienne et thaïlandaise,
71 avenue Charles Rouxel, 77340 Pontault-Combault.

- `index.html` : accueil (histoire, spécialités, culture lao, galerie, avis, horaires, accès)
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
Un prix laissé à `None` s'affiche « Prix au restaurant ».

## Lancer en local

```bash
python -m http.server 8000
```

Puis ouvrir http://localhost:8000.

## Hébergement

Déployé sur [Render](https://render.com) en site statique (plan gratuit), voir `render.yaml`.
Chaque push sur `main` redéploie automatiquement le site.
