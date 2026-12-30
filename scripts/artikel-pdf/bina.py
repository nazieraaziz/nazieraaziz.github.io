"""Bina PDF (BM dan EN) bagi setiap artikel di /artikel/, dengan nama penulis, notis hak cipta dan tera air.

  python scripts/artikel-pdf/bina.py            # hanya artikel yang baharu atau berubah
  python scripts/artikel-pdf/bina.py --semua    # bina semula semuanya

Hasil: pdf/artikel/naziera-aziz-<slug>-bm.pdf dan -en.pdf. Butang di halaman artikel muncul sendiri
apabila kedua-dua fail wujud (_includes/artikel-pdf.html). Perlu: beautifulsoup4 pillow pypdf cryptography,
dan Playwright untuk Node (cetak.js). GitHub Action pdf-artikel.yml menjalankan skrip ini secara automatik.

PDF dikunci daripada disalin dan diubah; cetakan dan pembaca skrin dibenarkan. Kunci ini hanya menyukarkan
penyalinan, bukan menghalangnya sepenuhnya. Kata laluan pemilik dijana rawak dan tidak disimpan:
untuk mengubah PDF, ubah artikel dan bina semula.
"""
import base64, hashlib, html, io, json, re, secrets, subprocess, sys, tempfile, urllib.request
from pathlib import Path

from bs4 import BeautifulSoup
from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.constants import UserAccessPermissions as Izin
from pypdf.generic import BooleanObject, NameObject, DictionaryObject, TextStringObject

SINI = Path(__file__).resolve().parent
AKAR = SINI.parents[1]
KELUAR = AKAR / 'pdf' / 'artikel'
CAP_JARI = SINI / 'cap-jari.json'
LAMAN = 'https://nazieraaziz.com'
EMEL = 'nazieraaziz92@gmail.com'
FON = 'https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap'
BULAN = {'Januari': 'January', 'Februari': 'February', 'Mac': 'March', 'April': 'April', 'Mei': 'May', 'Jun': 'June',
         'Julai': 'July', 'Ogos': 'August', 'September': 'September', 'Oktober': 'October', 'November': 'November', 'Disember': 'December'}

GAYA = """
@page { size: A4; margin: 17mm 18mm 20mm; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font: 400 11pt/1.5 'Source Sans 3', sans-serif; color: #34313A; }
.tera { position: fixed; inset: 0; z-index: 5; display: grid; place-items: center; }
.tera span { transform: rotate(-35deg); text-align: center; white-space: nowrap; font: 400 45pt/1.15 'DM Serif Display', serif; color: #7A244F; opacity: .075; }
.tera small { display: block; font: 600 17pt/1.4 'Source Sans 3', sans-serif; }
.jenama { display: flex; justify-content: space-between; align-items: center; padding-bottom: 3mm; margin-bottom: 6mm; border-bottom: 1.5pt solid #7A244F; color: #7A244F; }
.jenama div { display: flex; align-items: center; gap: 3mm; font: 400 15pt/1 'DM Serif Display', serif; }
.jenama svg { width: 11mm; }
.jenama a { font-size: 9.5pt; font-weight: 600; }
h1 { font: 400 23pt/1.18 'DM Serif Display', serif; color: #7A244F; margin: 0 0 2.5mm; }
h2, h3 { font: 400 15pt/1.25 'DM Serif Display', serif; color: #7A244F; margin: 6mm 0 2mm; break-after: avoid; }
p { margin: 0 0 3mm; orphans: 3; widows: 3; }
a { color: #7A244F; }
ul, ol { margin: 0 0 3mm; padding-left: 6mm; }
li { margin-bottom: 1.8mm; }
li::marker { color: #B02E6E; font-weight: 700; }
.status, .note { color: #625C66; font-size: 9.5pt; }
.lead { font-size: 12pt; }
figure { margin: 4mm 0; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; max-height: 105mm; border-radius: 2mm; }
figure.tegak { break-before: page; margin: 0; }
figure.tegak img { max-height: 250mm; }
.artikel-tutup { font-weight: 600; color: #7A244F; }
.langkah h2 { margin-top: 3mm; font-size: 13pt; }
.langkah .tip { font-size: 10pt; background: #F4E9E7; padding: 2.5mm 3mm; border-radius: 1.5mm; }
.refs { font-size: 9pt; line-height: 1.4; overflow-wrap: anywhere; }
.hak { margin-top: 7mm; padding: 5mm 6mm; border: 1pt solid #7A244F; border-radius: 2mm; background: #F8F5F0; font-size: 9.5pt; line-height: 1.45; break-inside: avoid; }
.hak h2 { margin: 0 0 2mm; font-size: 13pt; }
.hak p { margin-bottom: 2mm; }
.hak p:last-child { margin: 0; overflow-wrap: anywhere; }
/* Teks rata kiri dan kanan. Tajuk, rujukan dan baris petikan (pautan panjang) kekal rata kiri. */
p, li { text-align: justify; hyphens: auto; }
.status, .artikel-tutup, .refs li, .hak p:last-child { text-align: left; hyphens: manual; }
"""

INFINITI = '<svg viewBox="0 0 200 110" aria-hidden="true"><path d="M100 55C125 15 180 15 180 55S125 95 100 55 20 95 20 55 75 15 100 55Z" fill="none" stroke="#7A244F" stroke-width="15"/></svg>'


def notis(bhs, tajuk, url, hari, bulan, tahun):
    """Notis tuntutan hanya ke atas TEKS: poster dibuat dengan bantuan AI (lihat /rujukan/)."""
    t, emel = html.escape(tajuk), f'<a href="mailto:{EMEL}">{EMEL}</a>'
    pautan = f'<a href="{url}">{url}</a>'
    if bhs == 'ms':
        return f"""<section class="hak"><h2>Hak cipta dan cara berkongsi</h2>
<p><b>Teks © Naziera Aziz. Hak cipta terpelihara.</b> Karya ini dilindungi di bawah Akta Hak Cipta 1987 (Malaysia).</p>
<p><b>Boleh:</b> berkongsi PDF ini secara percuma, dengan syarat fail ini lengkap, tidak diubah, dan nama penulis serta pautan asal dikekalkan. Petikan pendek juga boleh digunakan jika sumbernya dinyatakan.</p>
<p><b>Perlu kebenaran bertulis:</b> menerbitkan semula artikel ini di tempat lain, mengubah atau menterjemahkannya, atau menggunakannya untuk jualan. Menerbitkannya atas nama orang lain tidak dibenarkan. Untuk memohon kebenaran, e-mel {emel}.</p>
<p>Poster dan infografik dihasilkan dengan bantuan AI. Kredit: <a href="{LAMAN}/rujukan/">nazieraaziz.com/rujukan</a>.</p>
<p><b>Cara memetik:</b> Naziera Aziz. ({tahun}, {bulan} {hari}). <i>{t}</i>. {pautan}</p></section>"""
    return f"""<section class="hak"><h2>Copyright and sharing</h2>
<p><b>Text © Naziera Aziz. All rights reserved.</b> This work is protected under the Copyright Act 1987 (Malaysia).</p>
<p><b>You may:</b> share this PDF for free, as long as the file is complete and unchanged, and the author's name and original link stay on it. Short quotations are also fine if you credit the source.</p>
<p><b>Written permission needed:</b> republishing this article elsewhere, changing or translating it, or using it for sale. Publishing it under someone else's name is not allowed. To ask for permission, email {emel}.</p>
<p>Posters and infographics were made with the help of AI. Credits: <a href="{LAMAN}/rujukan/">nazieraaziz.com/rujukan</a>.</p>
<p><b>How to cite:</b> Naziera Aziz. ({tahun}, {BULAN[bulan]} {hari}). <i>{t}</i>. {pautan}</p></section>"""


def baca(fail):
    """Pulangkan (front matter, badan), atau None untuk halaman yang bukan artikel (cth. alih)."""
    _, fm, badan = fail.read_text('utf-8').split('---\n', 2)
    fm = dict(re.findall(r'^(\w+): *"?(.*?)"?\s*$', fm, re.M))
    return (fm, badan) if fm.get('layout') == 'default' and 'title_ms' in fm else None


def imej_data(src):
    im = Image.open(AKAR / src.lstrip('/')).convert('RGB')
    im.thumbnail((1400, 2400))
    b = io.BytesIO()
    im.save(b, 'JPEG', quality=80, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


def halaman(slug, fm, badan, bhs, fon):
    sup = BeautifulSoup(badan, 'html.parser')
    isi = sup.select_one('.content')
    url = f'{LAMAN}/artikel/{slug}/'
    tajuk = html.unescape(fm['title_' + bhs])
    m = re.search(r'Diterbitkan pada (\d+) (\w+) (\d{4})', isi.select_one('.status').get_text())
    if not m or m[2] not in BULAN:
        raise SystemExit(f'{slug}: tarikh terbit tidak dijumpai dalam <p class="status">')
    for e in isi.select('.' + ('en' if bhs == 'ms' else 'ms')) + isi.select('article.study, script, button'):
        e.decompose()
    for a in isi.select('a[href]'):
        if a['href'].startswith('/'):
            a['href'] = LAMAN + a['href']
        elif a['href'].startswith('#'):
            a['href'] = url + a['href']
    for i in isi.select('img'):
        i['src'] = imej_data(i['src'])
        for k in ('loading', 'width', 'height'):
            i.attrs.pop(k, None)
    # Infografik tinggi memenuhi satu halaman: letak di hujung supaya teks tidak terputus.
    tegak = ''.join(str(f.extract()) for f in isi.select('figure.tegak'))
    doc = f"""<!doctype html><html lang="{bhs}"><head><meta charset="utf-8"><title>{html.escape(tajuk)}</title><style>{fon}{GAYA}</style></head><body>
<div class="tera" aria-hidden="true"><span>© Naziera Aziz<small>nazieraaziz.com</small></span></div>
<div class="jenama"><div>{INFINITI}Naziera Aziz</div><a href="{url}">nazieraaziz.com</a></div>
<h1>{html.escape(tajuk)}</h1>{isi.decode_contents()}{notis(bhs, tajuk, url, *m.groups())}{tegak}</body></html>"""
    hak = 'Hak cipta terpelihara' if bhs == 'ms' else 'All rights reserved'
    kaki = f'© {m[3]} Naziera Aziz · {hak} · nazieraaziz.com/artikel/{slug}'
    return doc, kaki, tajuk, m[3]


def fon_terbenam():
    css = urllib.request.urlopen(FON, timeout=30).read().decode()
    def tanam(m):
        return 'url(data:font/ttf;base64,' + base64.b64encode(urllib.request.urlopen(m[1], timeout=30).read()).decode() + ')'
    return re.sub(r'url\((https:[^)]+)\)', tanam, css)


def kunci(mentah, akhir, tajuk, tahun, bhs, url):
    w = PdfWriter(clone_from=PdfReader(mentah))
    hak = f'© {tahun} Naziera Aziz. ' + ('Hak cipta terpelihara.' if bhs == 'ms' else 'All rights reserved.')
    w.add_metadata({'/Title': tajuk, '/Author': 'Naziera Aziz', '/Subject': f'{hak} {url}', '/Copyright': hak, '/Creator': 'nazieraaziz.com'})
    w.root_object[NameObject('/Lang')] = TextStringObject(bhs)
    w.root_object[NameObject('/ViewerPreferences')] = DictionaryObject({NameObject('/DisplayDocTitle'): BooleanObject(True)})
    izin = Izin.PRINT | Izin.PRINT_TO_REPRESENTATION | Izin.EXTRACT_TEXT_AND_GRAPHICS
    w.encrypt('', secrets.token_urlsafe(24), permissions_flag=izin, algorithm='AES-128')   # dibuka oleh lebih banyak aplikasi telefon
    w.write(akhir)


def main():
    semua = '--semua' in sys.argv
    lama = json.loads(CAP_JARI.read_text()) if CAP_JARI.exists() else {}
    templat = Path(__file__).read_bytes() + (SINI / 'cetak.js').read_bytes()
    baharu, kerja = {}, []
    for fail in sorted((AKAR / 'artikel').glob('*/index.html')):
        a = baca(fail)
        if not a:
            continue
        slug, (fm, badan) = fail.parent.name, a
        h = hashlib.sha256(templat + fail.read_bytes())
        for src in re.findall(r'<img src="(/[^"]+)"', badan):
            h.update((AKAR / src.lstrip('/')).read_bytes())
        baharu[slug] = h.hexdigest()[:16]
        ada = all((KELUAR / f'naziera-aziz-{slug}-{k}.pdf').exists() for k in ('bm', 'en'))
        if semua or not ada or lama.get(slug) != baharu[slug]:
            kerja.append((slug, fm, badan))
    KELUAR.mkdir(parents=True, exist_ok=True)
    sah = {f'naziera-aziz-{s}-{k}.pdf' for s in baharu for k in ('bm', 'en')}
    for p in KELUAR.glob('naziera-aziz-*.pdf'):
        if p.name not in sah:
            p.unlink()   # artikel sudah dibuang atau ditukar slug
    if kerja:
        fon = fon_terbenam()
        with tempfile.TemporaryDirectory() as t:
            t, senarai, info = Path(t), [], []
            for slug, fm, badan in kerja:
                for bhs, k in (('ms', 'bm'), ('en', 'en')):
                    doc, kaki, tajuk, tahun = halaman(slug, fm, badan, bhs, fon)
                    n = f'naziera-aziz-{slug}-{k}'
                    (t / f'{n}.html').write_text(doc, 'utf-8')
                    senarai.append({'html': str(t / f'{n}.html'), 'pdf': str(t / f'{n}.pdf'), 'kaki': kaki})
                    info.append((t / f'{n}.pdf', KELUAR / f'{n}.pdf', tajuk, tahun, bhs, f'{LAMAN}/artikel/{slug}/'))
            (t / 'senarai.json').write_text(json.dumps(senarai))
            subprocess.run(['node', str(SINI / 'cetak.js'), str(t / 'senarai.json')], check=True)
            for i in info:
                kunci(*i)
    CAP_JARI.write_text(json.dumps(baharu, indent=1) + '\n')
    print(f'{len(kerja)} artikel dibina, {len(baharu) - len(kerja)} tidak berubah.')


if __name__ == '__main__':
    main()
