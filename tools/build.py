"""Genera le pagine reperto dei QR. Rilanciare dopo ogni modifica: python3 tools/build.py"""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """
:root{color-scheme:dark;--desk:#1b1a17;--card:#efe2c4;--ink:#231d14;--mut:#6b5d45;--red:#a3171c;--line:#cdbb93}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--desk);color:var(--ink);font:16px/1.55 Inter,system-ui,-apple-system,sans-serif}
.wrap{max-width:640px;margin:0 auto;padding:clamp(14px,4vw,40px) 14px 32px}
.tab{display:inline-block;background:var(--card);padding:7px 16px 5px;border-radius:10px 10px 0 0;font:14px 'Special Elite',ui-monospace,monospace}
.card{background:var(--card);border-radius:0 12px 12px 12px;padding:clamp(18px,5vw,32px);box-shadow:0 18px 40px rgba(0,0,0,.5);position:relative}
.stamp{position:absolute;top:18px;right:16px;border:3px double var(--red);color:var(--red);font:13px 'Special Elite',ui-monospace,monospace;padding:3px 9px;transform:rotate(6deg);opacity:.85}
.kind{padding-right:96px;font:13px 'Special Elite',ui-monospace,monospace;color:var(--red);letter-spacing:.5px;margin:0 0 4px}
h1{font:400 clamp(26px,6.5vw,36px)/1.1 'Special Elite',ui-monospace,monospace;margin:0 0 14px;padding-right:90px;text-wrap:balance}
dl{display:grid;grid-template-columns:7.5em 1fr;gap:4px 12px;margin:0 0 18px;font-size:15px}
dt{color:var(--mut)}dd{margin:0}
.media{background:#111;border-radius:8px;overflow:hidden}
video,iframe{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:contain;border:0;background:#000}
audio{display:block;width:100%;padding:14px;background:#2a251b}
.wave{display:flex;align-items:center;gap:3px;height:54px;padding:0 14px;background:#2a251b}
.wave i{flex:1;background:#d9c79e;border-radius:2px;opacity:.55}
.note{font-size:14px;color:var(--mut);margin:14px 0 0}
.foot{color:#9c9282;font-size:12px;text-align:center;margin-top:18px}
"""

HEAD = """<!DOCTYPE html><html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Special+Elite&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>{css}</style></head><body><div class="wrap">"""

FOOT = """<p class="foot">Caso 001 «Ultimo Servizio» · contenuto di gioco: nomi, enti e fatti sono inventati.</p></div></body></html>"""

def wave():
    import math
    return '<div class="wave" aria-hidden="true">' + ''.join(
        f'<i style="height:{int(18+30*abs(math.sin(i*0.7)*math.cos(i*0.23)))}px"></i>' for i in range(48)) + '</div>'

def page(slug, kind, title, meta, player, note):
    rows = ''.join(f'<dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd>' for k, v in meta)
    body = (HEAD.format(title=html.escape(title), css=CSS) +
            '<div class="tab">Proc. pen. n. 4471/25</div><div class="card"><div class="stamp">Reperto</div>'
            f'<p class="kind">{html.escape(kind)}</p><h1>{html.escape(title)}</h1><dl>{rows}</dl>'
            f'<div class="media">{player}</div><p class="note">{html.escape(note)}</p></div>' + FOOT)
    d = os.path.join(ROOT, 'c001', slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(body)

def audio(f):
    return wave() + f'<audio controls preload="metadata" src="../media/{f}"></audio>'

def video(f):
    return f'<video controls playsinline preload="metadata" src="../media/{f}"></video>'

# Q1: il file da 35 MB resta su Google Drive (player incorporato)
DRIVE_TG = 'https://drive.google.com/file/d/1tk3LhIpaAQbSU8ZVPKlj2XhCRPe8t6yT/preview'

page('tg', 'Reperto video · fonte aperta', 'Servizio TG «Lazio Sera»',
     [('Data', '16.11.2025, ed. 19:30'), ('Durata', '1 min 02 s'), ('Fonte', 'Emittente regionale, copia acquisita')],
     video('tg_lazio_sera.mp4') if os.path.exists(os.path.join(ROOT, 'c001', 'media', 'tg_lazio_sera.mp4'))
     else f'<iframe src="{DRIVE_TG}" allow="autoplay; fullscreen" allowfullscreen></iframe>',
     'Servizio andato in onda la sera del ritrovamento. Copia acquisita agli atti.')
page('segreteria', 'Reperto audio · rep. 2', 'Segreteria telefonica di Ottavio Ferri',
     [('Messaggi', '3, dal 13 al 15.11.2025'), ('Durata', '1 min 06 s'), ('Fonte', 'Estrazione forense del telefono, 25.11.2025')],
     audio('segreteria_ottavio.mp3'),
     'Messaggi in segreteria non ascoltati, recuperati dal telefono della vittima.')
page('samir', 'Reperto audio · registrazione di servizio', 'Dichiarazione di Samir Haddad',
     [('Data', '16.11.2025, ore 10:50'), ('Durata', '1 min 18 s'), ('Agente', 'Ag. Sc. G. Perrone')],
     audio('dichiarazione_samir.mp3'),
     'Registrazione integrale delle sommarie informazioni rese sul posto (vedi verbale D24).')
page('112', 'Reperto audio · NUE 112', 'Chiamata di emergenza del 16 novembre',
     [('Data', '16.11.2025, ore 07:42'), ('Durata', '51 s'), ('Chiamante', 'Haddad Samir')],
     audio('112_samir.mp3'),
     'Registrazione della chiamata al Numero Unico di Emergenza che ha dato avvio all\'intervento.')
page('cam02', 'Reperto video · videosorveglianza', 'CAM 02 — Farmacia Mastro Giorgio',
     [('Data', '16.11.2025'), ('Orario', '00:59:41 – 00:59:47'), ('Fonte', 'Telecamera esterna della farmacia')],
     video('cam02_0059.mp4'),
     'Clip acquisita dal sistema di videosorveglianza. Qualità insufficiente per il riconoscimento facciale.')

# Pagina indice del sito (nessuno spoiler)
open(os.path.join(ROOT, 'index.html'), 'w').write(
    HEAD.format(title='Archivio casi', css=CSS) +
    '<div class="card"><h1>Archivio casi</h1><p>Questo archivio contiene i reperti multimediali dei casi. '
    'Si apre inquadrando i QR stampati nel fascicolo.</p></div>' + FOOT)
print('ok')
