"""Build the free bilingual P.E.A.C.E. printables (A4 PDF) for nazieraaziz.com/peace/sumber/.

Usage (from the repository root):
    python3 scripts/peace-pdf/bina.py /tmp/peace-html     # writes HTML + senarai.json
    node scripts/peace-pdf/cetak.js /tmp/peace-html       # prints each HTML to peace/pdf/<name>.pdf

Week text for the short guides comes from _data/peace_minggu/m1..m4.yml, so edit it there.
"""
import json, os, sys, html
import yaml
from ikon import svg, WAJAH, AKTIVITI, RUTIN

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/peace-html'
os.makedirs(OUT, exist_ok=True)
e = html.escape

MINGGU = [yaml.safe_load(open(os.path.join(ROOT, '_data', 'peace_minggu', f'm{n}.yml'), encoding='utf-8')) for n in range(1, 5)]
WARNA = {'sage': ('#E1EADD', '#46664F'), 'blue': ('#E0ECF4', '#3B6580'), 'peach': ('#F7E1D3', '#94512F'), 'sand': ('#F3ECDD', '#7A6233')}

CSS = """
@page { size: A4; margin: 11mm 12mm 15mm; }
@page landscape { size: A4 landscape; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font: 400 10.5pt/1.45 "Source Sans 3", "Segoe UI", Arial, sans-serif; color: #34313A; }
h1, h2, h3 { font-family: "DM Serif Display", Georgia, serif; font-weight: 400; margin: 0; color: #34313A; }
.en { color: #6A6570; font-style: italic; }
.top { display: flex; justify-content: space-between; align-items: center; padding: 3mm 5mm; border-radius: 4mm; background: var(--bg); color: var(--fg); font-weight: 700; font-size: 9pt; letter-spacing: .06em; text-transform: uppercase; }
.top span:last-child { font-weight: 600; letter-spacing: 0; text-transform: none; }
.title { margin: 5mm 0 3mm; }
.title h1 { font-size: 22pt; line-height: 1.1; }
.title p { font-size: 14pt; margin: 1mm 0 0; }
.who { display: flex; gap: 6mm; margin: 0 0 4mm; font-size: 10pt; }
.who span { flex: 1; border-bottom: 1px solid #BDB6AA; padding-bottom: 1mm; }
.howto { background: #FBF7EF; border: 1px solid #E6DFD2; border-radius: 3mm; padding: 3mm 4mm; margin-bottom: 4mm; font-size: 9.5pt; }
.howto b { color: var(--fg); }
.howto ol { margin: 1mm 0 0; padding-left: 5mm; }
table { width: 100%; table-layout: fixed; border-collapse: separate; border-spacing: 0; font-size: 9.5pt; }
th { background: var(--bg); color: #34313A; text-align: left; vertical-align: bottom; padding: 2mm 2.5mm; font-weight: 600; border: 1px solid #D9D1C4; }
th .en { display: block; font-weight: 400; }
td { border: 1px solid #D9D1C4; padding: 1.5mm 2.5mm; vertical-align: top; }
td.lbl { background: #FBF7EF; font-weight: 600; width: 22%; }
td.lbl .en { display: block; font-weight: 400; }
.box { border: 1px solid #D9D1C4; border-radius: 3mm; padding: 2.5mm 4mm; margin-top: 3mm; break-inside: avoid; }
.box h3 { font-size: 12.5pt; color: var(--fg); }
.box h3 .en { font-family: "Source Sans 3", Arial, sans-serif; font-size: 9.5pt; color: #6A6570; }
.lines { margin-top: 2mm; }
.lines div { height: 7mm; border-bottom: 1px dotted #BDB6AA; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; }
.grid2 .box { margin-top: 0; }
.foot { position: fixed; bottom: -8mm; left: 0; right: 0; display: flex; justify-content: space-between; font-size: 7.5pt; color: #7A747F; }
.page { break-after: page; }
.page:last-child { break-after: auto; }
.cards { display: grid; gap: 0; border-top: 1px dashed #A9A196; border-left: 1px dashed #A9A196; }
.card { border-right: 1px dashed #A9A196; border-bottom: 1px dashed #A9A196; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: 4mm; }
.card .in { width: 100%; height: 100%; border-radius: 4mm; background: var(--cbg, #F3ECDD); color: var(--cfg, #34313A); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2mm; }
.card b { font-size: 15pt; font-weight: 700; color: #34313A; line-height: 1.1; }
.card .en { font-size: 11pt; }
.card svg { width: 46%; height: auto; }
.card .blank { width: 60%; height: 58%; border: 1.5px dashed currentColor; border-radius: 3mm; display: grid; place-items: center; font-size: 8.5pt; color: #6A6570; padding: 2mm; }
.cutnote { font-size: 8.5pt; color: #6A6570; margin: 0 0 2mm; }
.check { display: inline-block; width: 4mm; height: 4mm; border: 1.2px solid #6A6570; border-radius: 1mm; vertical-align: -0.6mm; margin-right: 1.5mm; }
.small { font-size: 8.5pt; color: #6A6570; }
.steps { margin: 0; padding-left: 5mm; }
.steps li { margin-bottom: 1mm; }
.g-week { break-before: page; }
.g-week:first-of-type { break-before: auto; }
.g-week h2 { font-size: 18pt; margin: 4mm 0 1mm; }
.g-week h3 { font-size: 12.5pt; margin: 3.5mm 0 1mm; color: var(--fg); }
.g-week p, .g-week li { font-size: 10pt; }
.tip { background: #E0ECF4; border-radius: 2.5mm; padding: 2mm 3mm; font-size: 9pt; margin-top: 1.5mm; }
"""

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap">'


def bi(ms, en, sep=' / '):
    return f'{e(ms)}<span class="en">{sep}{e(en)}</span>'


def page_wrap(body, week=None, landscape=False, colour='sage'):
    bg, fg = WARNA[colour]
    foot = ''
    orient = '@page { size: A4 landscape; }' if landscape else ''
    return (f'<!doctype html><html lang="ms"><head><meta charset="utf-8">{FONTS}<style>{CSS}{orient}'
            f':root{{--bg:{bg};--fg:{fg};}}</style></head><body>{foot}{body}</body></html>')


def top(week_no, label_ms='Lembaran kerja', label_en='Worksheet'):
    wk = f'Minggu {week_no} · Week {week_no}' if week_no else 'P.E.A.C.E.'
    return f'<div class="top"><span>P.E.A.C.E. · {e(label_ms)} / {e(label_en)}</span><span>{wk}</span></div>'


def title(ms, en):
    return f'<div class="title"><h1>{e(ms)}</h1><p class="en">{e(en)}</p></div>'


def who(fields=(('Nama anak', "Child's name"), ('Tarikh', 'Date'))):
    return '<div class="who">' + ''.join(f'<span>{bi(a, b)}:</span>' for a, b in fields) + '</div>'


def howto(items):
    lis = ''.join(f'<li>{bi(a, b, " — ")}</li>' for a, b in items)
    return f'<div class="howto"><b>Cara guna / How to use</b><ol>{lis}</ol></div>'


def box(ms, en, n_lines=3, extra=''):
    lines = '<div class="lines">' + '<div></div>' * n_lines + '</div>' if n_lines else ''
    return f'<div class="box"><h3>{e(ms)} <span class="en">/ {e(en)}</span></h3>{extra}{lines}</div>'


def table(headers, rows, row_h='13mm', first_col=None):
    th = ''.join(f'<th>{e(a)}<span class="en">{e(b)}</span></th>' for a, b in headers)
    body = ''
    for i in range(rows if isinstance(rows, int) else len(rows)):
        cells = ''
        for j in range(len(headers)):
            if j == 0 and first_col:
                a, b = first_col[i]
                cells += f'<td class="lbl" style="height:{row_h}">{e(a)}<span class="en">{e(b)}</span></td>'
            else:
                cells += f'<td style="height:{row_h}"></td>'
        body += f'<tr>{cells}</tr>'
    return f'<table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'


def cards(items, cols, rows, card_h, colours=None):
    out = f'<div class="cards" style="grid-template-columns:repeat({cols},1fr)">'
    for i, it in enumerate(items):
        cbg, cfg = (colours[i % len(colours)] if colours else ('#F3ECDD', '#7A6233'))
        out += f'<div class="card" style="height:{card_h}"><div class="in" style="--cbg:{cbg};--cfg:{cfg}">{it}</div></div>'
    return out + '</div>'


PASTEL = [WARNA['sage'], WARNA['blue'], WARNA['peach'], WARNA['sand']]
DOCS = []


def save(name, body, landscape=False, colour='sage'):
    path = os.path.join(OUT, name + '.html')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(page_wrap(body, landscape=landscape, colour=colour))
    DOCS.append({'html': path, 'pdf': name + '.pdf', 'landscape': landscape})


# ---------- Week 1 ----------
save('p1-dunia-emosi-anak-saya', top(1) + title('Dunia Emosi Anak Saya', "My Child's Emotional World") + who() + howto([
    ('Pilih 2–3 waktu biasa dalam sehari dan perhati tanpa mengganggu.', 'Choose 2–3 ordinary times of day and observe without interrupting.'),
    ('Tulis apa yang anda lihat, bukan tafsiran.', 'Write what you see, not your interpretation.'),
    ('Teka emosinya. Tidak mengapa jika belum pasti.', "Guess the emotion. It's fine to be unsure."),
]) + table([('Situasi', 'Situation'), ('Apa yang saya lihat', 'What I saw'), ('Emosi yang mungkin', 'Possible emotion'), ('Tanda awal?', 'Early sign?')], 8, '15mm')
     + box('Corak yang saya perasan', 'Patterns I noticed', 3))

faces = [('gembira', 'Gembira', 'Happy'), ('sedih', 'Sedih', 'Sad'), ('marah', 'Marah', 'Angry'), ('takut', 'Takut', 'Scared'),
         ('terkejut', 'Terkejut', 'Surprised'), ('penat', 'Penat', 'Tired'), ('risau', 'Risau', 'Worried'), ('tenang', 'Tenang', 'Calm')]
face_cards = [f'{svg(WAJAH[k])}<b>{e(ms)}</b><span class="en">{e(en)}</span>' for k, ms, en in faces]
blank_cards = ['<span class="blank">Lukis atau tampal foto<br><i>Draw or paste a photo</i></span><b>&nbsp;</b><span class="en">&nbsp;</span>'] * 8
save('p1-kad-emosi', '<div class="page">' + top(1, 'Kad emosi', 'Emotion cards') + title('Kad Mengenal Emosi', 'Emotion Recognition Cards')
     + '<p class="cutnote">Cetak, gunting di garisan putus-putus dan laminate jika boleh. Mulakan dengan 2–4 kad sahaja. / Print, cut along the dashed lines and laminate if you can. Start with just 2–4 cards.</p>'
     + cards(face_cards, 2, 4, '52mm', PASTEL) + '</div><div class="page">' + top(1, 'Kad emosi', 'Emotion cards')
     + '<p class="cutnote" style="margin-top:4mm">Kad kosong: guna foto anak, ahli keluarga atau watak kegemaran, dan tulis nama emosi. / Blank cards: use photos of your child, family or a favourite character, and write the emotion.</p>'
     + cards(blank_cards, 2, 4, '56mm', PASTEL) + '</div>')

save('p1-profil-komunikasi', top(1) + title('Profil Komunikasi Anak Saya', "My Child's Communication Profile") + who() + '<div class="grid2">'
     + box('Cara anak meminta sesuatu', 'How my child asks for things', 3, '<p class="small">Perkataan, menunjuk, menarik tangan, gambar, AAC, bunyi… / Words, pointing, pulling my hand, pictures, AAC, sounds…</p>')
     + box('Cara anak berkata “tidak”', 'How my child says “no”', 3)
     + box('Tanda anak perlukan rehat atau tidak selesa', 'Signs my child needs a break or feels uncomfortable', 3)
     + box('Apa yang membantu anak memahami saya', 'What helps my child understand me', 3, '<p class="small">Arahan pendek, gambar, tunjuk cara, masa menunggu… / Short instructions, pictures, showing, waiting time…</p>')
     + '</div>' + box('Minat dan kekuatan anak', "My child's interests and strengths", 3)
     + '<div class="box"><h3>Kamus kecil anak saya <span class="en">/ My child\'s mini dictionary</span></h3><p class="small">Perkataan, bunyi, isyarat atau gerak badan istimewa dan maksudnya. / Special words, sounds, signs or movements and what they mean.</p>'
     + table([('Anak buat / sebut', 'My child does / says'), ('Maksudnya', 'It means')], 4, '9mm') + '</div>')

# ---------- Week 2 ----------
save('p2-peta-pencetus-emosi', top(2) + title('Peta Pencetus Emosi', 'Emotional Trigger Map') + who() + howto([
    ('Fikirkan 3–5 kejadian baru-baru ini ketika anak sangat tertekan.', 'Think of 3–5 recent moments when your child was very distressed.'),
    ('Catat apa yang berlaku sebelumnya, kemudian tandakan kategori.', 'Note what happened before, then mark the category.'),
]) + table([('Di mana / bila', 'Where / when'), ('Siapa ada', 'Who was there'), ('Apa berlaku sebelumnya', 'What happened before'), ('Kategori', 'Category')], 5, '15mm')
     + '<div class="grid2" style="margin-top:4mm">'
     + box('Deria', 'Sensory', 2) + box('Perubahan rutin', 'Change of routine', 2)
     + box('Keperluan badan (lapar, penat, sakit)', 'Body needs (hungry, tired, unwell)', 2) + box('Komunikasi dan sosial', 'Communication and social', 2)
     + '</div>' + box('Zon selesa anak: tempat, aktiviti, orang', "My child's comfort zones: places, activities, people", 2))

senses = [('Bunyi', 'Sound'), ('Penglihatan', 'Sight'), ('Sentuhan', 'Touch'), ('Rasa', 'Taste'), ('Bau', 'Smell'),
          ('Pergerakan & imbangan', 'Movement & balance'), ('Isyarat badan (lapar, tandas, sakit)', 'Body signals (hunger, toilet, pain)')]
save('p2-profil-deria-anak-saya', top(2) + title('Profil Deria Anak Saya', "My Child's Sensory Profile") + who() + howto([
    ('Untuk setiap deria, tulis apa yang anak elak dan apa yang anak cari.', 'For each sense, write what your child avoids and what they seek.'),
    ('Pilih satu perubahan kecil untuk dicuba, kemudian perhati.', 'Choose one small change to try, then observe.'),
]) + table([('Deria', 'Sense'), ('Anak elak / tidak suka', 'Avoids / dislikes'), ('Anak cari / suka', 'Seeks / enjoys'), ('Perubahan kecil untuk dicuba', 'Small change to try')], 7, '22mm', senses)
     + '<p class="small" style="margin-top:3mm">Jika anda bimbang tentang keperluan deria anak, juru terapi carakerja boleh membuat penilaian. / If you are concerned about your child\'s sensory needs, an occupational therapist can assess them.</p>')

days = [('Isnin', 'Mon'), ('Selasa', 'Tue'), ('Rabu', 'Wed'), ('Khamis', 'Thu'), ('Jumaat', 'Fri'), ('Sabtu', 'Sat'), ('Ahad', 'Sun')]
save('p2-log-pemerhatian-harian', top(2) + title('Log Pemerhatian Harian', 'Daily Observation Log')
     + table([('Hari', 'Day'), ('Sebelum: apa berlaku dahulu?', 'Before: what happened first?'), ('Semasa: apa anak lakukan?', 'During: what did my child do?'),
              ('Selepas: apa berlaku kemudian?', 'After: what happened next?'), ('Apa yang membantu?', 'What helped?')], 7, '17mm', days)
     + '<p class="small" style="margin-top:2mm">Catat juga hari yang baik. Format Sebelum–Semasa–Selepas berasaskan kaedah pemerhatian ABC. / Note the good days too. The Before–During–After format is based on the ABC observation method.</p>',
     landscape=True, colour='blue')

# ---------- Week 3 ----------
kit = [('Sentuhan', 'Touch', [('Mainan picit', 'Squeeze toy'), ('Kain atau patung lembut', 'Soft cloth or toy')]),
       ('Bunyi', 'Sound', [('Fon kepala peredam bunyi', 'Noise-reducing headphones'), ('Muzik perlahan', 'Soft music')]),
       ('Penglihatan', 'Sight', [('Buku kegemaran', 'Favourite book'), ('Foto keluarga', 'Family photos')]),
       ('Pergerakan', 'Movement', [('Bola untuk dipeluk atau ditolak', 'Ball to hug or push'), ('Ruang untuk melompat', 'Space to jump')]),
       ('Visual', 'Visual', [('Kad emosi', 'Emotion cards'), ('Kad pilihan aktiviti tenang', 'Calm activity choice cards')])]
rows = ''
for gms, gen, items in kit:
    for i, (a, b) in enumerate(items):
        g = f'<td class="lbl" rowspan="{len(items)}">{e(gms)}<span class="en">{e(gen)}</span></td>' if i == 0 else ''
        rows += f'<tr>{g}<td><span class="check"></span>{bi(a, b)}</td><td></td><td></td></tr>'
for _ in range(2):
    rows += '<tr><td class="lbl">Lain-lain<span class="en">Other</span></td><td style="height:7mm"><span class="check"></span></td><td></td><td></td></tr>'
save('p3-kit-sokongan-tenang', top(3) + title('Senarai Semak Kit Sokongan Tenang', 'Calm Support Toolkit Checklist') + who() + howto([
    ('Pilih 4–6 barang yang anda tahu menenangkan anak. Pastikan semuanya selamat untuk umurnya.', "Choose 4–6 things you know calm your child. Make sure all are safe for their age."),
    ('Perkenalkan kit ketika anak tenang. Catat apa yang membantu.', 'Introduce the kit when your child is calm. Note what helps.'),
]) + f'<table><thead><tr><th>Deria<span class="en">Sense</span></th><th>Barang<span class="en">Item</span></th><th style="width:16%">Sudah cuba?<span class="en">Tried?</span></th><th style="width:22%">Membantu?<span class="en">Did it help?</span></th></tr></thead><tbody>{rows}</tbody></table>'
     + box('Sudut tenang saya: di mana dan apa yang ada', 'Our calm corner: where and what is in it', 2), colour='peach')

steps_ms = ['Jaga diri dahulu: tarik nafas perlahan.', 'Kurangkan kata-kata: “Ibu ada di sini.”', 'Kurangkan bunyi dan cahaya.', 'Pastikan anak selamat. Kekal dekat.', 'Tunggu. Bila tenang, namakan perasaan.']
steps_en = ['Look after yourself first: breathe slowly.', 'Fewer words: “I\'m here.”', 'Lower the noise and light.', 'Keep your child safe. Stay close.', 'Wait. Once calm, name the feeling.']
def remind(lang):
    st = steps_ms if lang == 'ms' else steps_en
    h = 'Ko-regulasi: 5 langkah' if lang == 'ms' else 'Co-regulation: 5 steps'
    lis = ''.join(f'<li>{e(s)}</li>' for s in st)
    return f'<div style="text-align:left;width:100%;padding:2mm 5mm"><b style="font-size:14pt;font-family:\'DM Serif Display\',serif;font-weight:400">{h}</b><ol class="steps" style="margin-top:2mm;font-size:10.5pt">{lis}</ol></div>'
save('p3-kad-peringatan-ko-regulasi', top(3, 'Kad peringatan', 'Reminder card') + title('Kad Peringatan Ko-regulasi', 'Co-regulation Reminder Card')
     + '<p class="cutnote">Gunting, lipat atau laminate. Tampal di peti sejuk atau simpan di dompet. / Cut out, fold or laminate. Stick on the fridge or keep in your wallet.</p>'
     + cards([remind('ms'), remind('en'), remind('ms'), remind('en')], 2, 2, '72mm', [WARNA['peach'], WARNA['blue']])
     + '<p class="small" style="margin-top:4mm">Ketika meltdown, bukan masa untuk mengajar atau memberi akibat. Jika ada risiko kecederaan, utamakan keselamatan dan dapatkan bantuan profesional. / A meltdown is not the time to teach or give consequences. If there is a risk of harm, put safety first and seek professional help.</p>',
     colour='peach')

acts = [('lompat', 'Melompat', 'Jump'), ('peluk', 'Peluk bantal', 'Hug a pillow'), ('buih', 'Tiup buih', 'Blow bubbles'), ('buku', 'Baca buku', 'Read a book'),
        ('muzik', 'Dengar muzik', 'Listen to music'), ('sudut', 'Sudut tenang', 'Calm corner'), ('tolak', 'Tolak dinding', 'Wall push'), ('jalan', 'Berjalan', 'Go for a walk'),
        ('picit', 'Picit bola', 'Squeeze a ball'), ('fonkepala', 'Fon kepala', 'Headphones'), ('minum', 'Minum air', 'Drink water'), ('rehat', 'Rehat', 'Take a break')]
act_cards = [f'{svg(AKTIVITI[k])}<b>{e(ms)}</b><span class="en">{e(en)}</span>' for k, ms, en in acts]
save('p3-kad-pilihan-aktiviti-tenang', top(3, 'Kad pilihan', 'Choice cards') + title('Kad Pilihan Aktiviti Tenang', 'Calm Activity Choice Cards')
     + '<p class="cutnote">Pilih kad yang sesuai dengan anak. Tunjukkan 2–3 pilihan sahaja pada satu masa. / Choose the cards that suit your child. Offer just 2–3 choices at a time.</p>'
     + cards(act_cards, 3, 4, '52mm', PASTEL), colour='peach')

# ---------- Week 4 ----------
slots = ''.join(f'<div class="card" style="height:40mm"><div class="in" style="--cbg:#FBF7EF"><span class="small">{i}</span></div></div>' for i in range(1, 7))
board = ('<div class="cards" style="grid-template-columns:repeat(3,1fr)">' + slots + '</div>'
         '<div class="grid2" style="margin-top:6mm"><div class="box" style="text-align:center;background:#E1EADD;border:0"><h3 style="color:#46664F">Mula <span class="en">/ First</span></h3><div style="height:42mm"></div></div>'
         '<div class="box" style="text-align:center;background:#E0ECF4;border:0"><h3 style="color:#3B6580">Kemudian <span class="en">/ Then</span></h3><div style="height:42mm"></div></div></div>')
rut = [('bangun', 'Bangun', 'Wake up'), ('tandas', 'Tandas', 'Toilet'), ('gigi', 'Gosok gigi', 'Brush teeth'), ('mandi', 'Mandi', 'Bath'),
       ('baju', 'Pakai baju', 'Get dressed'), ('makan', 'Makan', 'Eat'), ('tadika', 'Tadika', 'Preschool'), ('kereta', 'Naik kereta', 'Car ride'),
       ('main', 'Main', 'Play'), ('kedai', 'Ke kedai', 'Shopping'), ('rehat', 'Rehat', 'Rest'), ('tidur', 'Tidur', 'Sleep')]
rut_cards = [f'{svg(RUTIN[k])}<b>{e(ms)}</b><span class="en">{e(en)}</span>' for k, ms, en in rut]
save('p4-jadual-visual-harian', '<div class="page">' + top(4, 'Jadual visual', 'Visual schedule') + title('Jadual Visual Harian', 'Daily Visual Schedule')
     + '<p class="cutnote">Tampal kad aktiviti mengikut urutan (pelekat Velcro atau pita). Gunakan papan Mula–Kemudian untuk peralihan. / Stick the activity cards in order (Velcro dots or tape). Use the First–Then board for transitions.</p>'
     + board + '</div><div class="page">' + top(4, 'Kad rutin', 'Routine cards')
     + '<p class="cutnote" style="margin-top:4mm">Gunting kad. Foto sebenar barang atau tempat juga boleh digunakan. / Cut out the cards. Real photos of objects or places work too.</p>'
     + cards(rut_cards, 4, 3, '52mm', PASTEL)
     + '<p class="cutnote" style="margin-top:4mm">Kad kosong / Blank cards</p>' + cards(blank_cards[:4], 4, 1, '48mm', PASTEL) + '</div>', colour='sand')

jur = ''
for m in MINGGU:
    bg, fg = WARNA[m['warna']]
    qs = ''.join(f'<p style="margin:2mm 0 0;font-weight:600">{bi(q["ms"], q["en"])}</p><div class="lines"><div></div><div></div></div>' for q in m['refleksi'])
    jur += f'<div class="box" style="border-color:{bg}"><h3 style="color:{fg}">Minggu {m["nombor"]}: {e(m["ms"])} <span class="en">/ Week {m["nombor"]}: {e(m["en"])}</span></h3>{qs}</div>'
final = [('Tiga perkara yang kini saya lebih faham tentang anak saya', 'Three things I now understand better about my child'),
         ('Strategi yang membantu, dan yang kurang sesuai', "Strategies that helped, and those that didn't suit"),
         ('Satu perkara untuk diteruskan, satu perkara baharu untuk dicuba', 'One thing to keep doing, one new thing to try'),
         ('Saya bangga dengan diri saya kerana…', "I'm proud of myself because…")]
jur += '<div class="box" style="break-before:page"><h3>Refleksi akhir <span class="en">/ Final reflection</span></h3>' + ''.join(
    f'<p style="margin:3mm 0 0;font-weight:600">{bi(a, b)}</p><div class="lines"><div></div><div></div><div></div></div>' for a, b in final) + '</div>'
save('p4-jurnal-refleksi-ibu-bapa', top(4, 'Jurnal', 'Journal') + title('Jurnal Refleksi Ibu Bapa', 'Parent Reflection Journal')
     + '<p class="cutnote">Tiada jawapan betul atau salah. Jurnal ini untuk anda. / There are no right or wrong answers. This journal is for you.</p>' + jur, colour='sand')

roles = [('Orang pertama yang membantu anak', 'First person to help the child'), ('Menjaga adik-beradik lain', 'Looks after other siblings'),
         ('Menyediakan sudut atau kit tenang', 'Prepares the calm corner or kit'), ('Berbincang selepas anak tenang', 'Talks it through once calm')]
save('p4-pelan-sokongan-emosi-keluarga', '<div class="page">' + top(4, 'Pelan keluarga', 'Family plan') + title('Pelan Sokongan Emosi Keluarga', 'Family Emotional Support Plan')
     + who((('Nama anak', "Child's name"), ('Umur', 'Age'), ('Tarikh', 'Date'))) + '<div class="grid2">'
     + box('Tentang saya', 'About me', 3, '<p class="small">Minat, kekuatan, perkara kegemaran (Minggu 1) / Interests, strengths, favourite things (Week 1)</p>')
     + box('Cara saya berkomunikasi', 'How I communicate', 3, '<p class="small">Daripada Profil Komunikasi / From the Communication Profile</p>')
     + box('Perkara yang sukar bagi saya', 'Things I find hard', 3, '<p class="small">Pencetus utama (Minggu 2) / Main triggers (Week 2)</p>')
     + box('Tanda awal saya tidak selesa', "Early signs I'm not OK", 3)
     + box('Apa yang membantu saya bertenang', 'What helps me calm down', 3, '<p class="small">Daripada Minggu 3 / From Week 3</p>')
     + box('Apa yang perlu dielak', 'What to avoid', 3) + '</div></div>'
     + '<div class="page">' + top(4, 'Pelan keluarga', 'Family plan')
     + '<div class="box"><h3>Peranan keluarga <span class="en">/ Family roles</span></h3>' + table([('Tugas', 'Task'), ('Siapa', 'Who')], len(roles), '9mm', roles) + '</div>'
     + box('Rutin harian yang membantu', 'Daily routines that help', 3)
     + '<div class="box"><h3>Orang yang boleh dihubungi <span class="en">/ People to contact</span></h3>'
     + table([('Peranan', 'Role'), ('Nama', 'Name'), ('Telefon', 'Phone')], 4, '8mm', [('Doktor', 'Doctor'), ('Guru / tadika', 'Teacher / preschool'), ('Ahli terapi', 'Therapist'), ('Keluarga', 'Family')]) + '</div>'
     + box('Dikongsi dengan', 'Shared with', 1) + box('Tarikh semakan seterusnya', 'Next review date', 1) + '</div>', colour='sand')

# ---------- Short guides (BM and EN separately) ----------
for lang in ('ms', 'en'):
    L = lambda d, k: d[k + '_' + lang] if (k + '_' + lang) in d else d[lang]
    body = ''
    for m in MINGGU:
        bg, fg = WARNA[m['warna']]
        wk = f'Minggu {m["nombor"]}' if lang == 'ms' else f'Week {m["nombor"]}'
        obj = ''.join(f'<li>{e(o[lang])}</li>' for o in m['objektif'])
        acts_html = ''
        for i, t in enumerate(m['topik'], 1):
            st = ''.join(f'<li>{e(s[lang])}</li>' for s in t['langkah'])
            tip = ' '.join(e(s[lang]) for s in t['sesuaikan'][:1])
            acts_html += f'<h3>{m["nombor"]}.{i} {e(t[lang])}</h3><ol class="steps">{st}</ol><div class="tip">{tip}</div>'
        refl = ''.join(f'<li>{e(q[lang])}</li>' for q in m['refleksi'])
        h_obj, h_ref = ('Objektif', 'Soalan refleksi') if lang == 'ms' else ('Objectives', 'Reflection questions')
        body += (f'<section class="g-week" style="--bg:{bg};--fg:{fg}"><div class="top"><span>P.E.A.C.E. · {wk}</span><span>nazieraaziz.com/peace</span></div>'
                 f'<h2>{e(m[lang])}</h2><p>{e(L(m, "fokus"))}</p><h3>{h_obj}</h3><ol class="steps">{obj}</ol>{acts_html}<h3>{h_ref}</h3><ol class="steps">{refl}</ol></section>')
    name = 'panduan-ringkas-bm' if lang == 'ms' else 'panduan-ringkas-en'
    path = os.path.join(OUT, name + '.html')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(page_wrap(body))
    DOCS.append({'html': path, 'pdf': name + '.pdf', 'landscape': False})

with open(os.path.join(OUT, 'senarai.json'), 'w') as f:
    json.dump({'out': os.path.join(ROOT, 'peace', 'pdf'), 'docs': DOCS}, f, indent=1)
print(len(DOCS), 'documents ->', OUT)
