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
        <a href="/" class="logo">Inštitút <span>psychológie</span></a>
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
                <div style="display: flex; gap: 1rem;">
                    <a href="#workshopy" class="btn-primary">Ponuka workshopov a výcvikov</a>
                    <a href="#letak" class="btn-outline">Tlačový leták a e-maily</a>
                </div>
            </div>
            <div class="hero-image">
                <img src="/IMG-20261207-WA0001.jpg" alt="Mária Andrea Tolnayová">
            </div>
        </section>

        <!-- WORKSHOPS -->
        <section id="workshopy" class="card">
            <span class="tag">Program 01 · Pre kolektívy pedagógov a firiem</span>
            <h2 class="section-title">Komunikácia – základný pracovný nástroj</h2>
            <p style="color: var(--text-muted); margin-bottom: 2rem;">Prakticky zameraný psychologický workshop podľa overenej lektorskej prezentácie. Posilňuje zdravú tímovú atmosféru, zvládanie náročných rozhovorov, empatiu a prevenciu konfliktov na pracovisku.</p>
            
            <div style="display: flex; justify-content: space-between; align-items: center; background: var(--bg-color); padding: 1.5rem; border-radius: 6px; margin-bottom: 2rem;">
                <div>
                    <strong>3-hodinový workshop</strong>
                    <div style="font-size: 0.9rem; color: var(--text-muted);">Pedagogický kolektív / firemný tím</div>
                </div>
                <div style="text-align: right;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: var(--accent-blue);">Školy: 500 € – 650 € | Firmy: 600 € – 750 €</div>
                </div>
            </div>

            <h3 class="serif" style="margin-top: 2rem;">Témy workshopu:</h3>
            <div class="topics-grid">
                <div class="topic-item"><span>01.</span> Základné princípy komunikácie</div>
                <div class="topic-item"><span>02.</span> Druhy komunikácie</div>
                <div class="topic-item"><span>03.</span> Klamy, ilúzie</div>
                <div class="topic-item"><span>04.</span> Chyby v sociálnej komunikácii</div>
                <div class="topic-item"><span>05.</span> Emočná inteligencia</div>
                <div class="topic-item"><span>06.</span> Empatia</div>
                <div class="topic-item"><span>07.</span> Riešenie konfliktov</div>
                <div class="topic-item"><span>08.</span> Transakčná analýza</div>
                <div class="topic-item"><span>09.</span> Asertivita</div>
                <div class="topic-item"><span>10.</span> Pracovný protokol</div>
                <div class="topic-item"><span>11.</span> Pracovný rozhovor</div>
                <div class="topic-item"><span>12.</span> Telefonovanie</div>
            </div>
        </section>

        <!-- TRAINING ZŠ/SŠ -->
        <section id="vycvik" class="card">
            <span class="tag">Program 02 · Pre žiakov 2. stupňa ZŠ a študentov SŠ</span>
            <h2 class="section-title">Cesta k emocionálnej zrelosti</h2>
            <p style="color: var(--text-muted); margin-bottom: 2rem;">Skupinový sociálno-psychologický výcvik zameraný na sebapoznanie, formovanie charakteru, zdravé vzťahy a odolnosť mladých ľudí v období dospievania.</p>

            <div style="display: flex; justify-content: space-between; align-items: center; background: var(--bg-color); padding: 1.5rem; border-radius: 6px; margin-bottom: 2rem;">
                <div>
                    <strong>10-hodinový sociálno-psychologický výcvik</strong>
                    <div style="font-size: 0.9rem; color: var(--text-muted);">V cene je zahrnuté cestovné, pracovné zošity pre frekventantov a pomôcky.</div>
                </div>
                <div style="text-align: right;">
                    <div style="font-size: 1.5rem; font-weight: 700; color: var(--accent-blue);">500 €</div>
                </div>
            </div>

            <div style="margin-bottom: 2rem; text-align: center;">
                <img src="/IMG-20261207-WA0002.jpg" alt="Cesta k emocionálnej zrelosti - obálka" style="max-width: 300px; border-radius: 6px; border: 1px solid var(--border-color);">
            </div>

            <div class="topics-grid">
                <div class="topic-item"><span>01.</span> Odkiaľ idem a kam smerujem</div>
                <div class="topic-item"><span>02.</span> Závislosť od rodičov verzus osamostatňovanie</div>
                <div class="topic-item"><span>03.</span> Partnerské vzťahy</div>
                <div class="topic-item"><span>04.</span> Socializácia</div>
                <div class="topic-item"><span>05.</span> Ja ako budúci rodič</div>
                <div class="topic-item"><span>06.</span> Riešenie konfliktov</div>
                <div class="topic-item"><span>07.</span> Konformita verzus zostať sám sebou</div>
                <div class="topic-item"><span>08.</span> Vydržať bolesť, strach a nežičlivosť osudu</div>
                <div class="topic-item"><span>09.</span> Sympatia a súcit</div>
                <div class="topic-item"><span>10.</span> Radosť z darovania bez reciprocity</div>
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
            <div style="text-align: center;">
                <img src="/IMG-20261207-WA0000.jpg" alt="Potvrdenie" style="max-width: 400px; border-radius: 6px; border: 1px solid var(--border-color);">
            </div>
        </section>

        <!-- FLYER & EMAIL SECTION -->
        <section id="letak" class="card">
            <span class="tag">Tlačový A4 leták a e-mailová ponuka</span>
            <h2 class="section-title">Stiahnite si podklady</h2>
            <p style="color: var(--text-muted); margin-bottom: 2rem;">Doplňte svoje kontaktné údaje a jedným kliknutím si vytlačte alebo uložte PDF leták pre školy a firmy, prípadne skopírujte hotový e-mail na rozposlanie.</p>
            <button onclick="window.print();" class="btn-primary">🖨️ Vytlačiť / Uložiť ako PDF (A4)</button>
        </section>

        <!-- ORDER FORM -->
        <section id="objednavka" class="card">
            <span class="tag">Objednávka a dopyt termínu</span>
            <h2 class="section-title">Rezervácia workshopu alebo výcviku</h2>
            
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
                                <option>Komunikácia – základný pracovný nástroj (Školy: 500 € – 650 € | Firmy: 600 € – 750 €)</option>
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
                            <textarea name="poznamka" class="form-control" rows="3" placeholder="Približný počet pedagógov..."></textarea>
                        </div>
                    </div>
                </div>
                <button type="submit" class="btn-primary" style="margin-top: 1rem;">Vytvoriť súhrn objednávky</button>
            </form>
        </section>
    </main>

    <footer>
        <div>
            <strong>Inštitút psychológie, sociálnej práce a spirituality</strong>
            <div style="font-size: 0.9rem; color: var(--text-muted);">ThLic. PhDr. Mária Andrea Tolnayová, PhD.</div>
        </div>
        <nav style="display: flex; gap: 1.5rem;">
            <a href="#workshopy">Workshopy</a>
            <a href="#vycvik">Výcvik</a>
            <a href="#lektorka">Lektorka</a>
            <a href="#objednavka">Objednávka</a>
        </nav>
    </footer>

</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/objednat', methods=['POST'])
def objednat():
    nazov = request.form.get('nazov')
    flash(f'Ďakujeme za vašu objednávku pre {nazov}! Budeme vás čoskoro kontaktovať.')
    return redirect(url_for('index') + '#objednavka')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
