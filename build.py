"""Générateur de la maquette Maozen. Usage : python build.py <dossier-du-projet>
Le salon n'a pas de site. Contenus relevés le 04/12/2026 sur sa page Planity (prestations, tarifs, horaires, équipe, formations, note),
sa fiche Google (photos, avis) et son Instagram (logo). Rien d'inventé : tarifs « à partir de » tels qu'affichés sur Planity."""
import os
import sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
A = 'assets/'
PH = A + 'ph/'
V = 1  # cache : incrémenter à chaque changement de CSS ou JS
TEL, TELH = '04 74 23 06 58', 'tel:0474230658'
ADR = ('106 rue Chaynes Aimable', '01540 Vonnas')
RDV = 'https://www.planity.com/maozen-01540-vonnas'

NAV = [('rituels.html', 'Rituels & tarifs'), ('salon.html', 'Le salon')]

LEAF = '<svg viewBox="0 0 32 32" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M16 27c-4-3-6-7.5-6-12.5S12.5 6 16 4c3.5 2 6 5.5 6 10.5S20 24 16 27z"/><path d="M16 27C10 27 4.5 23 3 15.5c4 .2 7.2 1.6 9.4 4"/><path d="M16 27c6 0 11.5-4 13-11.5-4 .2-7.2 1.6-9.4 4"/></g></svg>'


def pill(t, href, cls='', arrow='↗', ext=False):
    x = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="pill {cls}" href="{href}"{x}><span class="r"><span>{t}</span><span>{t}</span></span><b>{arrow}</b></a>'


def rdv(cls='blue'):
    return pill('Prendre rendez-vous', RDV, cls, ext=True)


def tile(src, cls='', style='', alt='', par=None, lazy=True):
    p = f' data-par="{par}" style="height:118%;width:100%"' if par else ''
    return f'<figure class="tile {cls}" style="{style}"><img src="{src}" alt="{alt}"{p}{" loading=lazy" if lazy else ""}></figure>'


def logo(cls=''):
    return f'<span class="lgo {cls}" aria-hidden="true"><i>{LEAF}</i><span><span class="wm">MAOZEN</span><small>Coiffure · Vonnas</small></span></span>'


def head(title, desc, cur):
    def a(h, t, cls=''):
        return f'<a href="{h}"{" class="+cls if cls else ""}{" aria-current=page" if h == cur else ""}>{t}</a>'
    items = a('index.html', 'Accueil') + ''.join(a(h, t) for h, t in NAV) + a('contact.html', 'Contact', 'hl')
    return f'''<!doctype html>
<html lang="fr"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<meta name="theme-color" content="#1d1916">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%23dcae98'/%3E%3Cpath d='M16 26c-3.5-2.6-5.2-6.5-5.2-10.8S13 7.7 16 6c3 1.7 5.2 4.9 5.2 9.2S19.5 23.4 16 26z' fill='none' stroke='%231d1916' stroke-width='2'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@200;300;400;500&family=Cormorant+Garamond:ital,wght@1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A}style.css?v={V}">
</head><body>
<div id="bar"></div>
<header class="top">
<a class="logo" href="index.html" aria-label="Maozen, accueil">{logo()}</a>
<nav class="nav" aria-label="Navigation principale"><button class="stop" type="button" aria-label="Fermer le menu"><span>MENU</span></button>{items}</nav>
<span class="side"><a class="tel" href="{TELH}" aria-label="Appeler le {TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="currentColor"/></svg><span>{TEL}</span></a></span>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
</header>
<main>'''


HOR = [('Mardi au vendredi', '9 h – 18 h 45'), ('Samedi', '8 h – 15 h 45'), ('Dimanche et lundi', 'fermé')]


def foot():
    return f'''</main>
<footer><div class="wrap"><div class="fg">
<div>{logo('big')}<p>Salon de coiffure à Vonnas (Ain). Coupe, couleur, balayage, et des rituels de soin pour prendre le temps.</p></div>
<div><h4 class="micro">Le salon</h4><ul><li><a href="rituels.html">Rituels sensoriels</a></li><li><a href="rituels.html#tarifs">Coiffure et tarifs</a></li><li><a href="salon.html">L’équipe</a></li><li><a href="{RDV}" target="_blank" rel="noopener">Réserver sur Planity</a></li></ul></div>
<div><h4 class="micro">Contact</h4><ul><li><a href="{TELH}">{TEL}</a></li><li><a href="contact.html">Nous trouver</a></li></ul></div>
<div><h4 class="micro">Horaires</h4><ul><li>{ADR[0]}, {ADR[1]}</li>{''.join(f'<li>{j} : {h}</li>' for j, h in HOR)}</ul></div>
</div></div>
<div class="fw" aria-hidden="true">MAOZEN</div>
<div class="fb micro"><span class="pad">© Maozen Coiffure</span><span class="pad">Maquette de site · Le Génie Numérique</span></div></footer>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://unpkg.com/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="{A}main.js?v={V}"></script></body></html>'''


def cta(t='Une envie de <em>changement</em> ?'):
    return f'''<section class="sec cta"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.6rem">Réservation en ligne 24 h/24 · paiement au salon</span><h2 class="sp">{t}</h2>
<div class="row rv">{rdv()}{pill('Appeler le salon', TELH, 'ghost')}</div></div></section>'''


def pagehead(crumb, h1, lead, img, img2=None, extra=''):
    t2 = tile(img2, 'small', lazy=False) if img2 else ''
    return f'''<section class="ph"><div class="wrap"><div class="crumb micro"><a href="index.html">Accueil</a> / {crumb}</div><h1 class="sp">{h1}</h1><p class="lead rv">{lead}</p>{extra}</div>{tile(img, lazy=False)}{t2}</section>'''


def faq(its):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in its) + '</div>'


# Rituels sensoriels (Planity)
RIT = [('Escale Express', 'Soin & modelage', 'Un diagnostic de la fibre, puis un modelage crânien ciblé pour libérer les premières tensions.', '15 min', '10 €'),
       ('Escale Détente', 'Modelage bien-être & soin', 'Un soin sur mesure et 15 minutes de modelage crânien, pour un vrai lâcher-prise.', '30 min', '20 €'),
       ('Cérémonie Détox', 'Gommage & sérénité', 'Un gommage qui purifie le cuir chevelu du stress et de la pollution. Une sensation de légèreté immédiate.', '15 min', '15 €'),
       ('L’Odyssée Holistique', 'Le grand soin', 'Gommage, shampoing traitant, soin profond, puis 20 minutes de massage crânien immersif.', '45 min', '40 €')]


def rituels():
    return '<div class="rit">' + ''.join(f'<article class="rv" style="--d:{i * .07}s"><h3>{a}<small>{b}</small></h3><p>{d}</p><div class="px"><span>{t}</span><b>{p}</b></div></article>' for i, (a, b, d, t, p) in enumerate(RIT)) + '</div>'


TARIFS = [('Coiffage femme', 'Diagnostic du cuir chevelu, shampoing traitant, brushing.', [('Court', '(oreilles)', 'dès 24,50 €'), ('Mi-long', '(épaules)', 'dès 39,50 €'), ('Long', '(dessous des épaules)', 'dès 45,50 €')]),
          ('Coupe & coiffage femme', 'Coupe adaptée à votre visage et à votre façon de vous coiffer.', [('Coupe de précision', 'courts', '42 €'), ('Coupe sur mesure', 'mi-longs', '57 €'), ('Coupe & création', 'longs', '63 €')]),
          ('Couleur', 'Coloration minérale naturelle Rodolphe&Co ou classique Eugène Perma. Forfaits complets, avec coupe et brushing.', [('Coloration minérale naturelle', 'cheveux courts', '97 €'), ('Coloration classique', 'cheveux courts', '73 €'), ('Balayage lumière ou contraste', 'cheveux courts', 'dès 83 €'), ('Duo couleur + mèches', 'cheveux courts', 'dès 97 €'), ('Ombré hair avec Olaplex', 'cheveux fins', 'dès 172 €')]),
          ('Hommes', 'Diagnostic, shampoing massant, coupe, coiffage. La 14e coupe de l’année à −50 %.', [('Coupe classique', '', 'dès 27 €'), ('Dégradé de précision', 'américain, espagnol, à blanc', 'dès 27 €'), ('Barbier express', 'taille et contours', '20 €'), ('Coupe & barbe', '', '45,50 €')]),
          ('Événements', 'Pour vos moments d’exception.', [('Coiffure bohème, attache', '', 'dès 44 €'), ('Coiffure de soirée', '', 'dès 55 €'), ('Forfait mariée avec essai', 'sur appel', 'dès 120 €'), ('Mise en beauté', 'teint, regard, lèvres', '30 €')]),
          ('Enfants', 'Lycéens et étudiants : −10 % sur la coiffure.', [('Bébé', 'coupe rapide', '12 €'), ('Maternelle', '', '14 – 16 €'), ('Primaire', '', '15 – 17 €'), ('Collège', 'garçon / fille', 'dès 20 € / 27 €')])]


def tarifs():
    return '<div class="tarifs">' + ''.join(f'<div class="rv"><h3>{h}</h3><p>{p}</p><ul>' + ''.join(f'<li><span><b>{a}</b> {b}</span><em>{c}</em></li>' for a, b, c in its) + '</ul></div>' for h, p, its in TARIFS) + '</div>'


AVIS = [('Cliente régulière de ce salon, je passe toujours un excellent moment. Les prestations sont de grande qualité et le personnel est adorable, souriant et très professionnel. Mention spéciale pour le massage crânien : une vraie parenthèse de bien-être à chaque visite.', 'Jennifer', 'il y a 10 mois'),
        ('Cliente dans ce salon depuis quelques années, je ne suis jamais déçue du résultat. Les coiffeuses sont très sympathiques et de bon conseil. Je recommande vraiment.', 'Pauline', 'il y a 3 mois'),
        ('Premier coiffeur pour mes filles (cheveux métisses), nous sommes ravies du résultat. La coiffeuse […] a été adorable et de très bon conseil, la coupe est super et mes filles ont adoré ce moment.', 'Karolyn', 'il y a un an'),
        ('J’y suis allée d’abord avec ma fille pour une coupe enfant, puis pour moi, coloration des racines et coupe. On a été toutes les deux ravies des bons conseils et du professionnalisme de tout le monde.', 'Christelle', 'il y a 2 ans'),
        ('Je viens de passer un moment très agréable au salon pour un soin profond […] Vraiment rien à redire : accueil chaleureux, coiffeuses souriantes.', 'Emeline', 'il y a 3 ans'),
        ('Un excellent moment, vraiment contente du résultat. Un grand merci !', 'Delphine', 'il y a 3 mois')]


def avis(n=6):
    return '<div class="avis">' + ''.join(f'<blockquote class="rv"><p>« {t} »</p><cite><b>{a}</b> · avis Google, {d} · 5/5</cite></blockquote>' for t, a, d in AVIS[:n]) + '</div>'


def souffle():
    return f'''<section class="sec" id="souffle"><div class="wrap souffle"><div><span class="micro mute" style="display:block;margin-bottom:1.4rem">Avant de commencer</span><h2 class="sp">Prenez <em>trois souffles</em></h2>
<p class="lead rv" style="margin:1.4rem 0 2rem">Chez Maozen, chaque rendez-vous peut se prolonger d’un rituel : modelage crânien, gommage, soin profond. Essayez déjà ici : suivez le cercle.</p>
{pill('Découvrir les rituels', 'rituels.html', 'blue')}</div>
<button class="breath" type="button" aria-label="Exercice de respiration : lancer ou arrêter" aria-pressed="false"><span class="o"></span><span class="o"></span><span class="o"></span><span class="b"></span><span class="lf">{LEAF}</span><span class="n micro mute"></span><span class="t">Touchez le cercle</span></button></div></section>'''


FAQ_RDV = ('Comment prendre rendez-vous ?', f'En ligne sur Planity, 24 h/24, avec confirmation immédiate. Ou par téléphone au {TEL}. Certaines prestations (mariée, balayage long) se réservent par téléphone.')
FAQ_RIT = ('Un rituel, c’est quoi ?', 'Un soin à ajouter à votre coiffure : de 15 à 45 minutes de modelage crânien, gommage ou soin profond. On choisit d’abord la coiffure, puis le rituel.')
FAQ_COUL = ('Quelles colorations utilisez-vous ?', 'Deux gammes : la coloration minérale naturelle Rodolphe&Co et la coloration classique Eugène Perma. Venez avec des cheveux propres de la veille, au plus.')
FAQ_PAY = ('Faut-il payer en ligne ?', 'Non : la réservation est en ligne, le paiement se fait au salon.')


def pages():
    P = {}
    hero_tiles = [('t1', 'salon'), ('t2', 'plantes'), ('t3', 'bacs'), ('t4', 'coin-detente'), ('t5', 'bar-couleurs'), ('t6', 'tableau'), ('t7', 'table')]
    ht = ''.join(f'<figure class="tile {c}"><div class="fl"><div class="in"><img src="{PH}{f}.webp" alt=""></div></div></figure>' for c, f in hero_tiles)
    stack = ''.join(tile(f'{PH}{f}.webp') for f in ['vitrine', 'enseigne', 'salon', 'coin-detente', 'bacs', 'soins', 'etageres', 'plantes'])
    wall_imgs = ['salon', 'plantes', 'bacs', 'coin-detente', 'bar-couleurs', 'tableau', 'table', 'etageres', 'coin-cafe', 'soins', 'enseigne', 'vitrine']
    wall = ''.join(tile(f'{PH}{wall_imgs[i % len(wall_imgs)]}.webp') for i in range(54))
    items = [('rituels.html', '01', 'Rituels sensoriels', 'Modelage crânien, gommage, soin profond.', 'bacs'),
             ('rituels.html#tarifs', '02', 'Coupe & coiffage', 'Femmes, hommes, enfants.', 'salon'),
             ('rituels.html#tarifs', '03', 'Couleur', 'Minérale naturelle, balayage, ombré.', 'bar-couleurs'),
             ('rituels.html#tarifs', '04', 'Barbier', 'Dégradés de précision, barbe.', 'table'),
             ('rituels.html#tarifs', '05', 'Événements', 'Mariée, soirée, mise en beauté.', 'coin-detente')]
    pl = ''.join(f'<a href="{h}"><span class="micro mute">{n}</span><span class="nm">{t}</span><span class="d">{d}<b>Voir</b></span></a>' for h, n, t, d, _ in items)
    prev = ''.join(tile(f'{PH}{it[4]}.webp', 'on' if i == 0 else '') for i, it in enumerate(items))
    track = ''.join(f'<figure class="tile"><img src="{PH}{f}.webp" alt="{l}" loading="lazy"><span class="tag">{l}</span></figure>' for f, l in [('salon', 'Le salon'), ('bacs', 'Les bacs'), ('bar-couleurs', 'Le bar à couleurs'), ('coin-detente', 'Le coin détente'), ('plantes', 'Les soins'), ('vitrine', 'La vitrine')])
    mq = ''.join(f'<span>{x}</span>' for x in ['Coupe', 'Couleur minérale', 'Balayage', 'Modelage crânien', 'Barbier', 'Mariée'] * 2)

    P['index.html'] = head('Maozen — Salon de coiffure et rituels de soin à Vonnas (Ain)', 'Maozen, salon de coiffure à Vonnas : coupe, couleur minérale, balayage, barbier, coiffure de mariée et rituels sensoriels (modelage crânien). 4,9/5 sur Planity.', 'index.html') + f'''
<section class="hero">
<div class="cap micro c1"><b>Vonnas</b>dans l’Ain</div>
<div class="cap micro c2"><b>4,9/5</b>sur 1 144 avis Planity</div>
<div class="cap micro c3"><b>Coiffure</b>et rituels de soin</div>
<div class="go">{rdv('')}</div>
{ht}
<p class="para">Coiffure femme, homme, enfant. Et des rituels pour souffler.</p>
<h1 class="word">MAOZEN</h1>
<div class="scrollhint micro"><i></i>Défiler</div>
</section>

<div class="mq" aria-hidden="true"><div>{mq}</div></div>

<section class="sec"><div class="wrap fin"><div><span class="micro mute" style="display:block;margin-bottom:1.4rem">Votre salon à Vonnas</span><h2 class="sp">Une coiffure, <em>une parenthèse</em></h2>
<p class="lead rv" style="margin:1.4rem 0 2rem">Du bois, des plantes, un bar à couleurs. Chez Maozen, chaque prestation commence par un diagnostic du cuir chevelu, et peut finir par un modelage.</p>
<ul class="checks rv" style="margin-bottom:2rem"><li><span><b>Un diagnostic</b> à chaque rendez-vous.</span></li><li><span><b>Coloration minérale</b> naturelle.</span></li><li><span><b>Réservation en ligne</b>, 24 h/24.</span></li></ul>{rdv()}</div>{tile(PH + 'salon.webp', '', par=8, alt='Le salon Maozen : tables, plantes et produits de soin')}</div></section>
{souffle()}
<section class="story"><span class="micro mute m3">Poussez la porte</span>
<h2><span class="w">Un</span> <span class="w">salon</span> <span class="w">pensé</span> <span class="w">pour</span> <span class="w">prendre</span> <span class="w">le</span> <span class="w"><em>temps</em></span></h2>
<div class="stack">{stack}</div>
<p class="micro mute m1">Bois, plantes, béton ciré.</p><span class="micro mute m2">106 rue Chaynes Aimable</span></section>

<section class="wall"><div class="grid">{wall}</div><div class="mid"><span class="micro mute">Le salon</span><h2>Bienvenue <em>chez Maozen</em></h2>{pill('Visiter le salon', 'salon.html', 'blue')}</div></section>

<section class="sec" id="services"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.4rem">Prestations</span><h2 class="sp" style="margin-bottom:clamp(2rem,5vw,4rem)">Qu’est-ce qui vous <em>ferait du bien ?</em></h2>
<div class="plist">{pl}</div></div><div class="prev">{prev}</div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.4rem">La collection des rituels sensoriels</span><h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Prolongez <em>le moment</em></h2>{rituels()}</div></section>

<section class="hz"><div class="pin"><div class="wrap top2"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">Le salon</span><h2>Entrez, <em>installez-vous</em></h2></div>{pill('Visiter le salon', 'salon.html')}</div>
<div class="track">{track}</div></div></section>

<section class="sec"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.4rem">En chiffres</span><h2 class="sp">Des clientes <em>fidèles</em></h2>
<div class="cnt rv"><div><b data-to="1144">0</b><span>avis sur Planity, pour une note de 4,9 sur 5</span></div><div><b data-to="4">0</b><span>rituels sensoriels, de 15 à 45 minutes</span></div><div><b data-to="5">0</b><span>jours sur 7, du mardi au samedi</span></div></div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.4rem">Avis Google</span><h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Ce qu’elles <em>en disent</em></h2>{avis()}</div></section>
{cta()}''' + foot()

    P['rituels.html'] = head('Rituels et tarifs — Maozen, coiffure à Vonnas', 'Rituels sensoriels (modelage crânien, gommage, soin profond) et tarifs coiffure femme, homme, enfant, couleur et mariée chez Maozen, à Vonnas.', 'rituels.html') + pagehead('Rituels & tarifs', 'Rituels <em>& tarifs</em>', 'Choisissez d’abord votre coiffure, puis prolongez l’expérience avec un rituel.', PH + 'bacs.webp', PH + 'plantes.webp', f'<div class="row rv" style="display:flex;gap:10px;flex-wrap:wrap;margin-top:2.2rem">{rdv()}{pill("Appeler le salon", TELH, "ghost")}</div>') + f'''
<section class="sec"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.2rem">La collection des rituels sensoriels</span><h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Un soin <em>pour la tête</em></h2>{rituels()}</div></section>
{souffle()}
<section class="sec" id="tarifs"><div class="wrap split"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">Coiffure</span><h2 class="sp">Nos <em>tarifs</em></h2><p class="lead rv" style="margin-top:1.4rem">Forfaits complets : diagnostic, shampoing traitant, coupe et coiffage selon la prestation.</p><p class="note rv" style="margin-top:1.4rem">Tarifs affichés sur Planity le 04/12/2026, à confirmer avec le salon. Toutes les prestations sur la page de réservation.</p></div>{tarifs()}</div></section>
<section class="sec" style="padding-top:0"><div class="wrap split"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">Questions fréquentes</span><h2 class="sp">On vous <em>répond</em></h2></div><div class="rv">{faq([FAQ_RIT, FAQ_RDV, FAQ_COUL, FAQ_PAY])}</div></div></section>''' + cta() + foot()

    team = ''.join(f'<div class="rv"><b>{n[0]}</b><span>{n}</span><small>{r}</small></div>' for n, r in [('Marine', 'Coiffeuse'), ('Angéline', 'Coiffeuse'), ('Karine', 'Coiffeuse'), ('Maïssia', 'Apprentie CAP')])
    gal = ''.join(f'<figure class="rv" style="--d:{(i % 3) * .07}s"><img src="{PH}{k}.webp" alt="{t}" loading="lazy"><figcaption><span class="micro">Le salon</span>{t}</figcaption></figure>' for i, (k, t) in enumerate([('salon', 'L’espace d’accueil'), ('bacs', 'Les bacs à shampoing'), ('bar-couleurs', 'Le bar à couleurs'), ('coin-detente', 'Le coin détente'), ('etageres', 'Les produits de soin'), ('vitrine', 'La vitrine, rue Chaynes Aimable')]))
    P['salon.html'] = head('Le salon et l’équipe — Maozen, Vonnas', 'Le salon Maozen à Vonnas : un espace de bois et de plantes, des bacs de soin, un bar à couleurs, et une équipe de quatre personnes.', 'salon.html') + pagehead('Le salon', 'Le <em>salon</em>', 'Du bois, des plantes, de la lumière : un salon fait pour souffler.', PH + 'salon.webp', PH + 'enseigne.webp') + f'''
<section class="sec"><div class="wrap fin"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">L’équipe</span><h2 class="sp">Quatre paires <em>de mains</em></h2>
<p class="lead rv" style="margin:1.4rem 0 2rem">Des coiffeuses formées à la coupe par la Medley Académie de Paris, et une apprentie en CAP.</p><div class="team">{team}</div></div>{tile(PH + 'coin-detente.webp', '', par=8, alt='Le coin détente du salon')}</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.2rem">En images</span><h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Faites <em>le tour</em></h2><div class="gal">{gal}</div><p class="note" style="margin-top:2rem">Photos publiées par le salon sur sa fiche Google et sur Planity.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><span class="micro mute" style="display:block;margin-bottom:1.4rem">Avis Google</span><h2 class="sp" style="margin-bottom:clamp(2rem,5vw,3.4rem)">Ce qu’elles <em>en disent</em></h2>{avis(3)}</div></section>''' + cta() + foot()

    hor = ''.join(f'<span><b>{j}</b> : {h}</span>' for j, h in HOR)
    P['contact.html'] = head('Contact et rendez-vous — Maozen, Vonnas', f'Prendre rendez-vous chez Maozen : en ligne sur Planity ou au {TEL}. {ADR[0]}, {ADR[1]}. Du mardi au vendredi de 9 h à 18 h 45, le samedi de 8 h à 15 h 45.', 'contact.html') + pagehead('Contact', 'Venez <em>souffler</em>', 'Réservez en ligne en deux minutes, ou appelez le salon.', PH + 'vitrine.webp') + f'''
<section class="sec" id="contact"><div class="wrap split"><div><span class="micro mute" style="display:block;margin-bottom:1.2rem">Coordonnées</span><h2 class="sp">Au cœur <em>de Vonnas</em></h2>
<div class="contactline rv" style="margin-top:2rem"><a href="{TELH}">{TEL}</a></div>
<p class="lead rv" style="margin-top:1.6rem">{ADR[0]}<br>{ADR[1]}</p>
<div class="hor rv">{hor}<span class="mute">Horaires de la page Planity</span></div></div>
<div class="rv"><span class="micro mute" style="display:block;margin-bottom:1.2rem">Rendez-vous</span><h2 class="sp">En ligne, <em>24 h/24</em></h2><p class="lead" style="margin:1.4rem 0 2rem">Choisissez votre prestation, votre coiffeuse et votre créneau. Confirmation immédiate, paiement au salon.</p>{rdv()}<div style="margin-top:2.4rem">{faq([FAQ_RDV, FAQ_PAY])}</div></div></div></section>''' + foot()
    return P


for k, v in pages().items():
    open(os.path.join(OUT, k), 'w', encoding='utf-8').write(v)
print('ok')
