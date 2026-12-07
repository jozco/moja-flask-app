from flask import Flask, render_template_string, request, redirect, url_for, flash, send_from_directory
import os

app = Flask(__name__, static_folder='.', static_url_path='')
app.secret_key = 'supersecretkey'

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="sk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Inštitút psychológie, sociálnej práce a spirituality</title>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #faf9f6;
            --card-bg: #ffffff;
            --text-main: #2c2a29;
            --text-muted: #6b6661;
            --accent-brown: #8c5830;
            --accent-blue: #1d3557;
            --accent-blue-hover: #14243b;
            --border-color: #e6e2dd;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-main);
            line-height: 1.6;
        }

        h1, h2, h3, h4, .serif {
            font-family: 'Playfair Display', serif;
        }

        header {
            background: var(--card-bg);
            border-bottom: 1px solid var(--border-color);
            padding: 1.5rem 5%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            position: sticky;
            top: 0;
            z-index: 1000;
        }

        .logo {
            font-size: 1.5rem;
            font-weight: 600;
            color: var(--text-main);
            text-decoration: none;
            font-family: 'Playfair Display', serif;
        }

        .logo span {
            font-style: italic;
        }

        nav {
            display: flex;
            gap: 2rem;
            align-items: center;
        }

        nav a {
            text-decoration: none;
            color: var(--text-main);
            font-weight: 500;
            font-size: 0.95rem;
            transition: color 0.2s;
        }

        nav a:hover {
            color: var(--accent-brown);
        }

        .btn-primary {
            background-color: var(--accent-blue);
            color: white;
            padding: 0.75rem 1.5rem;
            border-radius: 6px;
            text-decoration: none;
            font-weight: 500;
            border: none;
            cursor: pointer;
            transition: background 0.2s;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
        }

        .btn-primary:hover {
            background-color: var(--accent-blue-hover);
        }

        .btn-outline {
            background-color: transparent;
            color: var(--accent-blue);
            border: 1px solid var(--accent-blue);
            padding: 0.75rem 1.5rem;
            border-radius: 6px;
            text-decoration: none;
            font-weight: 500;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
        }

        .btn-outline:hover {
            background-color: rgba(29, 53, 87, 0.05);
        }

        main {
            max-width: 1200px;
            margin: 0 auto;
            padding: 3rem 5%;
        }

        .hero {
            display: grid;
            grid-template-columns: 1.2fr 0.8fr;
            gap: 4rem;
            align-items: center;
            margin-bottom: 5rem;
        }

        .hero-content h1 {
            font-size: 3rem;
            line-height: 1.2;
            margin-bottom: 1.5rem;
            color: var(--text-main);
        }

        .hero-content p {
            color: var(--text-muted);
            font-size: 1.1rem;
            margin-bottom: 2rem;
        }

        .hero-image img {
            width: 100%;
            border-radius: 8px;
            object-fit: cover;
            box-shadow: 0 10px 30px rgba(0,0,0,0.05);
        }

        .tag {
            color: var(--accent-brown);
            text-transform: uppercase;
            font-size: 0.85rem;
            font-weight: 600;
            letter-spacing: 1px;
            margin-bottom: 1rem;
            display: block;
        }

        .section-title {
            font-size: 2.5rem;
            margin-bottom: 1.5rem;
        }

        .card {
            background: var(--card-bg);
            border: 1px solid var(--border-color);
            border-radius: 8px;
            padding: 2.5rem;
            margin-bottom: 3rem;
        }

        .grid-2 {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 2rem;
        }

        .topics-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.5rem;
            margin-top: 2rem;
        }

        .topic-item {
            padding: 1.25rem;
            background: var(--bg-color);
            border-radius: 6px;
            border: 1px solid var(--border-color);
        }

        .topic-item span {
            color: var(--accent-brown);
            font-weight: 600;
            margin-right: 0.5rem;
            display: inline-block;
            margin-bottom: 0.25rem;
        }

        .topic-desc {
            font-size: 0.9rem;
            color: var(--text-muted);
            margin-top: 0.3rem;
        }

        .form-group {
            margin-bottom: 1.5rem;
        }

        .form-group label {
            display: block;
            font-weight: 500;
            margin-bottom: 0.5rem;
            font-size: 0.9rem;
        }

        .form-control {
            width: 100%;
            padding: 0.85rem;
            border: 1px solid var(--border-color);
            border-radius: 6px;
            font-family: inherit;
            background: var(--card-bg);
        }

        .form-control:focus {
            outline: none;
            border-color: var(--accent-blue);
        }

        .tabs {
            display: flex;
            gap: 1rem;
            margin-bottom: 2rem;
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 1rem;
        }

        .tab-btn {
            background: var(--bg-color);
            border: 1px solid var(--border-color);
            padding: 0.5rem 1rem;
            border-radius: 6px;
            cursor: pointer;
            font-weight: 500;
            font-family: inherit;
        }

        .tab-btn.active {
            background: var(--accent-blue);
            color: white;
            border-color: var(--accent-blue);
        }

        footer {
            background: var(--card-bg);
            border-top: 1px solid var(--border-color);
            padding: 3rem 5%;
            margin-top: 5rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        @media (max-width: 768px) {
            .hero, .grid-2, .topics-grid {
                grid-template-columns: 1fr;
            }
            nav { display: none; }
        }
    </style>
</head>
<body>

    <header>
        <a href="/" class="logo" style="display: flex; align-items: center; gap: 0.75rem; text-decoration: none;">
            <img src="/web-logo-institut-transparent-1200-0a21a2bb.png" alt="Inštitút logo" style="height: 48px; width: auto;">
            <span style="font-family: 'Playfair Display', serif; font-size: 1.25rem; font-weight: 600; color: var(--text-main);">Inštitút <span>psychológie</span></span>
        </a>
        <nav>
            <a href="#workshopy">Workshopy</a>
            <a href="#vycvik">Výcvik ZŠ / SŠ</a>
            <a href="#lektorka">O lektorke</a>
            <a href="#letak">Leták & E-mail</a>
        </nav>
        <a href="#objednavka" class="btn-primary">Objednať školenie</a>
    </header>

    <main>
        <!-- HERO SECTION -->
        <section class="hero">
            <div class="hero-content">
                <span class="tag">Inštitút psychológie, sociálnej práce a spirituality</span>
                <h1>Psychológia komunikácie a cesta k emocionálnej zrelosti</h1>
                <p>Odborné workshopy pre pedagogické kolektívy a firmy spolu so sociálno-psychologickým výcvikom pre žiakov 2. stupňa ZŠ a študentov SŠ. Pod vedením <strong>ThLic. PhDr. Mária Andrea Tolnayová, PhD.</strong></p>
                <div style="display: flex; gap: 1rem; flex-wrap: wrap;">
                    <a href="#workshopy" class="btn-primary">Ponuka workshopov a výcvikov</a>
                    <a href="#letak" class="btn-outline">Tlačový leták a e-maily</a>
                </div>
            </div>
            <div class="hero-image">
                <img src="/IMG-20261207-WA0001.jpg" alt="Mária Andrea Tolnayová" onerror="this.style.display='none'">
            </div>
        </section>

        <!-- STATS / OVERVIEW BAR -->
        <div class="card" style="padding: 1.5rem; display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1.5rem; text-align: center;">
            <div>
                <span class="tag">Odborný základ</span>
                <strong>Psychológia, Etika, Sociálna práca, Psychoterapia, Teológia</strong>
            </div>
            <div>
                <span class="tag">Workshop pre dospelých</span>
                <strong>3 hodiny · 12 tém</strong>
            </div>
            <div>
                <span class="tag">Výcvik pre mládež</span>
                <strong>10 hodín · 10 tém</strong>
            </div>
            <div>
                <span class="tag">Pôsobenie</span>
                <strong>Košice a celé Slovensko</strong>
            </div>
        </div>

        <!-- WORKSHOPS -->
        <section id="workshopy" class="card">
            <span class="tag">Program 01 · Pre kolektívy pedagógov a firiem</span>
            <h2 class="section-title">Komunikácia – základný pracovný nástroj</h2>
            <p style="color: var(--text-muted); margin-bottom: 2rem;">Prakticky zameraný psychologický workshop podľa overenej lektorskej prezentácie. Posilňuje zdravú tímovú atmosféru, zvládanie náročných rozhovorov, empatiu a prevenciu konfliktov na pracovisku.</p>
            
            <div style="display: flex; justify-content: space-between; align-items: center; background: var(--bg-color); padding: 1.5rem; border-radius: 6px; margin-bottom: 2rem; flex-wrap: wrap; gap: 1rem;">
                <div>
                    <strong>3-hodinový interaktívny workshop</strong>
                    <div style="font-size: 0.9rem; color: var(--text-muted);">Pedagogický zbor / firemný kolektív</div>
                </div>
                <div style="text-align: right;">
                    <div style="font-size: 1.3rem; font-weight: 700; color: var(--accent-blue);">Školy: 500 € – 650 € | Firmy: 600 € – 750 €</div>
                </div>
            </div>

            <h3 class="serif" style="margin-top: 2rem;">Obsah kurzu a témy:</h3>
            <div class="topics-grid">
                <div class="topic-item">
                    <span>01. Základné princípy komunikácie</span>
                    <div class="topic-desc">Pochopenie mechanizmu prenosu informácií a vzťahovej roviny každého rozhovoru.</div>
                </div>
                <div class="topic-item">
                    <span>02. Druhy komunikácie</span>
                    <div class="topic-desc">Verbálna, neverbálna a paraverbálna zložka prejavu v každej dennej praxi.</div>
                </div>
                <div class="topic-item">
                    <span>03. Klamy, ilúzie</span>
                    <div class="topic-desc">Skreslenia vnímania, domnienky a nevedomé očakávania v pracovných vzťahoch.</div>
                </div>
                <div class="topic-item">
                    <span>04. Chyby v sociálnej komunikácii</span>
                    <div class="topic-desc">Rozpoznanie bariér, ktoré brzdia spoluprácu a vyvolávajú nedorozumenia.</div>
                </div>
                <div class="topic-item">
                    <span>05. Emočná inteligencia</span>
                    <div class="topic-desc">Práca s vlastnými emóciami a regulácia napätia v náročných situáciách.</div>
                </div>
                <div class="topic-item">
                    <span>06. Empatia</span>
                    <div class="topic-desc">Schopnosť vnímať perspektívu kolegu, žiaka či klienta bez straty hraníc.</div>
                </div>
                <div class="topic-item">
                    <span>07. Riešenie konfliktov</span>
                    <div class="topic-desc">Konštruktívne postupy premeny konfliktu na vecnú dohodu a rešpekt.</div>
                </div>
                <div class="topic-item">
                    <span>08. Transakčná analýza</span>
                    <div class="topic-desc">Stavy ja (Rodič – Dospelý – Dieťa) a dynamika komunikácie v kolektíve.</div>
                </div>
                <div class="topic-item">
                    <span>09. Asertivita</span>
                    <div class="topic-desc">Sebavedomé, slušné a jasné vyjadrenie postoju bez agresie či manipulácie.</div>
                </div>
                <div class="topic-item">
                    <span>10. Pracovný protokol</span>
                    <div class="topic-desc">Kultúra vystupovania, etika pracovného kontaktu a profesijná úroveň.</div>
                </div>
                <div class="topic-item">
                    <span>11. Pracovný rozhovor</span>
                    <div class="topic-desc">Príprava, štruktúra a vedenie hodnotiacich, poradenských či náročných rozhovorov.</div>
                </div>
                <div class="topic-item">
                    <span>12. Telefonovanie</span>
                    <div class="topic-desc">Zásady efektívneho a kultivovaného telefonického kontaktu s rodičmi či klientmi.</div>
                </div>
            </div>
            
            <div style="margin-top: 2rem;">
                <a href="#objednavka" class="btn-primary">Objednať workshop pre školu / firmu</a>
            </div>
        </section>

        <!-- TRAINING ZŠ/SŠ -->
        <section id="vycvik" class="card">
            <span class="tag">Program 02 · Pre žiakov 2. stupňa ZŠ a študentov SŠ</span>
            <h2 class="section-title">Cesta k emocionálnej zrelosti</h2>
            <p style="color: var(--text-muted); margin-bottom: 2rem;">Skupinový sociálno-psychologický výcvik zameraný na sebapoznanie, formovanie charakteru, zdravé vzťahy a odolnosť mladých ľudí v období dospievania.</p>

            <div style="display: flex; justify-content: space-between; align-items: center; background: var(--bg-color); padding: 1.5rem; border-radius: 6px; margin-bottom: 2rem; flex-wrap: wrap; gap: 1rem;">
                <div>
                    <strong>10-hodinový sociálno-psychologický výcvik</strong>
                    <div style="font-size: 0.9rem; color: var(--text-muted);">V cene je zahrnuté cestovné, pracovné zošity pre frekventantov a pomôcky.</div>
                </div>
                <div style="text-align: right;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: var(--accent-blue);">500 €</div>
                </div>
            </div>

            <div style="margin-bottom: 2rem; text-align: center;">
                <img src="/IMG-20261207-WA0002.jpg" alt="Cesta k emocionálnej zrelosti - obálka" style="max-width: 280px; border-radius: 6px; border: 1px solid var(--border-color);" onerror="this.style.display='none'">
                <div style="font-size: 0.85rem; color: var(--text-muted); margin-top: 0.5rem;">Obr. 1 – Pracovný zošit k sociálno-psychologickému výcviku Cesta k emocionálnej zrelosti</div>
            </div>

            <div class="topics-grid">
                <div class="topic-item">
                    <span>01. Odkiaľ idem a kam smerujem</span>
                    <div class="topic-desc">Identita, vlastné korene, osobné hodnoty a zmysluplné životné smerovanie.</div>
                </div>
                <div class="topic-item">
                    <span>02. Závislosť od rodičov verzus osamostatňowanie</span>
                    <div class="topic-desc">Zdravé dospievanie, preberanie zodpovednosti a úcta v rodinných väzbách.</div>
                </div>
                <div class="topic-item">
                    <span>03. Partnerské vzťahy</span>
                    <div class="topic-desc">Pochopenie blízkosti, dôvery, hraníc a zodpovednosti v prvých láskach.</div>
                </div>
                <div class="topic-item">
                    <span>04. Socializácia</span>
                    <div class="topic-desc">Začlenenie sa do kolektívu, spolupráca, prijatie odlišnosti a priateľstvo.</div>
                </div>
                <div class="topic-item">
                    <span>05. Ja ako budúci rodič</span>
                    <div class="topic-desc">Reflexívny pohľad na budúcu rolu v rodine a odovzdávanie životných hodnôt.</div>
                </div>
                <div class="topic-item">
                    <span>06. Riešenie konfliktov</span>
                    <div class="topic-desc">Nácvik nenásilnej komunikácie a hľadania riešení medzi rovesníkmi.</div>
                </div>
                <div class="topic-item">
                    <span>07. Konformita verzus zostať sám sebou</span>
                    <div class="topic-desc">Odolnosť voči tlaku skupiny a odvaha stáť si za vlastným presvedčením.</div>
                </div>
                <div class="topic-item">
                    <span>08. Vydržať bolesť, strach a nežičlivosť osudu</span>
                    <div class="topic-desc">Vnútorná sila, práca s ťažkými životnými situáciami a nádej.</div>
                </div>
                <div class="topic-item">
                    <span>09. Sympatia a súcit</span>
                    <div class="topic-desc">Prehlbovanie vnímavosti k potrebám druhých ľudí a prekonávanie ľahostajnosti.</div>
                </div>
                <div class="topic-item">
                    <span>10. Radosť z darovania bez reciprocity</span>
                    <div class="topic-desc">Nezištnosť, služba a vnútorné naplnenie z nepodmieneného dobra.</div>
                </div>
            </div>

            <div style="margin-top: 2rem;">
                <a href="#objednavka" class="btn-primary">Objednať výcvik pre triedu / školu</a>
            </div>
        </section>

        <!-- LECTOR PROFILE -->
        <section id="lektorka" class="card">
            <span class="tag">Odborný profil lektorky</span>
            <h2 class="section-title">ThLic. PhDr. Mária Andrea Tolnayová, PhD.</h2>
            <p style="color: var(--text-muted); margin-bottom: 1.5rem;">Vzdelávacie aktivity Inštitútu spájajú odborné psychologické poznatky s hlbokým rešpektom k človeku, etickou kultúrou a dlhoročnou praxou v skupinovej práci s pedagógmi, pracovnými kolektívmi aj dospievajúcimi.</p>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; background: var(--bg-color); padding: 1.5rem; border-radius: 6px; margin-bottom: 1.5rem;">
                <div><strong>Vzdelanie a odbornosť:</strong> Psychológia, Etika, Sociálna práca, Psychoterapia, Teológia</div>
                <div><strong>Inštitucionálne zázemie:</strong> Inštitút psychológie, sociálnej práce a spirituality</div>
            </div>
            <h3 class="serif" style="margin-bottom: 1rem;">Osvedčenie a oprávnenie:</h3>
            <p style="color: var(--text-muted); margin-bottom: 1rem; font-size: 0.95rem;">
                Pedagogicko-psychologická poradňa pre predškolské zariadenia a základné školy, Košice – absolvovanie inštruktážneho seminára programu <em>Cesta k emocionálnej zrelosti</em> (šk. rok 1999 / 2000) a peer programu prevencie závislostí; potvrdenie vydané dňa 1. 6. 2005.
            </p>
            <div style="text-align: center;">
                <img src="/IMG-20261207-WA0000.jpg" alt="Potvrdenie" style="max-width: 400px; border-radius: 6px; border: 1px solid var(--border-color);" onerror="this.style.display='none'">
                <div style="font-size: 0.85rem; color: var(--text-muted); margin-top: 0.5rem;">Obr. 2 – Potvrdenie o oprávnení realizovať skupinový program Cesta k emocionálnej zrelosti</div>
            </div>
        </section>

        <!-- FLYER & EMAIL SECTION -->
        <section id="letak" class="card">
            <span class="tag">Tlačový A4 leták a e-mailová ponuka</span>
            <h2 class="section-title">Stiahnite si podklady a e-maily</h2>
            <p style="color: var(--text-muted); margin-bottom: 2rem;">Vytlačte si kompletný A4 leták do zborovne či kancelárie, alebo si jedným kliknutím skopírujte hotové e-mailové ponuky pripravené špeciálne pre školy a firmy.</p>
            
            <div class="tabs">
                <button class="tab-btn active" onclick="switchTab('komplet', event)">🖨️ Kompletný leták (PDF)</button>
                <button class="tab-btn" onclick="switchTab('skoly', event)">✉️ E-mail pre školy</button>
                <button class="tab-btn" onclick="switchTab('firmy', event)">✉️ E-mail pre firmy</button>
            </div>

            <div id="tab-komplet" class="tab-pane">
                <div style="background: var(--bg-color); padding: 2rem; border-radius: 6px; border: 1px solid var(--border-color); margin-bottom: 1.5rem;">
                    <h3 class="serif" style="margin-bottom: 1rem;">Náhľad tlačového výstupu (A4 Leták)</h3>
                    <p style="color: var(--text-muted); margin-bottom: 1.5rem;">Kliknutím na tlačidlo nižšie sa otvorí dialóg tlače Vášho prehliadača. Môžete leták priamo vytlačiť alebo uložiť ako PDF súbor.</p>
                    <button onclick="window.print();" class="btn-primary">🖨️ Vytlačiť / Uložiť ako PDF (A4)</button>
                </div>
            </div>

            <div id="tab-skoly" class="tab-pane" style="display: none;">
                <div style="background: var(--bg-color); padding: 2rem; border-radius: 6px; border: 1px solid var(--border-color); margin-bottom: 1.5rem;">
                    <h3 class="serif" style="margin-bottom: 0.5rem;">E-mailová ponuka pre materské, základné a stredné školy</h3>
                    <p style="color: var(--text-muted); margin-bottom: 1rem; font-size: 0.9rem;">Skopírujte text nižšie a pošlite ho e-mailom riaditeľom škôl alebo pedagogickým zborom.</p>
                    
                    <div class="form-group">
                        <label>Predmet e-mailu:</label>
                        <input type="text" id="email-subject-skoly" class="form-control" value="Ponuka psychologických workshopov a výcvikov pre školy – Inštitút psychológie" readonly>
                    </div>
                    <div class="form-group">
                        <label>Text e-mailu:</label>
                        <textarea id="email-body-skoly" class="form-control" rows="12" readonly>Vážený pán riaditeľ / Vážená pani riaditeľka,
vážení pedagógovia,

dovoľte mi osloviť Vás s ponukou odborných vzdelávacích aktivít Inštitútu psychológie, sociálnej práce a spirituality pod vedením ThLic. PhDr. Márie Andrey Tolnayovej, PhD.

Ponúkame Vám:
1. Workshop pre pedagogické kolektívy: „Komunikácia – základný pracovný nástroj“ (3-hodinový interaktívny program zameraný na prevenciu konfliktov, empatiu, transakčnú analýzu a pracovný rozhovor; cena pre školy: 500 € – 650 €).
2. Sociálno-psychologický výcvik pre žiakov 2. stupňa ZŠ a študentov SŠ: „Cesta k emocionálnej zrelosti“ (10-hodinový program zameraný na sebapoznanie, vzťahy a odolnosť; cena: 500 € vrátane cestovného a pracovných zošitov pre frekventantov).

Viac informácií, obsahy tém a možnost rezervácie termínu nájdete na našej webovej stránke.

S úctou a prianím príjemného dňa,

ThLic. PhDr. Mária Andrea Tolnayová, PhD.
Inštitút psychológie, sociálnej práce a spirituality
E-mail: [Váš e-mail]
Tel: [Váš telefón]</textarea>
                    </div>
                    <button onclick="copyEmail('skoly')" class="btn-primary" id="copy-btn-skoly">📋 Skopírovať e-mail pre školy</button>
                </div>
            </div>

            <div id="tab-firmy" class="tab-pane" style="display: none;">
                <div style="background: var(--bg-color); padding: 2rem; border-radius: 6px; border: 1px solid var(--border-color); margin-bottom: 1.5rem;">
                    <h3 class="serif" style="margin-bottom: 0.5rem;">E-mailová ponuka pre firmy a pracovné kolektívy</h3>
                    <p style="color: var(--text-muted); margin-bottom: 1rem; font-size: 0.9rem;">Skopírujte text nižšie a pošlite ho HR manažérom alebo vedeniu spoločností.</p>
                    
                    <div class="form-group">
                        <label>Predmet e-mailu:</label>
                        <input type="text" id="email-subject-firmy" class="form-control" value="Workshop pre firemný kolektív: Komunikácia – základný pracovný nástroj" readonly>
                    </div>
                    <div class="form-group">
                        <label>Text e-mailu:</label>
                        <textarea id="email-body-firmy" class="form-control" rows="12" readonly>Vážený manažment, vážení partneri,

v dnešnej dynamickej dobe je efektívna a zdravá komunikácia kľúčom k úspechu každého pracovného kolektívu. Dovoľte mi ponúknuť Vám špecializovaný 3-hodinový workshop z dielne Inštitútu psychológie, sociálnej práce a spirituality.

Téma: Komunikácia – základný pracovný nástroj
Lektor: ThLic. PhDr. Mária Andrea Tolnayová, PhD.
Obsah kurzu zahŕňa 12 kľúčových oblastí (základné princípy komunikácie, druhy komunikácie, práca s klamami a ilúziami, emočná inteligencia, empatia, riešenie konfliktov, transakčná analýza, asertivita, pracovný protokol, rozhovor a telefonovanie).

Cena pre firmy: 600 € – 750 €. Termín a časový rozvrh radi prispôsobíme potrebám Vášho kolektívu.

Tešíme sa na prípadnú spoluprácu.

S úctou,

ThLic. PhDr. Mária Andrea Tolnayová, PhD.
Inštitút psychológie, sociálnej práce a spirituality
E-mail: [Váš e-mail]
Tel: [Váš telefón]</textarea>
                    </div>
                    <button onclick="copyEmail('firmy')" class="btn-primary" id="copy-btn-firmy">📋 Skopírovať e-mail pre firmy</button>
                </div>
            </div>
        </section>

        <!-- ORDER FORM -->
        <section id="objednavka" class="card">
            <span class="tag">Objednávka a dopyt termínu</span>
            <h2 class="section-title">Rezervácia workshopu alebo výcviku</h2>
            <p style="color: var(--text-muted); margin-bottom: 1.5rem;">Vyberte si požadovaný program a pripravte štruktúrovaný dopyt pre <strong>ThLic. PhDr. Mária Andrea Tolnayová, PhD.</strong> Termín, časový rozvrh aj prípadné zameranie na konkrétne témy prispôsobíme potrebám Vášho kolektívu alebo triedy.</p>
            
            {% with messages = get_flashed_messages() %}
              {% if messages %}
                <div style="background: #e6f4ea; color: #137333; padding: 1rem; border-radius: 6px; margin-bottom: 1.5rem;">
                  {{ messages[0] }}
                </div>
              {% endif %}
            {% endwith %}

            <form method="POST" action="/objednat">
                <div class="grid-2">
                    <div>
                        <div class="form-group">
                            <label>Vybraný program</label>
                            <select name="program" class="form-control">
                                <option>Komunikácia – základný pracovný nástroj (Pre školy: 500 € – 650 € | Pre firmy: 600 € – 750 €)</option>
                                <option>Cesta k emocionálnej zrelosti (Výcvik ZŠ/SŠ: 500 €)</option>
                            </select>
                        </div>
                        <div class="form-group">
                            <label>Názov školy alebo firmy *</label>
                            <input type="text" name="nazov" class="form-control" placeholder="napr. ZŠ s MŠ / Názov spoločnosti" required>
                        </div>
                        <div class="form-group">
                            <label>Kontaktná osoba *</label>
                            <input type="text" name="kontakt" class="form-control" placeholder="Meno a priezvisko" required>
                        </div>
                    </div>
                    <div>
                        <div class="form-group">
                            <label>Váš e-mail *</label>
                            <input type="email" name="email" class="form-control" placeholder="meno@organizacia.sk" required>
                        </div>
                        <div class="form-group">
                            <label>Orientačný termín a mesto</label>
                            <input type="text" name="termin" class="form-control" placeholder="napr. marec, Košice">
                        </div>
                        <div class="form-group">
                            <label>Počet účastníkov / doplňujúce požiadavky</label>
                            <textarea name="poznamka" class="form-control" rows="3" placeholder="Približný počet pedagógov, zamestnancov alebo žiakov..."></textarea>
                        </div>
                    </div>
                </div>
                <button type="submit" class="btn-primary" style="margin-top: 1rem;">Vytvoriť súhrn objednávky</button>
            </form>
        </section>
    </main>

    <footer>
        <div style="display: flex; align-items: center; gap: 1rem;">
            <img src="/web-logo-institut-transparent-1200-0a21a2bb.png" alt="Inštitút logo" style="height: 40px; width: auto;">
            <div>
                <strong>Inštitút psychológie, sociálnej práce a spirituality</strong>
                <div style="font-size: 0.9rem; color: var(--text-muted);">ThLic. PhDr. Mária Andrea Tolnayová, PhD.</div>
            </div>
        </div>
        <nav style="display: flex; gap: 1.5rem; flex-wrap: wrap;">
            <a href="#workshopy">Workshopy</a>
            <a href="#vycvik">Cesta k emocionálnej zrelosti</a>
            <a href="#letak">A4 Leták & E-maily</a>
            <a href="#objednavka">Objednávka</a>
        </nav>
    </footer>

    <script>
        function switchTab(type, event) {
            document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
            document.querySelectorAll('.tab-pane').forEach(pane => pane.style.display = 'none');
            
            event.target.classList.add('active');
            const targetPane = document.getElementById('tab-' + type);
            if (targetPane) {
                targetPane.style.display = 'block';
            }
        }

        function copyEmail(type) {
            const subject = document.getElementById('email-subject-' + type).value;
            const body = document.getElementById('email-body-' + type).value;
            const fullText = "Predmet: " + subject + "\n\n" + body;
            
            navigator.clipboard.writeText(fullText).then(() => {
                const btn = document.getElementById('copy-btn-' + type);
                const originalText = btn.innerText;
                btn.innerText = "✅ Úspešne skopírované do schránky!";
                btn.style.backgroundColor = "#137333";
                setTimeout(() => {
                    btn.innerText = originalText;
                    btn.style.backgroundColor = "";
                }, 3000);
            }).catch(err => {
                alert('Nepodarilo sa skopírovať text: ' + err);
            });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/objednat', methods=['POST'])
def objednat():
    nazov = request.form.get('nazov')
    flash(f'Ďakujeme za vašu objednávku/dopyt pre {nazov}! Budeme vás čoskoro kontaktovať.')
    return redirect(url_for('index') + '#objednavka')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
