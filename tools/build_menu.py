"""Génère carte.html à partir des données de la carte ci-dessous.

Usage :  python tools/build_menu.py
Modifiez MENU (prix, plats, descriptions) puis relancez le script : carte.html est réécrit.
Un prix à None affiche « Prix au restaurant ».
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (nom, nom lao/thaï ou None, description, prix en € ou None, badges)
# badges possibles : "star" (signature), "veg" (végétarien), "share" (à partager)
MENU = [
    {
        "id": "entrees", "title": "Entrées", "kicker": "Pour commencer",
        "photos": ["bo-bun.webp"],
        "items": [
            ("Nem au poulet", None, "4 pièces, servies avec feuilles de salade, menthe et sauce nem", 5.5, []),
            ("Nem aux crevettes", None, "4 pièces, servies avec feuilles de salade, menthe et sauce nem", 6, []),
            ("Nem aux légumes", None, "4 pièces, servies avec feuilles de salade, menthe et sauce nem", 5, ["veg"]),
            ("Gyoza au poulet", None, "5 pièces, sauce soja", 5.5, []),
            ("Satay au poulet", None, "Brochettes de poulet mariné", 7.5, []),
        ],
    },
    {
        "id": "salades", "title": "Salades", "kicker": "Fraîches & pilées",
        "photos": ["plateau-papaye.webp"],
        "items": [
            ("Salade au poulet frit", None, "Salade, tomate, carotte, beignets de poulet, graines de sésame et sauce carotte", 12, []),
            ("Salade de crevettes", "Yam koung", "Salade, tomate, crevettes, oignon, ciboulette, coriandre et sauce spéciale", 12, []),
            ("Salade de papaye", "Tam mak houng", "Papaye verte pilée, tomate, citron vert, sauce poisson, couenne de porc frite", 11, ["star"]),
            ("Salade de riz lao", "Nem tha deua", "Riz frit croustillant, échalote, nem chua, citron vert, coriandre, ciboulette, salade et menthe", 12, ["star"]),
            ("Salade lao Sabaidee", None, "Salade, tomate, carotte, pâté de porc vietnamien, œuf dur, sauce salade lao", 12, []),
        ],
    },
    {
        "id": "aperitifs", "title": "Apéritifs Sabaidee", "kicker": "À grignoter, à partager",
        "photos": [],
        "intro": "Les petites assiettes typiques de la table lao, parfaites avec un panier de riz gluant et une Beer Lao.",
        "items": [
            ("Salade de bœuf", "Laab seen", "Le larb lao : bœuf, citron vert, échalotes, herbes fraîches", None, ["star"]),
            ("Saucisse lao", None, "Saucisse lao parfumée à la citronnelle", None, ["star"]),
            ("Crevettes Sabaidee", None, "Crevettes à la façon de la maison", None, []),
            ("Ailes de poulet frit Sabaidee", None, "Ailes de poulet frites, recette maison", None, []),
            ("Ailes de poulet frit classique", None, "Ailes de poulet frites", None, []),
            ("Bœuf séché", "Neua ded diew", "Bœuf séché au soleil puis frit, à grignoter", None, []),
            ("Crevettes crues", "Kung sae nam pa", "Crevettes crues marinées, sauce pimentée", None, []),
        ],
    },
    {
        "id": "specialites", "title": "Spécialités", "kicker": "Les signatures de la maison",
        "photos": ["tigre-qui-pleure.webp", "poisson-du-jardin.webp"],
        "items": [
            ("Tigre qui pleure", None, "Bol de riz, entrecôte, sauce tamarin, sauce piment maison", 22, ["star"]),
            ("Poisson du jardin", None, "Filet de bar frit, citronnelle, ciboulette, noix de cajou, sauce du jardin", 19, ["star"]),
            ("Plateau salade de papaye", None, "Salade de papaye verte, pad thaï, vermicelles de riz, saucisse lao, bœuf séché, couenne de porc frite, pâté de porc, poulet frit, porc séché", 35, ["share"]),
        ],
    },
    {
        "id": "phad-ka-phao", "title": "Phad Ka Phao", "kicker": "Sauté au basilic thaï",
        "photos": ["riz-crevettes.webp"],
        "intro": "Le grand classique sauté au wok, au basilic sacré et à l'ail, servi avec du riz.",
        "items": [
            ("Phad ka phao au poulet", None, "Poulet sauté au basilic thaï, ail et piment", None, []),
            ("Phad ka phao aux crevettes", None, "Crevettes sautées au basilic thaï, ail et piment", None, []),
            ("Phad ka phao au porc", None, "Porc sauté au basilic thaï, ail et piment", None, []),
            ("Phad ka phao tofu", None, "Tofu sauté au basilic thaï, ail et piment", None, ["veg"]),
        ],
    },
    {
        "id": "bo-bun", "title": "Bo Bun", "kicker": "Vermicelles & herbes",
        "photos": ["bo-bun.webp"],
        "intro": "Vermicelles de riz, crudités, herbes fraîches, cacahuètes et sauce nem.",
        "items": [
            ("Bo bun au poulet", None, "Vermicelles de riz, poulet sauté, crudités et herbes", None, []),
            ("Bo bun aux crevettes", None, "Vermicelles de riz, crevettes sautées, crudités et herbes", None, []),
            ("Bo bun au bœuf", None, "Vermicelles de riz, bœuf sauté, crudités et herbes", None, ["star"]),
            ("Bo bun veggi", None, "Vermicelles de riz, légumes, crudités et herbes", None, ["veg"]),
        ],
    },
    {
        "id": "pad-thai", "title": "Pad Thaï", "kicker": "Nouilles sautées au tamarin",
        "photos": ["pad-thai.webp"],
        "items": [
            ("Pad thaï spécial", None, "Pâtes de riz, crevettes, seiche, omelette, sauce tamarin, soja, cacahuètes, ciboulette, coriandre", 17, ["star"]),
            ("Pad thaï au poulet", None, "Pâtes de riz, poulet, œuf, sauce tamarin, soja, cacahuètes, ciboulette, coriandre", 13, []),
            ("Pad thaï aux crevettes", None, "Pâtes de riz, crevettes, œuf, sauce tamarin, soja, cacahuètes, ciboulette, coriandre", 14, []),
            ("Pad thaï au bœuf", None, "Pâtes de riz, bœuf, œuf, sauce tamarin, soja, cacahuètes, ciboulette, coriandre", 14, []),
            ("Pad thaï veggi", None, "Pâtes de riz, légumes, tofu, œuf, sauce tamarin, soja, cacahuètes, ciboulette, coriandre", 12, ["veg"]),
        ],
    },
    {
        "id": "khao-phad", "title": "Khao Phad", "kicker": "Riz sauté au wok",
        "photos": [],
        "items": [
            ("Khao phad au poulet", None, "Riz sauté, poulet, œuf, kai lan (brocoli chinois), ciboulette, coriandre", 13, []),
            ("Khao phad aux crevettes", None, "Riz sauté, crevettes, œuf, kai lan (brocoli chinois), ciboulette, coriandre", 14, []),
        ],
    },
    {
        "id": "sautes", "title": "Plats sautés du chef", "kicker": "Servis avec riz blanc",
        "photos": ["loc-lac.webp"],
        "items": [
            ("Loc lac laotien", None, "Riz blanc, bœuf, œuf, tomate, oignons", 14, ["star"]),
            ("Porc croustillant Sabaidee", None, "Riz blanc, porc croustillant, ail et piment frits", 14, []),
            ("Phad curry au poulet", None, "Riz blanc, poulet sauté à la sauce curry et œuf, oignon, ciboulette, coriandre", 13, []),
            ("Phad curry aux crevettes", None, "Riz blanc, crevettes sautées à la sauce curry et œuf, oignon, ciboulette, coriandre", 14, []),
        ],
    },
    {
        "id": "pasta", "title": "Pasta du chef", "kicker": "Le wok rencontre les spaghettis",
        "photos": [],
        "items": [
            ("Spaghetti kee mao au poulet", None, "Spaghettis sautés à la sauce basilic, poulet et feuilles de basilic", 13, []),
            ("Spaghetti kee mao aux crevettes", None, "Spaghettis sautés à la sauce basilic, crevettes et feuilles de basilic", 14, []),
            ("Spaghetti tom yam poulet", None, "Spaghettis sautés à la sauce tom yam, poulet", 13, []),
            ("Spaghetti tom yam crevettes", None, "Spaghettis sautés à la sauce tom yam, crevettes", 14, []),
        ],
    },
    {
        "id": "soupes", "title": "Soupes & currys", "kicker": "Au lait de coco",
        "photos": ["curry-rouge-poulet.webp", "tom-yam-koung.webp"],
        "items": [
            ("Curry rouge au poulet", None, "Avec bol de riz. Curry rouge, poulet, lait de coco, aubergine thaï, haricots verts, bambou, basilic", 14, []),
            ("Curry vert au poulet", None, "Avec bol de riz. Curry vert, poulet, lait de coco, aubergine thaï, haricots verts, bambou, basilic", 14, ["star"]),
            ("Curry rouge aux crevettes", None, "Avec bol de riz. Curry rouge, crevettes, lait de coco, aubergine thaï, haricots verts, bambou, basilic", 15, []),
            ("Curry vert aux crevettes", None, "Avec bol de riz. Curry vert, crevettes, lait de coco, aubergine thaï, haricots verts, bambou, basilic", 15, []),
            ("Soupe tom yam koung", None, "Soupe au tamarin, crevettes, lait de coco, champignons lao", 12, ["star"]),
        ],
    },
    {
        "id": "enfant", "title": "Menu enfant", "kicker": "Pour les petits gourmands",
        "photos": [],
        "items": [
            ("Pad thaï au poulet", None, "Portion enfant", None, []),
            ("Nouilles sautées au poulet", None, "Portion enfant", None, []),
            ("Riz sauté au poulet", None, "Portion enfant", None, []),
            ("Riz et poulet pané frit", None, "Portion enfant", None, []),
        ],
    },
    {
        "id": "accompagnements", "title": "Accompagnements", "kicker": "Pour compléter",
        "photos": [],
        "items": [
            ("Riz nature", None, "", None, ["veg"]),
            ("Riz gluant", "Khao niao", "Servi dans son panier en bambou", None, ["veg"]),
            ("Riz rouge", None, "", None, ["veg"]),
            ("Riz sauté à la sauce tomate, œuf", None, "", None, []),
            ("Nouilles sautées", None, "", None, []),
            ("Nouilles sautées, œuf, légumes", None, "", None, []),
            ("Légumes sautés", None, "", None, ["veg"]),
        ],
    },
    {
        "id": "desserts", "title": "Desserts & boissons", "kicker": "Pour finir en douceur",
        "photos": ["mangue-riz-gluant.webp"],
        "intro": "Desserts traditionnels lao selon l'arrivage, à découvrir sur place.",
        "items": [
            ("Mangue riz gluant", None, "Mangue fraîche, riz gluant au lait de coco, sésame noir", None, ["star"]),
            ("Desserts lao traditionnels", None, "Selon la saison, demandez la sélection du moment", None, []),
            ("Thé glacé", None, "", None, []),
            ("Beer Lao", None, "La bière nationale du Laos", None, []),
            ("Vins & champagne", None, "Une petite sélection pour accompagner le repas", None, []),
        ],
    },
]

BADGES = {
    "star": ('<span class="badge badge--star">Signature</span>'),
    "veg": ('<span class="badge badge--veg">Végétarien</span>'),
    "share": ('<span class="badge">À partager</span>'),
}


def price(p):
    if p is None:
        return '<span class="menu-item__price menu-item__price--na">Prix au restaurant</span>'
    txt = f"{p:.2f}".replace(".", ",").replace(",00", "")
    return f'<span class="menu-item__price">{txt}&nbsp;€</span>'


def item_html(name, local, desc, p, badges):
    local_html = f' <i lang="lo-Latn">· {escape(local)}</i>' if local else ""
    desc_html = f'\n            <p class="menu-item__desc">{escape(desc)}</p>' if desc else ""
    badges_html = ""
    if badges:
        badges_html = '\n            <div class="menu-item__badges">' + "".join(BADGES[b] for b in badges) + "</div>"
    search = escape(" ".join([name, local or "", desc]).lower())
    return f'''          <li class="menu-item" data-search="{search}">
            <div class="menu-item__row"><span class="menu-item__name">{escape(name)}{local_html}</span><span class="menu-item__dots" aria-hidden="true"></span>{price(p)}</div>{desc_html}{badges_html}
          </li>'''


def section_html(sec):
    photos = ""
    if sec["photos"]:
        imgs = "".join(
            f'<img src="assets/img/{ph}" alt="" width="120" height="120" loading="lazy">' for ph in sec["photos"]
        )
        photos = f'\n        <div class="menu-section__photos" aria-hidden="true">{imgs}</div>'
    intro = f'\n          <p class="menu-section__intro">{escape(sec["intro"])}</p>' if sec.get("intro") else ""
    items = "\n".join(item_html(*it) for it in sec["items"])
    return f'''    <section class="menu-section" id="{sec["id"]}" aria-labelledby="t-{sec["id"]}" data-menu-section>
      <div class="menu-section__head">
        <div>
          <h2 class="menu-section__title" id="t-{sec["id"]}"><small>{escape(sec["kicker"])}</small>{escape(sec["title"])}</h2>{intro}
        </div>{photos}
      </div>
      <ul class="menu-list">
{items}
      </ul>
    </section>'''


def main():
    nav = "\n".join(
        f'          <li><a href="#{s["id"]}">{escape(s["title"])}</a></li>' for s in MENU
    )
    sections = "\n\n".join(section_html(s) for s in MENU)
    tpl = (ROOT / "tools" / "carte.template.html").read_text(encoding="utf-8")
    out = tpl.replace("{{MENU_NAV}}", nav).replace("{{MENU_SECTIONS}}", sections)
    (ROOT / "carte.html").write_text(out, encoding="utf-8")
    count = sum(len(s["items"]) for s in MENU)
    print(f"carte.html généré : {len(MENU)} catégories, {count} plats")


if __name__ == "__main__":
    main()
