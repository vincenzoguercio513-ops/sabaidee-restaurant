"""Génère carte.html à partir des données de la carte ci-dessous.

Usage :  python tools/build_menu.py
Modifiez MENU (prix, plats, descriptions) puis relancez le script : carte.html est réécrit.
Source : carte officielle publiée sur Instagram (@sabai_dee77), septembre 2026.

Chaque plat : (nom, nom lao/thaï ou None, description, prix, étiquettes)
  - prix : nombre (en €), texte libre ("2,50 / 5") ou None (« Prix au restaurant »)
  - étiquettes : "lao" (recette traditionnelle laotienne), "veg" (végétarien)
Une catégorie peut avoir des photos (colonne de droite) et une citation.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

NEM_DESC = "Servis avec feuille de salade, menthe et sauce nem"

MENU = [
    {
        "id": "entrees", "title": "Entrées",
        "items": [
            ("Nem au poulet", None, f"4 pièces. {NEM_DESC}", 5.5, []),
            ("Nem aux crevettes", None, f"4 pièces. {NEM_DESC}", 6, []),
            ("Nem aux légumes", None, f"4 pièces. {NEM_DESC}", 5, ["veg"]),
            ("Gyoza au poulet", None, "5 pièces, sauce soja", 5.5, []),
            ("Poulet satay", None, "2 brochettes, sauce satay", 7.5, []),
        ],
    },
    {
        "id": "salades", "title": "Salades",
        "photos": [("plateau-papaye.webp", "Salade de papaye verte et ses accompagnements")],
        "quote": "Fraîcheur & piquant",
        "items": [
            ("Salade de papaye", "Tam mak houng", "Papaye verte, tomate, citron vert, sauce poisson, couenne de porc frite", 12, ["lao"]),
            ("Salade de riz lao", "Nem tha deua", "Riz frit, échalote, nem chua, citron vert, coriandre, ciboulette, feuilles de salade et menthe", 13, ["lao"]),
            ("Salade lao Sabaidee", None, "Salade, tomate, concombre, coriandre, œuf, sauce salade lao", 12, ["lao"]),
            ("Salade de crevettes", "Yam koung", "Salade, tomate, crevettes, oignon, ciboulette, coriandre, sauce spéciale", 12, []),
            ("Salade de poulet frit", None, "Salade, tomate, carotte, beignets de poulet, graines de sésame, sauce carotte", 12, []),
        ],
    },
    {
        "id": "aperitifs", "title": "Apéritifs Sabaidee",
        "intro": "Les petites assiettes de la table lao, à partager avec un panier de riz gluant.",
        "items": [
            ("Salade de bœuf", "Laab seen", "Bœuf, échalote, riz grillé, citron vert, coriandre, ciboulette, menthe", 13, ["lao"]),
            ("Saucisse lao", None, "2 saucisses de porc, sauce tomate lao jeo mak len", 10, ["lao"]),
            ("Bœuf séché", "Neua ded diew", "Bœuf séché à la façon laotienne", 13, ["lao"]),
            ("Crevettes crues", "Kung sae nam pa", "Sauce verte, ail, piment", 18, ["lao"]),
            ("Crevettes Sabaidee", None, "Crevettes frites et sautées, ail et piment frits", 13, []),
            ("Ailes de poulet frit Sabaidee", None, "Marinées, ail et piment frits", 13, []),
            ("Ailes de poulet frit classique", None, "Marinées", 12, []),
        ],
    },
    {
        "id": "specialites", "title": "Spécialités",
        "intro": "Les signatures de la maison.",
        "photos": [
            ("tigre-qui-pleure.webp", "Tigre qui pleure : entrecôte tranchée, bol de riz et sauces"),
            ("poisson-du-jardin.webp", "Poisson du jardin : filet de bar frit à la citronnelle"),
        ],
        "quote": "Des saveurs authentiques, un voyage inoubliable",
        "items": [
            ("Tigre qui pleure", None, "Bol de riz, entrecôte, sauce tamarin, sauce piment maison", 25, []),
            ("Plateau Ping Kai", None, "Cuisse de poulet grillée, salade de papaye, kaolam (riz au bambou), sauce tomate lao jeo mak len", 22, ["lao"]),
            ("Poisson du jardin", None, "Filet de bar frit, citronnelle, ciboulette, noix de cajou, sauce du jardin", 20, []),
            ("Plateau salade de papaye", None, "À partager : papaye verte, pad thaï, vermicelles, saucisse lao, bœuf séché, couenne de porc frite, pâté de porc, poulet frit, porc séché", 35, ["lao"]),
            ("Mok pa bar", None, "Bar aux herbes aromatiques cuit à la vapeur en feuille de banane", 12, ["lao"]),
            ("Mok kai", None, "Poulet aux herbes aromatiques cuit à la vapeur en feuille de banane", 11, ["lao"]),
        ],
    },
    {
        "id": "pad-thai", "title": "Pad Thaï",
        "intro": "Pâtes de riz, sauce tamarin, soja, cacahuètes, ciboulette, coriandre.",
        "photos": [("pad-thai.webp", "Pad thaï aux crevettes, cacahuètes et citron vert")],
        "quote": "Un classique aux mille saveurs",
        "items": [
            ("Pad thaï spécial", None, "Crevettes, seiche, omelette", 18, []),
            ("Pad thaï au poulet", None, "", 14, []),
            ("Pad thaï aux crevettes", None, "", 15, []),
            ("Pad thaï au bœuf", None, "", 15, []),
            ("Pad thaï veggi", None, "Légumes, tofu, œuf", 13, ["veg"]),
        ],
    },
    {
        "id": "phad-ka-phao", "title": "Phad Ka Phao",
        "intro": "Bol de riz, sauté à la sauce basilic, feuilles de basilic.",
        "photos": [("riz-crevettes.webp", "Bol de riz et crevettes sautées")],
        "items": [
            ("Phad ka phao au poulet", None, "", 14, []),
            ("Phad ka phao aux crevettes", None, "", 15, []),
            ("Phad ka phao au porc", None, "", 15, []),
            ("Phad ka phao au tofu", None, "Tofu frit", 13, ["veg"]),
        ],
    },
    {
        "id": "khao-phad", "title": "Khao Phad",
        "intro": "Le riz sauté au wok.",
        "items": [
            ("Khao phad ananas poulet", None, "Riz sauté au curry jaune, ananas, œuf, ciboulette, coriandre, noix de cajou", 16, []),
            ("Khao phad ananas crevettes", None, "Riz sauté au curry jaune, ananas, œuf, ciboulette, coriandre, noix de cajou", 17, []),
            ("Khao phad au poulet", None, "Riz sauté, œuf, kai lan, ciboulette, coriandre", 14, []),
            ("Khao phad aux crevettes", None, "Riz sauté, œuf, kai lan, ciboulette, coriandre", 15, []),
        ],
    },
    {
        "id": "bo-bun", "title": "Bo Bun",
        "intro": "Citronnelle, vermicelles, salade, menthe, concombre, soja, carottes saumurées, cacahuètes.",
        "photos": [("bo-bun.webp", "Bo bun au bœuf, herbes fraîches et nems")],
        "items": [
            ("Bo bun au poulet", None, "", 14, []),
            ("Bo bun aux crevettes", None, "", 15, []),
            ("Bo bun au bœuf", None, "", 15, []),
            ("Bo bun veggi", None, "Tofu", 13, ["veg"]),
        ],
    },
    {
        "id": "plats-du-chef", "title": "Plats du chef",
        "photos": [("loc-lac.webp", "Loc lac laotien : bœuf sauté, riz et œuf")],
        "quote": "Une cuisine traditionnelle, préparée avec passion",
        "items": [
            ("Loc lac laotien", None, "Riz blanc, bœuf, œuf, tomate, oignons", 15, ["lao"]),
            ("Loc lac laotien au riz rouge", None, "Riz rouge, bœuf, œuf, tomate, oignons", 18, ["lao"]),
            ("Riz poulet caramel", None, "Poulet croustillant sauté au caramel", 14, []),
            ("Porc croustillant Sabaidee", None, "Ail et piment frits", 15, []),
            ("Phad curry au poulet", None, "Sauté à la sauce curry et œuf, oignon, ciboulette, coriandre", 14, []),
            ("Phad curry aux crevettes", None, "Sauté à la sauce curry et œuf, oignon, ciboulette, coriandre", 15, []),
            ("Riz au poulet pané frit", None, "Sauce carotte", 14, []),
        ],
    },
    {
        "id": "currys", "title": "Currys",
        "intro": "Au lait de coco. Currys rouge et vert : aubergine thaï, haricots verts, bambou, basilic.",
        "photos": [("curry-rouge-poulet.webp", "Curry rouge au poulet et lait de coco")],
        "items": [
            ("Massaman au poulet", None, "Avec riz. Lait de coco, pomme de terre, carotte", 16, []),
            ("Panaeng aux crevettes", None, "Avec riz. Lait de coco, crevettes frites", 16, []),
            ("Curry rouge au poulet", None, "Avec bol de riz", 15, []),
            ("Curry vert au poulet", None, "Avec bol de riz", 15, []),
            ("Curry rouge aux crevettes", None, "Avec bol de riz", 16, []),
            ("Curry vert aux crevettes", None, "Avec bol de riz", 16, []),
        ],
    },
    {
        "id": "soupes", "title": "Soupes",
        "photos": [("tom-yam-koung.webp", "Soupe tom yam koung aux crevettes")],
        "items": [
            ("Soupe tom yam koung", None, "Tamarin, crevettes, lait de coco, champignons lao", 13, []),
            ("Soupe de raviolis aux crevettes", None, "Bouillon de poulet, raviolis aux crevettes et au porc", 13, []),
        ],
    },
    {
        "id": "pasta", "title": "Pasta du chef",
        "intro": "Quand le wok rencontre les spaghettis.",
        "items": [
            ("Spaghetti kee mao au poulet", None, "Sauce basilic, feuilles de basilic", 14, []),
            ("Spaghetti kee mao aux crevettes", None, "Sauce basilic, feuilles de basilic", 15, []),
            ("Spaghetti tom yam au poulet", None, "", 14, []),
            ("Spaghetti tom yam aux crevettes", None, "", 15, []),
        ],
    },
    {
        "id": "accompagnements", "title": "Accompagnements", "compact": True,
        "items": [
            ("Riz gluant", "Khao niao", "Servi dans son panier en bambou", 3, ["lao", "veg"]),
            ("Riz nature", None, "", 3, ["veg"]),
            ("Riz rouge", None, "Riz sauté sauce tomate, œuf", 4, []),
            ("Supplément riz rouge", None, "", 3, []),
            ("Nouilles sautées", None, "Œuf, légumes", 7, []),
            ("Légumes sautés", None, "Chou chinois, brocoli, carottes, oignon, tofu", 10, ["veg"]),
        ],
    },
    {
        "id": "desserts", "title": "Desserts",
        "photos": [("mangue-riz-gluant.webp", "Riz gluant à la mangue")],
        "quote": "Pour finir en douceur",
        "items": [
            ("Riz gluant à la mangue", None, "", 9, ["lao", "veg"]),
            ("Trois couleurs", None, "", 6, []),
            ("Perles de tapioca", None, "Lait de coco et morceaux de mangue", 7, ["veg"]),
            ("Nem à la banane", None, "Avec une boule de glace vanille", 6, []),
            ("Roti à la banane", None, "Avec une boule de glace coco", 8, []),
            ("Glaces, 2 boules", None, "Vanille, coco, chocolat, fraise, citron", 5, []),
        ],
    },
    {
        "id": "boissons", "title": "Boissons", "compact": True,
        "groups": [
            ("Fraîches", [
                ("Coco frais", None, "", 6, []),
                ("Café au lait glacé", "Café nom yen", "", 8, []),
                ("Thé glacé", None, "", 6, []),
                ("Coca, Coca zéro, Orangina, Sprite", None, "33 cl", 3.5, []),
                ("Jus de litchi, jus de coco", None, "33 cl", 3.5, []),
                ("Fuze tea", None, "33 cl", 3.5, []),
                ("Oishi green tea ou black tea", None, "Miel citron, 50 cl", 4, []),
                ("Eau plate ou pétillante", None, "50 cl / 1 L", "2,50 / 5", []),
            ]),
            ("Mocktails", [
                ("Virgin Sabaidee", None, "Le cocktail sans alcool de la maison", 6, []),
                ("Virgin mojito", None, "", 7, []),
            ]),
            ("Chaudes", [
                ("Thé lao", None, "", 5, ["lao"]),
                ("Thé", None, "", 4, []),
                ("Expresso", None, "", 2.5, []),
                ("Café allongé", None, "", 3.5, []),
                ("Café noisette", None, "", 4, []),
            ]),
        ],
    },
]

TAGS = {
    "lao": '<span class="tag tag--lao" title="Recette traditionnelle laotienne">Lao</span>',
    "veg": '<span class="tag tag--veg" title="Végétarien">Végé</span>',
}
TAG_WORDS = {"lao": "lao laotien", "veg": "vegetarien vege veggie"}


BASE = "https://sabaidee-restaurant.onrender.com"


def menu_jsonld():
    """Balisage Schema.org Menu (carte, rubriques, plats, prix)."""
    def items_of(sec):
        if sec.get("groups"):
            return [it for _, items in sec["groups"] for it in items]
        return sec["items"]

    sections = []
    for sec in MENU:
        items = []
        for name, local, desc, p, tags in items_of(sec):
            item = {"@type": "MenuItem", "name": name + (f" ({local})" if local else "")}
            if desc:
                item["description"] = desc
            if isinstance(p, (int, float)):
                item["offers"] = {"@type": "Offer", "price": f"{p:.2f}", "priceCurrency": "EUR"}
            if "veg" in tags:
                item["suitableForDiet"] = "https://schema.org/VegetarianDiet"
            items.append(item)
        sections.append({"@type": "MenuSection", "name": sec["title"], "hasMenuItem": items})
    data = {
        "@context": "https://schema.org",
        "@type": "Menu",
        "@id": BASE + "/carte.html#menu",
        "name": "La carte de Sa Bai Dee",
        "inLanguage": "fr",
        "url": BASE + "/carte.html",
        "hasMenuSection": sections,
        "mainEntityOfPage": BASE + "/carte.html",
        "about": {"@type": "Restaurant", "@id": BASE + "/#restaurant", "name": "Sa Bai Dee"},
    }
    return '  <script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=1) + "\n  </script>"


def price(p):
    if p is None:
        return '<span class="menu-item__price">Prix au restaurant</span>'
    if isinstance(p, str):
        txt = p
    else:
        txt = f"{p:.2f}".replace(".", ",").replace(",00", "")
    return f'<span class="menu-item__price">{txt}&nbsp;€</span>'


def item_html(name, local, desc, p, tags):
    local_html = f' <i lang="lo-Latn">({escape(local)})</i>' if local else ""
    tags_html = "".join(TAGS[t] for t in tags)
    desc_html = f'\n              <p class="menu-item__desc">{escape(desc)}</p>' if desc else ""
    search = escape(" ".join([name, local or "", desc] + [TAG_WORDS[t] for t in tags]).lower())
    return f'''            <li class="menu-item" data-search="{search}">
              <div class="menu-item__row"><span class="menu-item__name">{escape(name)}{local_html}{tags_html}</span><span class="menu-item__dots" aria-hidden="true"></span>{price(p)}</div>{desc_html}
            </li>'''


def list_html(items, compact):
    cls = "menu-list menu-list--compact" if compact else "menu-list"
    body = "\n".join(item_html(*it) for it in items)
    return f'''          <ul class="{cls}">
{body}
          </ul>'''


def section_html(sec):
    compact = sec.get("compact", False)
    intro = f'\n        <p class="menu-section__intro">{escape(sec["intro"])}</p>' if sec.get("intro") else ""
    if sec.get("groups"):
        lists = "\n".join(
            f'          <div>\n          <h3 class="menu-group">{escape(g)}</h3>\n' + list_html(items, compact) + '\n          </div>'
            for g, items in sec["groups"]
        )
        lists = f'        <div class="menu-groups">\n{lists}\n        </div>'
    else:
        lists = list_html(sec["items"], compact)

    photos = sec.get("photos", [])
    if photos:
        imgs = "\n".join(
            f'          <figure class="arch"><img src="assets/img/{f}" alt="{escape(alt)}" width="600" height="800" loading="lazy"></figure>'
            for f, alt in photos
        )
        quote = f'\n          <p class="menu-aside__quote script">{escape(sec["quote"])}</p>' if sec.get("quote") else ""
        body = f'''      <div class="menu-body">
        <div>
{lists}
        </div>
        <aside class="menu-aside">
{imgs}{quote}
        </aside>
      </div>'''
    else:
        body = f'''      <div class="menu-body menu-body--full">
        <div>
{lists}
        </div>
      </div>'''

    return f'''      <section class="menu-section" id="{sec["id"]}" aria-labelledby="t-{sec["id"]}" data-menu-section>
        <div class="menu-section__head">
          <img class="fl" src="assets/img/frangipani.svg" alt="">
          <h2 class="menu-section__title" id="t-{sec["id"]}">{escape(sec["title"])}</h2>
        </div>{intro}
{body}
      </section>'''


def count_items(sec):
    if sec.get("groups"):
        return sum(len(items) for _, items in sec["groups"])
    return len(sec["items"])


def main():
    nav = "\n".join(
        f'          <li><a href="#{s["id"]}">{escape(s["title"])}</a></li>' for s in MENU
    )
    sections = "\n\n".join(section_html(s) for s in MENU)
    tpl = (ROOT / "tools" / "carte.template.html").read_text(encoding="utf-8")
    out = tpl.replace("{{MENU_NAV}}", nav).replace("{{MENU_SECTIONS}}", sections).replace("{{MENU_JSONLD}}", menu_jsonld())
    (ROOT / "carte.html").write_text(out, encoding="utf-8")
    count = sum(count_items(s) for s in MENU)
    print(f"carte.html généré : {len(MENU)} catégories, {count} plats et boissons")


if __name__ == "__main__":
    main()
