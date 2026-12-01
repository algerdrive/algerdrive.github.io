#!/usr/bin/env python3
"""Génère les guides pour la diaspora dans guide/<slug>/index.html.

Le contenu de chaque guide est dans GUIDES ci-dessous (HTML simple).
À relancer après modification :  python3 scripts/build-guides.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://algerdrive.github.io"
UPDATED = "2026-12-01"
WA = "https://wa.me/213558357411"

CSS = """
:root{--bg:#f3f6f6;--surface:#fff;--ink:#12262a;--muted:#52666a;--line:#d5dfe0;--brand:#0e3b43;--brand-ink:#fff;--signal:#f2c230;--signal-ink:#12262a;color-scheme:light}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#0b1a1d;--surface:#122a2f;--ink:#e8f0f0;--muted:#9db3b6;--line:#244047;--brand:#f2c230;--brand-ink:#12262a;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0b1a1d;--surface:#122a2f;--ink:#e8f0f0;--muted:#9db3b6;--line:#244047;--brand:#f2c230;--brand-ink:#12262a;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 "Figtree",system-ui,sans-serif}
h1,h2,h3{font-family:"Bricolage Grotesque","Figtree",system-ui,sans-serif;line-height:1.12;letter-spacing:-.02em}
a{color:inherit}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}
header{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;align-items:center;padding:18px 0}
.logo{display:flex;align-items:center;gap:10px;font:800 21px "Bricolage Grotesque",sans-serif;text-decoration:none}
.crumbs{font-size:14px;color:var(--muted);margin:6px 0 0}
h1{font-size:clamp(32px,6vw,48px);margin:18px 0 10px}
.upd{font-size:14px;color:var(--muted)}
h2{font-size:clamp(24px,4vw,30px);margin:38px 0 10px}
.short{background:var(--surface);border:2px solid var(--brand);border-radius:14px;padding:16px 18px;margin:18px 0}
li{margin:6px 0}
.btn{display:inline-block;padding:13px 18px;border-radius:10px;background:var(--brand);color:var(--brand-ink);font-weight:700;text-decoration:none}
.btn.alt{background:var(--signal);color:var(--signal-ink)}
.cta{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:20px;margin:40px 0}
.cta h2{margin-top:0}
.src{font-size:14px;color:var(--muted)}
.src a{overflow-wrap:anywhere}
.more{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.more a{display:block;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:14px;text-decoration:none;font-weight:600}
footer{padding:28px 0 40px;color:var(--muted);font-size:15px;border-top:1px solid var(--line);margin-top:30px}
.wa{position:fixed;right:16px;bottom:calc(16px + env(safe-area-inset-bottom,0px));background:#25d366;color:#08331a;font-weight:700;padding:13px 18px;border-radius:999px;text-decoration:none;box-shadow:0 6px 18px rgba(0,0,0,.28)}
"""

GUIDES = [
    {
        "slug": "location-voiture-aeroport-alger",
        "title": "Location voiture aéroport d’Alger : le guide 2027 de la diaspora",
        "h1": "Louer une voiture à l’aéroport d’Alger : le guide pratique pour la diaspora",
        "description": "Louer une voiture à l’aéroport d’Alger Houari Boumediene : quand réserver, documents, terminal d’arrivée, état des lieux, barrages et carburant. Le guide des Algériens de l’étranger.",
        "short": "Réservez 4 à 6 semaines avant l’été ou l’Aïd, préparez permis, passeport et certificat d’hébergement, et donnez votre numéro de vol : la voiture vous attend à la sortie du Terminal Ouest de l’aéroport Houari Boumediene.",
        "body": """
<p>Vous rentrez au pays pour les vacances, l’Aïd ou un mariage ? Avoir une voiture dès l’atterrissage évite la négociation avec les taxis et vous laisse libre de vos déplacements en famille. Voici ce qu’il faut savoir, de la réservation au retour des clés.</p>
<h2>Réservez tôt pour les périodes chargées</h2>
<p>Les voitures partent vite quand la diaspora rentre en même temps. Réservez 4 à 6 semaines à l’avance pour :</p>
<ul>
<li><strong>l’été</strong> : les vacances scolaires commencent en France le samedi 3 juillet 2027 ;</li>
<li><strong>l’Aïd el-Fitr</strong>, attendu vers le 9 ou 10 mars 2027 ;</li>
<li><strong>l’Aïd el-Adha</strong>, attendu vers le 16 ou 17 mai 2027 ;</li>
<li><strong>la saison des mariages</strong>, de mai à septembre.</li>
</ul>
<p>Les dates des Aïds sont des estimations et peuvent varier d’un jour selon l’observation du croissant.</p>
<p>Pour réserver chez Alger Drive, envoyez sur WhatsApp votre nom, vos dates, votre numéro de vol, votre heure d’arrivée et le véhicule choisi. Nous confirmons avant votre départ.</p>
<h2>Les documents à préparer</h2>
<ul>
<li>votre <strong>permis de conduire original</strong>, en cours de validité ;</li>
<li>un <strong>permis international</strong>, recommandé en plus du permis original (voir <a href="/guide/conduire-en-algerie-permis-francais/">notre guide sur le permis</a>) ;</li>
<li>votre <strong>passeport</strong> ;</li>
<li>un <strong>certificat d’hébergement</strong>, justificatif de votre adresse de séjour ;</li>
<li>la <strong>caution</strong> : 150 € chez Alger Drive, restituée au retour si le véhicule est conforme à l’état des lieux.</li>
</ul>
<h2>À l’arrivée : terminal et remise des clés</h2>
<p>Les vols internationaux arrivent au <strong>Terminal Ouest</strong>, aussi appelé Terminal 4. Les vols intérieurs utilisent le Terminal 1.</p>
<p>Chez Alger Drive, la voiture vous est remise gratuitement à la sortie de l’aéroport, avec un contrat et un état des lieux signés ensemble. Si votre vol a du retard, prévenez-nous sur WhatsApp : nous suivons votre arrivée.</p>
<p>L’aéroport est à environ 16 à 20 km du centre d’Alger, soit 20 à 45 minutes de route selon la circulation.</p>
<h2>L’état des lieux : 5 points à vérifier</h2>
<p>Ces conseils valent pour toutes les agences.</p>
<ol>
<li>Photographiez les 4 côtés de la voiture, les jantes et le pare-brise avant de partir.</li>
<li>Vérifiez que chaque rayure déjà présente est notée sur le schéma du contrat.</li>
<li>Notez le kilométrage et le niveau de carburant.</li>
<li>Vérifiez la présence de la roue de secours et du cric.</li>
<li>Assurez-vous que la carte grise et l’attestation d’assurance sont à bord.</li>
</ol>
<h2>Sur la route</h2>
<ul>
<li><strong>Barrages</strong> : les contrôles de police et de gendarmerie sont fréquents à l’entrée des villes. Arrêtez-vous toujours et présentez votre permis, la carte grise et l’attestation d’assurance. Gardez aussi votre passeport et le contrat de location.</li>
<li><strong>Autoroute Est-Ouest</strong> : pas de péage en 2026.</li>
<li><strong>Carburant</strong> : depuis janvier 2026, l’essence est à 47 DA le litre et le gasoil à 31 DA. Chez Alger Drive, la voiture se rend avec le même niveau qu’au départ.</li>
</ul>
<h2>Questions fréquentes</h2>
<h3>Peut-on réserver depuis la France ?</h3>
<p>Oui, tout se fait sur WhatsApp avant votre vol. Vous recevez la confirmation, et la voiture vous attend à l’arrivée.</p>
<h3>Combien coûte une location à Alger ?</h3>
<p>Chez Alger Drive, de 30 € à 45 € par jour selon le véhicule, kilométrage et assurance inclus, avec 10 % de remise dès 7 jours.</p>
<h3>Quel âge faut-il avoir ?</h3>
<p>21 ans minimum, avec 2 ans de permis.</p>
""",
        "sources": [
            ("Vacances scolaires 2027, service-public.gouv.fr", "https://www.service-public.gouv.fr/particuliers/actualites/a15047"),
            ("Date de l’Aïd el-Adha 2027, Mediaterranee", "https://www.mediaterranee.com/guides/aid-el-adha-2027-date-en-france-algerie-maroc-et-tunisie"),
            ("Terminaux de l’aéroport d’Alger, Milesopedia", "https://milesopedia.fr/aeroports/alger/"),
            ("Accès à l’aéroport d’Alger, Cestee", "https://www.cestee.fr/aeroport/alger-alg/acces"),
            ("Prix des carburants 2026, Observ’Algérie", "https://observalgerie.com/2026/01/01/economie/carburants-en-algerie-hausse-surprise-des-prix/"),
            ("Pas de péage sur l’autoroute Est-Ouest, Algérie 360", "https://www.algerie360.com/peage-sur-lautoroute-est-ouest-tebboune-met-fin-aux-speculations/"),
            ("Conseils aux voyageurs Algérie, gouvernement du Canada", "https://travel.gc.ca/destinations/algeria"),
        ],
    },
    {
        "slug": "conduire-en-algerie-permis-francais",
        "title": "Conduire en Algérie avec un permis français : les règles 2027",
        "h1": "Conduire en Algérie avec un permis français : ce qu’il faut savoir",
        "description": "Peut-on conduire en Algérie avec un permis français ? Durée de validité, permis international, nouveau Code de la route de 2026, documents à avoir sur soi et règles de conduite.",
        "short": "Oui : un permis français valide permet de conduire en Algérie pendant un séjour. Emportez aussi un permis international, recommandé, qui s’ajoute à votre permis original sans jamais le remplacer.",
        "body": """
<p>C’est la question que se posent beaucoup d’Algériens de France avant de louer une voiture au pays. Les règles ont changé avec le nouveau Code de la route de 2026. Voici l’essentiel, avec nos sources. Les règles peuvent évoluer : en cas de doute, renseignez-vous auprès du consulat d’Algérie de votre ville avant le départ.</p>
<h2>Ce que prévoit le nouveau Code de la route</h2>
<p>Selon la presse algérienne, le nouveau Code de la route est entré en vigueur en mai 2026. Il prévoit que :</p>
<ul>
<li>un permis étranger en cours de validité est reconnu en Algérie, sous réserve de réciprocité avec le pays qui l’a délivré ;</li>
<li>il est valable <strong>6 mois</strong> pour un visiteur non résident ;</li>
<li>une personne <strong>résidant à l’étranger</strong> peut conduire jusqu’à <strong>1 an</strong> si elle présente son permis étranger <strong>et</strong> un permis international.</li>
</ul>
<p>Avant cette loi, d’autres durées circulaient (90 jours, 3 mois). Si vous lisez ces chiffres ailleurs, ils peuvent être dépassés.</p>
<h2>Le permis international : comment l’obtenir en France</h2>
<p>Le permis international se demande en ligne et s’utilise toujours avec votre permis français. Faites la demande <strong>au moins un mois avant votre départ</strong>, en suivant la démarche indiquée sur service-public.gouv.fr.</p>
<h2>Vous vivez dans un autre pays</h2>
<ul>
<li><strong>Royaume-Uni</strong> : selon le gouvernement britannique, un permis au format carte permet de conduire jusqu’à 3 mois après l’arrivée. Un ancien permis papier peut demander un permis international.</li>
<li><strong>Belgique, Canada, Espagne</strong> : renseignez-vous auprès de vos autorités et du consulat d’Algérie avant de partir.</li>
<li><strong>Double nationalité</strong> : les règles peuvent être différentes pour un binational. Le consulat vous donnera la réponse pour votre situation.</li>
</ul>
<h2>Les documents à avoir sur soi</h2>
<p>Les barrages de police et de gendarmerie sont fréquents. Arrêtez-vous toujours et présentez :</p>
<ul>
<li>votre permis original, et le permis international si vous l’avez ;</li>
<li>la carte grise du véhicule et l’attestation d’assurance, fournies par le loueur ;</li>
<li>votre passeport et le contrat de location.</li>
</ul>
<p>En cas d’infraction, un permis étranger peut être retenu jusqu’au paiement de l’amende.</p>
<h2>Les règles de conduite à connaître</h2>
<ul>
<li>On roule à droite, comme en France.</li>
<li>Les limitations habituelles sont de 50 km/h en ville, 80 km/h sur route et 120 km/h sur autoroute. Respectez toujours les panneaux.</li>
<li>La tolérance à l’alcool est très faible : ne buvez pas avant de conduire.</li>
<li>L’autoroute Est-Ouest est sans péage en 2026.</li>
</ul>
<h2>Louer avec Alger Drive</h2>
<p>Il faut avoir 21 ans et 2 ans de permis. Préparez votre permis, votre passeport et un certificat d’hébergement. La voiture vous est remise gratuitement à l’aéroport d’Alger, kilométrage et assurance inclus. Tous les détails sont dans <a href="/guide/location-voiture-aeroport-alger/">notre guide de la location à l’aéroport</a>.</p>
""",
        "sources": [
            ("Permis étranger : ce qui change en Algérie, TSA", "https://www.tsa-algerie.com/permis-de-conduire-etranger-ce-qui-change-en-algerie/"),
            ("Le nouveau Code de la route en vigueur, TSA", "https://www.tsa-algerie.com/algerie-prison-fortes-amendesle-nouveau-code-de-la-route-en-vigueur/"),
            ("Permis de conduire international, service-public.gouv.fr", "https://www.service-public.gouv.fr/particuliers/vosdroits/F34812"),
            ("Conseils aux voyageurs Algérie, gov.uk", "https://www.gov.uk/foreign-travel-advice/algeria/safety-and-security"),
            ("Documents lors d’un contrôle routier, Algérie 360", "https://www.algerie360.com/controle-routier-en-algerie-la-version-numerique-des-papiers-est-elle-acceptee/"),
            ("Pas de péage sur l’autoroute Est-Ouest, Algérie 360", "https://www.algerie360.com/peage-sur-lautoroute-est-ouest-tebboune-met-fin-aux-speculations/"),
        ],
    },
]


def page(g):
    url = f"{SITE}/guide/{g['slug']}/"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": g["h1"],
                "description": g["description"],
                "inLanguage": "fr",
                "dateModified": UPDATED,
                "mainEntityOfPage": url,
                "image": f"{SITE}/og-image.jpg",
                "author": {"@id": f"{SITE}/#agence"},
                "publisher": {"@type": "Organization", "@id": f"{SITE}/#agence", "name": "Alger Drive", "logo": f"{SITE}/icon-512.png"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Alger Drive", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": g["h1"], "item": url},
                ],
            },
        ],
    }
    others = "".join(
        f'<a href="/guide/{o["slug"]}/">{html.escape(o["h1"])}</a>' for o in GUIDES if o is not g
    )
    sources = "".join(f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{html.escape(t)}</a></li>' for t, u in g["sources"])
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(g['title'])} | Alger Drive</title>
<meta name="description" content="{e(g['description'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0E3B43">
<link rel="icon" type="image/png" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Alger Drive">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{e(g['title'])}">
<meta property="og:description" content="{e(g['description'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700;800&family=Figtree:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header><a class="logo" href="/"><img src="/img/logo.png" alt="" width="40" height="40" style="border-radius:50%">Alger Drive</a><a class="btn alt" href="{WA}">Réserver sur WhatsApp</a></header>
<main>
<p class="crumbs"><a href="/">Accueil</a> › Guides</p>
<h1>{e(g['h1'])}</h1>
<p class="upd">Mis à jour en décembre 2026</p>
<div class="short"><strong>En bref :</strong> {e(g['short'])}</div>
{g['body']}
<div class="cta"><h2>Votre voiture vous attend à l’aéroport d’Alger</h2><p>Clio 5 dès 30 €/jour, Geely Coolray, Hyundai Tucson 2022. Kilométrage et assurance inclus, livraison gratuite à l’aéroport Houari Boumediene.</p><p><a class="btn" href="{WA}?text={'Bonjour%2C%20je%20souhaite%20r%C3%A9server%20une%20voiture%20%C3%A0%20mon%20arriv%C3%A9e%20%C3%A0%20Alger.'}">Réserver sur WhatsApp</a> <a class="btn alt" href="/#flotte">Voir les voitures et les prix</a></p></div>
<h2>À lire aussi</h2>
<div class="more">{others}<a href="/#faq">Questions fréquentes sur la location</a></div>
<h2>Sources</h2>
<ul class="src">{sources}</ul>
</main>
<footer><strong>Alger Drive</strong> – location de voiture à Alger et à l’aéroport d’Alger Houari Boumediene · <a href="tel:+213558357411">0558 35 74 11</a> · <a href="{WA}">WhatsApp</a> · <a href="https://instagram.com/alger.location">Instagram</a> · <a href="https://maps.google.com/?cid=14770468088844881333">Google Maps</a></footer>
</div>
<a class="wa" href="{WA}">💬 WhatsApp</a>
</body>
</html>
"""


def main():
    for g in GUIDES:
        out = ROOT / "guide" / g["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(g), encoding="utf-8")
        print("écrit", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
