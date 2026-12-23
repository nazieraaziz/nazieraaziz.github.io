"""Penjana infografik BM/EN dalam gaya lakaran laman. Direka 680px lebar supaya masih terbaca di telefon.
Guna: python3 scripts/infografik.py <kunci> <folder-keluar>   -> <kunci>-bm.jpg, <kunci>-en.jpg
Lakaran dan bentuk asas (orang, tudung, blok, ...) datang daripada lakaran-senarai.py."""
import sys, os, base64, subprocess, tempfile, importlib.util
from PIL import Image
_s = importlib.util.spec_from_file_location('ls', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lakaran-senarai.py'))
L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)
c,p,r,dot,muka,orang,tudung,rambut,budak,hati,pin,rumah,tanda,bintang,blok = (getattr(L,n) for n in 'c p r dot muka orang tudung rambut budak hati pin rumah tanda bintang blok'.split())

def seni(isi, tema='A'):
    L.S['_'] = (tema, isi)
    return 'data:image/svg+xml;base64,' + base64.b64encode(L.svg('_').encode()).decode()
def gambar(isi, tema='A', k='seni'): return f'<img class="{k}" src="{seni(isi, tema)}" alt="">'
def ikon(isi, tema='A'): return gambar(f'<g transform="translate(40 0)">{isi}</g>', tema, 'ikon')

CSS = '''*{box-sizing:border-box;margin:0}body{width:680px;background:#F8F5F0;color:#34313A;font:400 20px/1.4 "Source Sans 3";padding:40px 36px 34px}
h1,h2,h3{font-family:"DM Serif Display",serif;font-weight:400;color:#7A244F}h1{font-size:50px;line-height:1.08;margin:12px 0 12px}h2{font-size:34px;line-height:1.15;margin:34px 0 16px}h3{font-size:26px;line-height:1.18;margin-bottom:6px}
.kick{font-weight:700;font-size:16px;letter-spacing:.16em;text-transform:uppercase;color:#7A244F;display:flex;gap:12px;align-items:center}.sub{font-size:22px}b{color:#7A244F}
.garis{height:2px;background:#7A244F;margin:22px 0 24px}img{display:block}
.langkah{position:relative;display:grid;gap:16px}.langkah:before{content:"";position:absolute;left:23px;top:30px;bottom:90px;border-left:4px dotted #B02E6E}
.l{display:grid;grid-template-columns:48px 1fr;gap:16px;position:relative}.no{width:48px;height:48px;border-radius:50%;background:#B02E6E;color:#fff;font:400 28px/46px "DM Serif Display";text-align:center;margin-top:16px}
.kad{background:#fff;border:1px solid #E6D9D6;border-radius:14px;padding:16px;display:grid;grid-template-columns:186px 1fr;gap:18px;align-items:center}.kad .seni{width:186px;border-radius:10px}
.jalur{background:#7A244F;color:#F8F5F0;border-radius:16px;padding:26px 26px 28px;margin-top:28px}.jalur h2{color:#fff;margin:0 0 6px;font-size:32px}.jalur b{color:#fff}
.umur{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:20px;position:relative}.umur:before{content:"";position:absolute;left:16%;right:16%;top:39px;border-top:4px dotted #F0B9CF}.umur div{text-align:center;position:relative;font-size:18px;line-height:1.3}
.umur i{display:grid;place-content:center;width:82px;height:82px;margin:0 auto 10px;border-radius:50%;background:#F4E9E7;color:#7A244F;font:400 38px/1 "DM Serif Display"}
.bawa{display:grid;gap:10px}.bawa div{display:grid;grid-template-columns:84px 1fr;gap:18px;align-items:center;background:#fff;border:1px solid #E6D9D6;border-radius:12px;padding:10px 14px}.ikon{width:84px;height:62px;object-fit:cover;border-radius:8px}
.nota{border:2px solid #B02E6E;border-radius:14px;background:#fff;padding:18px 22px;margin-top:26px}
.kaki{display:grid;grid-template-columns:1fr auto;gap:24px;align-items:end;margin-top:28px;font-size:15px;line-height:1.4;color:#5a5560}.kaki strong{font:400 26px/1 "DM Serif Display";color:#7A244F;display:block;text-align:right}.kaki small{font-size:15px;display:block;text-align:right;margin-top:4px}
'''
INF = '<svg width="38" height="20" viewBox="0 0 34 18"><path d="M17 9c-4-6-13-6-13 0s9 6 13 0c4-6 13-6 13 0s-9 6-13 0z" fill="none" stroke="#7A244F" stroke-width="3"/></svg>'
def halaman(kick, tajuk, sub, badan, kaki):
    return f'''<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Source+Sans+3:wght@400;600;700&display=swap"><style>{CSS}</style>
<div class="kick">{INF}{kick}</div><h1>{tajuk}</h1><p class="sub">{sub}</p><div class="garis"></div>{badan}<div class="kaki"><div>{kaki}</div><div><strong>Naziera Aziz</strong><small>nazieraaziz.com</small></div></div>'''

# ---------- diagnosis ----------
STETO = p('M-14 34v12a14 14 0 0 0 28 0V34M0 60v6','m')
D_SENI = [
  gambar(r(34,28,80,112,'F',7)+r(56,20,36,16,'p',4)+tanda(54,62)+p('M72 62h30')+tanda(54,86)+p('M72 86h30')+tanda(54,110)+p('M72 110h22')+budak(168,78,1.1),'A'),
  gambar(orang(84,60,1.25)+p('M62 60c-4-38 48-38 44 0q-22-2-28-14q-6 10-16 14z','p')+p('M70 88v14a14 14 0 0 0 28 0V88M84 116v8','m')+c(84,130,5,'a')+budak(170,84,.95),'B'),
  gambar(orang(56,70,.95)+rambut(56,70,.95)+orang(184,70,.95)+p('M167 66c0-22 34-22 34 0q-17-8-34 0z','p')+tudung(120,66,1.15)+p('M24 34h28a6 6 0 0 1 6 6v0M182 22h30a6 6 0 0 1 6 6v10a6 6 0 0 1-6 6h-16l-9 8v-8h-5a6 6 0 0 1-6-6v-10a6 6 0 0 1 6-6z','m').replace('M24 34h28a6 6 0 0 1 6 6v0',''),'C'),
  gambar(L.S['intervensi-melalui-ibu-bapa-autisme'][1],'A'),
  gambar(L.S['kelebihan-kad-oku'][1],'B')]
D_IKON = [
  ikon(p('M80 44q-22-14-50-8v78q28-6 50 8q22-14 50-8V36q-28-6-50 8zM80 44v78','F')+hati(106,74,.9),'A'),
  ikon(r(34,26,70,106,'F',6)+p('M48 50h42M48 70h42M48 90h26','m')+p('M104 122l28-58l14 7l-28 58l-15 9z','p'),'B'),
  ikon(r(48,18,64,124,'F',10)+p('M72 62l24 16l-24 16z','a')+p('M72 130h16'),'C'),
  ikon(r(30,40,100,88,'F',6)+p('M30 60h100')+p('M46 80h40M46 96h40M46 112h24','m')+c(108,96,12,'p'),'A'),
  ikon(p('M30 30h100a8 8 0 0 1 8 8v58a8 8 0 0 1-8 8H76l-24 22v-22H30a8 8 0 0 1-8-8V38a8 8 0 0 1 8-8z','F')+p('M68 54q2-12 13-12t12 11q0 8-12 13v6','m')+dot(81,86,3.5),'B')]
D = {'ms': dict(k='Panduan Ibu Bapa', t='Proses Diagnosis Autisme', s='Lima langkah di Malaysia, daripada tanda awal hingga sokongan.',
  l=[('Saringan awal','Isi <b>M-CHAT</b> di Klinik Kesihatan. Jika anda risau, minta penilaian walaupun anak lulus.'),
     ('Rujukan doktor','Diagnosis disahkan oleh <b>Pakar Perubatan Keluarga, Pediatrik atau Psikiatri</b>.'),
     ('Penilaian pasukan','Ahli psikologi, ahli terapi, audiologi dan pegawai kerja sosial. <b>Ujian pendengaran</b> penting.'),
     ('Intervensi awal','Terapi pertuturan, terapi cara kerja, pendekatan ABA dan <b>latihan ibu bapa</b>.'),
     ('Daftar OKU','<b>Sukarela.</b> Autisme di bawah kategori Pembelajaran. Mohon melalui MyDaftar OKU.')],
  uh='Bila buat saringan M-CHAT?', us='Untuk semua kanak-kanak, bukan hanya yang ada tanda.',
  u=[('18','<b>bulan</b><br>saringan pertama'),('24','<b>bulan</b><br>ulang jika lulus kali pertama'),('30','<b>bulan</b><br>had umur jika terlepas')],
  bh='Bawa ke temujanji', b=['Buku Rekod Kesihatan Kanak-kanak','Catatan: bila mula perasan, contoh tingkah laku, perkataan pertama','Video pendek anak di rumah','Laporan guru tadika atau taska, jika ada','Senarai soalan untuk doktor'],
  n='<b>Tiada ujian darah atau imbasan</b> yang boleh mengesahkan autisme. Doktor menilai sejarah perkembangan dan memerhati anak.',
  f='<b>Sumber:</b> KKM, Panduan Rujukan Pantas ASD (2014); Borang BPPOKU (2019); JKM; M-CHAT-R/F. Maklumat pendidikan, bukan nasihat perubatan.'),
 'en': dict(k='Parent Guide', t='The Autism Diagnosis Process', s='Five steps in Malaysia, from early signs to support.',
  l=[('Early screening','Fill in the <b>M-CHAT</b> at a health clinic. If you are worried, ask for an assessment even if your child passed.'),
     ('Doctor’s referral','A diagnosis is confirmed by a <b>Family Medicine Specialist, Paediatrician or Psychiatrist</b>.'),
     ('Team assessment','Psychologist, therapists, audiologist and medical social worker. A <b>hearing test</b> matters.'),
     ('Early intervention','Speech therapy, occupational therapy, ABA-based approaches and <b>parent training</b>.'),
     ('OKU registration','<b>Voluntary.</b> Autism is under the Learning category. Apply through MyDaftar OKU.')],
  uh='When is M-CHAT screening done?', us='For every child, not only those showing signs.',
  u=[('18','<b>months</b><br>first screening'),('24','<b>months</b><br>repeat if passed the first time'),('30','<b>months</b><br>upper limit if missed')],
  bh='Bring to the appointment', b=['Your child’s health record book','Notes: when you first noticed, examples of behaviour, first words','Short videos of your child at home','Reports from preschool or nursery teachers, if any','A list of questions for the doctor'],
  n='<b>No blood test or scan</b> can confirm autism. Doctors look at developmental history and observe your child.',
  f='<b>Sources:</b> MOH Malaysia, ASD Quick Reference (2014); BPPOKU form (2019); JKM; M-CHAT-R/F. Educational information, not medical advice.')}
def diagnosis(b):
    t=D[b]
    x='<div class="langkah">'+''.join(f'<div class="l"><div class="no">{i+1}</div><div class="kad">{D_SENI[i]}<div><h3>{h}</h3><p>{d}</p></div></div></div>' for i,(h,d) in enumerate(t['l']))+'</div>'
    x+=f'<div class="jalur"><h2>{t["uh"]}</h2><p>{t["us"]}</p><div class="umur">'+''.join(f'<div><i>{n}</i>{d}</div>' for n,d in t['u'])+'</div></div>'
    x+=f'<div class="nota">{t["n"]}</div><h2>{t["bh"]}</h2><div class="bawa">'+''.join(f'<div>{D_IKON[i]}<span>{d}</span></div>' for i,d in enumerate(t['b']))+'</div>'
    return halaman(t['k'],t['t'],t['s'],x,t['f'])

SEMUA = {'diagnosis': diagnosis}
if __name__=='__main__':
    kunci,keluar=sys.argv[1:3]; d=tempfile.mkdtemp(); os.makedirs(keluar,exist_ok=True)
    for b in ('ms','en'): open(f'{d}/{b}.html','w').write(SEMUA[kunci](b))
    open(d+'/r.js','w').write('''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all(['ms','en'].map(async l=>{
const p=await b.newPage({viewport:{width:680,height:800},deviceScaleFactor:2});await p.goto('file://'+__dirname+'/'+l+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:__dirname+'/'+l+'.png',fullPage:true})}));await b.close()})()''')
    subprocess.run(['node',d+'/r.js'],check=True)
    for b,n in (('ms','bm'),('en','en')):
        im=Image.open(f'{d}/{b}.png').convert('RGB'); im.save(f'{keluar}/{kunci}-{n}.jpg',quality=85,optimize=True,progressive=True); print(kunci,n,im.size)
