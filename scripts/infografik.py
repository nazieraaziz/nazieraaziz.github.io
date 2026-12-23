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
h1,h2,h3{font-family:"DM Serif Display",serif;font-weight:400;color:#7A244F}h1{text-wrap:balance;font-size:50px;line-height:1.08;margin:12px 0 12px}h2{font-size:34px;line-height:1.15;margin:34px 0 16px}h3{font-size:26px;line-height:1.18;margin-bottom:6px}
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
.ringkas{padding-top:32px}.ringkas h1{font-size:42px}
.dua{display:grid;grid-template-columns:1fr 1fr;gap:16px}.tiga{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.petak{background:#fff;border:1px solid #E6D9D6;border-radius:14px;padding:14px 14px 18px}.petak .seni{width:100%;border-radius:10px;margin-bottom:12px}.petak h3{font-size:24px}.tiga .petak{font-size:18px}.tiga .petak h3{font-size:22px}.lebar{grid-column:1/-1;display:grid;grid-template-columns:270px 1fr;gap:18px;align-items:center}.lebar .seni{margin:0}
ul{list-style:none;padding:0}.t li{padding-left:28px;position:relative;margin-top:7px}.t li:before{content:"";position:absolute;left:4px;top:9px;width:11px;height:11px;border-radius:50%;background:#B02E6E}
.tindak{background:#F4E9E7;border-radius:10px;padding:12px 14px;margin-top:14px}.jaga{background:#7A244F;border-color:#7A244F;color:#F8F5F0}.jaga h3,.jaga b{color:#fff}.jaga .t li:before{background:#F0B9CF}.jaga .tindak{background:#93406B}
.carta{background:#fff;border:1px solid #E6D9D6;border-radius:14px;padding:22px 24px;margin-bottom:16px}.carta small{display:block;font-size:16px;color:#5a5560;margin-top:14px}
.bar{display:grid;grid-template-columns:112px 1fr;gap:14px;align-items:center;margin-top:14px;font-weight:600}.bar div{display:flex;align-items:center;gap:12px;border-left:2px solid #CDBFC4}.bar i{height:26px;border-radius:0 4px 4px 0}.bar em{font:400 28px/1 "DM Serif Display";color:#34313A;white-space:nowrap}
.nisbah{display:grid;grid-template-columns:1fr 60px 1fr;align-items:center;text-align:center;margin-top:10px}.nisbah em{font:400 54px/1.1 "DM Serif Display";color:#7A244F;display:block}
.masa{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:16px}.masa em{font:400 36px/1.1 "DM Serif Display";display:block;color:#fff}
.empat{display:grid;grid-template-columns:1fr 1fr;gap:14px}.empat .petak{font-size:19px}
.angka{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:14px;margin-bottom:16px}.angka div{background:#fff;border:1px solid #E6D9D6;border-radius:14px;padding:18px 14px;text-align:center;font-size:18px;line-height:1.3}.angka em{font:400 44px/1.1 "DM Serif Display";color:#7A244F;display:block;margin-bottom:4px}
.naik{display:grid;grid-template-columns:1fr auto;gap:14px;align-items:center;padding:14px 0;border-top:1px solid #E6D9D6}.naik:first-of-type{border-top:0}.naik span b{display:block;font-size:20px}.naik em{font:400 30px/1 "DM Serif Display";color:#7A244F;white-space:nowrap}.naik em small{display:inline;font:400 22px/1 "DM Serif Display";color:#5a5560;margin:0}
.mt{margin-top:16px}
'''
INF = '<svg width="38" height="20" viewBox="0 0 34 18"><path d="M17 9c-4-6-13-6-13 0s9 6 13 0c4-6 13-6 13 0s-9 6-13 0z" fill="none" stroke="#7A244F" stroke-width="3"/></svg>'
def halaman(kick, tajuk, sub, badan, kaki, kelas=''):
    return f'''<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Source+Sans+3:wght@400;600;700&display=swap"><style>{CSS}</style><body class="{kelas}">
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

def petak(s, h, d, k=''): return f'<div class="petak {k}">{s}<div><h3>{h}</h3><p>{d}</p></div></div>'
def senarai(x): return '<ul class="t">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'

# ---------- stimming ----------
KEPAK = p('M92 92Q62 88 56 58M148 92Q178 88 184 58')+budak(120,64,1.25)+c(55,50,8,'F')+c(185,50,8,'F')+p('M36 38q-7 12 0 25M24 34q-10 16 0 33M204 38q7 12 0 25M216 34q10 16 0 33','m')
ST_SENI = [
  gambar(budak(120,76,1.4)+p('M54 60q12-10 24 0M46 76q14-10 28 0M166 60q12-10 24 0M166 76q14-10 28 0','m')+bintang(40,40)+bintang(204,40),'A'),
  gambar(budak(120,78,1.3)+hati(184,56,1.4)+p('M40 66q10-12 20 0t20 0M40 86q10-12 20 0t20 0','m'),'C'),
  gambar(budak(76,84,1.15)+p('M118 32h72a9 9 0 0 1 9 9v34a9 9 0 0 1-9 9h-50l-18 16v-16h-4a9 9 0 0 1-9-9V41a9 9 0 0 1 9-9z','F')+dot(142,52,3)+dot(166,52,3)+p('M142 63q12 11 24 0','m'),'B')]
AWAS = p('M120 26l66 108H54z','a')+p('M120 66v34','w')+p('M120 117v.5','w')
SA = {'ms': dict(k='Artikel', t='Stimming: biarkan, atau berhati-hati?', s='Apa yang anak dapat daripadanya, dan tanda untuk bertindak.',
  a=[('Deria','Memberi input deria'),('Tenang','Membantu anak kekal tenang'),('Perasaan','Meluahkan gembira atau tertekan')],
  b=('Tidak mencederakan',['Mengibas tangan','Bergoyang ke depan dan ke belakang','Mengulang perkataan atau lagu'],'<b>Tidak perlu dihentikan</b> semata-mata kerana ia nampak berbeza.'),
  c=('Boleh mencederakan',['Menghantuk kepala','Mengopek kulit','Menarik rambut'],'<b>Cari puncanya</b> dan tawarkan pilihan yang lebih selamat.'),
  n='<b>Jumpa doktor</b> jika anak mencederakan diri, atau corak stimmingnya tiba-tiba berubah dengan ketara.',
  f='<b>Sumber:</b> National Autistic Society (t.t.); American Psychiatric Association (2020); Goldsmiths (2021).'),
 'en': dict(k='Article', t='Stimming: let it be, or take care?', s='What your child gets from it, and signs to act on.',
  a=[('Senses','Gives sensory input'),('Calm','Helps a child stay calm'),('Feelings','Expresses joy or distress')],
  b=('Not harmful',['Hand flapping','Rocking back and forth','Repeating words or songs'],'<b>No need to stop it</b> just because it looks different.'),
  c=('Can cause injury',['Head banging','Picking at the skin','Hair pulling'],'<b>Look for the cause</b> and offer safer alternatives.'),
  n='<b>See a doctor</b> if your child is hurting themselves, or their pattern of stimming suddenly changes a great deal.',
  f='<b>Sources:</b> National Autistic Society (n.d.); American Psychiatric Association (2020); Goldsmiths (2021).')}
def stimming(b):
    t=SA[b]
    x='<div class="tiga">'+''.join(petak(ST_SENI[i],h,d) for i,(h,d) in enumerate(t['a']))+'</div><div class="dua" style="margin-top:16px">'
    for (h,l,a),s,k in ((t['b'],gambar(KEPAK,'A'),''),(t['c'],gambar(AWAS,'B'),'jaga')): x+=f'<div class="petak {k}">{s}<h3>{h}</h3>{senarai(l)}<div class="tindak">{a}</div></div>'
    return halaman(t['k'],t['t'],t['s'],x+f'</div><div class="nota">{t["n"]}</div>',t['f'],'ringkas')

# ---------- tidur ----------
KATIL = L.S['anak-autisme-sukar-tidur-kajian'][1]
TD_SENI = [
  gambar(p('M120 44q-28-16-66-8v86q38-8 66 8q28-16 66-8V36q-38-8-66 8zM120 44v86','F')+p('M92 58a13 13 0 1 0 11 20a11 11 0 0 1-11-20z','a')+p('M66 98q20-4 40 4M134 62q20-8 38-4M134 82q20-8 38-4M134 102q20-8 38-4','m'),'A'),
  gambar(r(20,48,56,64,'F')+r(92,48,56,64,'F')+r(164,48,56,64,'F')+p('M34 78h28v10a14 12 0 0 1-28 0zM42 70v-8M54 70v-8')+p('M112 98l16-30','m')+r(122,58,16,10,'a',3)+p('M106 66h5M106 74h3','m')+p('M178 68q8-4 14 2q6-6 14-2v24q-8-4-14 2q-6-6-14-2zM192 70v24','p')+p('M79 80h9M151 80h9','m'),'C'),
  gambar(KATIL,'D'),
  gambar(c(180,46,17,'a')+p('M180 18v-6M208 46h6M200 26l5-5M160 26l-5-5')+budak(84,62,1.1)+p('M28 128h190')+c(160,112,16,'F')+p('M146 106q14 8 28 0M160 96v32','m'),'A'),
  gambar(tudung(78,58,1.1)+budak(146,76,.9)+p('M104 112q10 8 20 0','m')+p('M184 134V72h36v62M184 104h36','F')+p('M196 40a14 14 0 1 0 12 22a12 12 0 0 1-12-22z','a'),'B')]
TA = {'ms': dict(k='Artikel', t='5 langkah kecil untuk tidur yang lebih baik', s='Pilih satu dahulu. Tidak perlu ubah semuanya serentak.',
  l=[('Catat diari tidur','Tulis bila anak tidur dan terjaga. Bawa catatan ini kepada doktor.'),('Rutin yang sama','Satu gambar bagi setiap langkah. Aktiviti senyap kira-kira <b>30 minit</b> sebelum tidur.'),('Semak bilik','Cahaya, bunyi, suhu dan label pakaian.'),('Siang yang aktif','Tiada kafein selepas <b>3 petang</b>. Elak tidur siang yang lama atau lewat jika anak lebih 5 tahun.'),('Jika terjaga','Bawa anak kembali ke katil dengan tenang. Ingatkan rutin melalui kata-kata atau gambar.')],
  h='Beri masa',m=[('2 hingga 3 malam','tidur sering mula bertambah baik'),('2 hingga 4 minggu','bagi sesetengah anak')],
  n='<b>Jumpa doktor</b> jika dengkuran berterusan, anda mengesyaki epilepsi atau asma, atau tiada perubahan. Jangan beri melatonin sendiri.',
  f='<b>Sumber:</b> Raising Children Network (2026a, 2026b); National Autistic Society (2020); Williams Buckley et al. (2020).'),
 'en': dict(k='Article', t='5 small steps towards better sleep', s='Pick one first. No need to change everything at once.',
  l=[('Keep a sleep diary','Write down when your child sleeps and wakes. Show it to the doctor.'),('The same routine','One picture for each step. Quiet activities about <b>30 minutes</b> before bed.'),('Check the bedroom','Light, noise, temperature and clothing labels.'),('An active day','No caffeine after <b>3 pm</b>. Avoid long or late naps if your child is over five.'),('If they wake','Calmly guide your child back to bed. Use words or pictures as a reminder.')],
  h='Give it time',m=[('2 to 3 nights','sleep often begins to improve'),('2 to 4 weeks','for some children')],
  n='<b>See a doctor</b> if snoring continues, you suspect epilepsy or asthma, or nothing changes. Do not give melatonin on your own.',
  f='<b>Sources:</b> Raising Children Network (2026a, 2026b); National Autistic Society (2020); Williams Buckley et al. (2020).')}
def langkah(l,s): return '<div class="langkah">'+''.join(f'<div class="l"><div class="no">{i+1}</div><div class="kad">{s[i]}<div><h3>{h}</h3><p>{d}</p></div></div></div>' for i,(h,d) in enumerate(l))+'</div>'
def tidur(b):
    t=TA[b]
    x=langkah(t['l'],TD_SENI)+f'<div class="jalur"><h2>{t["h"]}</h2><div class="masa">'+''.join(f'<div><em>{a}</em>{d}</div>' for a,d in t['m'])+f'</div></div><div class="nota">{t["n"]}</div>'
    return halaman(t['k'],t['t'],t['s'],x,t['f'],'ringkas')

# ---------- merayau ----------
MR_SENI = [
  gambar(r(84,24,72,112,'F',4)+c(144,82,4,'a')+r(96,36,48,32,'p',3)+p('M20 136h200')+p('M30 136V88l10-10l10 10v48M56 136V88l10-10l10 10v48M26 104h54M170 136V88l10-10l10 10v48M196 136V88l10-10l10 10v48M166 104h54','F')+p('M166 34q9 8 0 18M176 26q15 16 0 34','m'),'A'),
  gambar(budak(76,72,1.3)+r(134,46,80,56,'F',10)+c(156,66,8,'p')+p('M144 90a12 10 0 0 1 24 0zM178 66h24M178 80h24')+p('M174 46v-14','m'),'C'),
  gambar(p('M86 26h48l34 34v48l-34 34H86l-34-34V60z','a')+p('M92 104V72q0-8 7-8t7 8v-14q0-8 7-8t7 8v14v-10q0-8 7-8t7 8v36q0 26-20 26q-14 0-20-24z','F')+bintang(200,50)+bintang(196,116,4),'A'),
  gambar(p('M24 104q16-14 32 0t32 0t32 0t32 0t32 0t32 0v36H24z','p')+p('M24 122q16-14 32 0t32 0t32 0t32 0t32 0t32 0','m')+c(118,62,16,'F')+muka(118,62,.85)+p('M100 58c2-26 34-26 36 0z','a')+p('M84 98q10-26 30-18M152 98q-6-22-22-18')+c(194,62,20,'F')+c(194,62,9,'p'),'B'),
  gambar(tudung(82,56,1.1)+budak(156,72,1)+p('M106 116q14 14 28 2')+c(120,122,5,'F')+p('M24 142h192','t'),'C')]
MA = {'ms': dict(k='Artikel', t='Jika anak mudah merayau: rancang awal', s='Lima langkah keselamatan dan satu pelan keluarga.',
  l=[('Halang laluan keluar','Pagar, kunci tingkap, serta kunci dan penggera pada pintu luar.'),('Mudah dikenali','Gambar terkini, gelang atau rantai nama, dan pakaian yang mudah dikenal pasti.'),('Ajar kemahiran','Berhenti apabila disuruh, sebut nama dan nombor telefon, lintas jalan, berenang.'),('Keselamatan air','Kenal pasti parit, sungai, kolam atau pantai berdekatan sebelum bercuti atau balik kampung.'),('Sebelum keluar','Terangkan apa yang akan berlaku. Latih anak berpegang tangan.')],
  h='Pelan kecemasan keluarga',s2='Kongsi dengan keluarga, jiran, sekolah dan polis.',u=['Gambar dan penerangan anak','Tempat yang mungkin dituju','Tempat berbahaya untuk diperiksa dahulu','Nombor telefon untuk dihubungi'],
  n='<b>Jika anak hilang:</b> minta bantuan polis dengan segera, sambil ahli keluarga lain memeriksa tempat berair yang berdekatan.',
  f='<b>Sumber:</b> CDC (2026); American Academy of Pediatrics (2023); Raising Children Network (2025).'),
 'en': dict(k='Article', t='If your child wanders: plan ahead', s='Five safety steps and one family plan.',
  l=[('Block the way out','Fences, window locks, and locks and alarms on outside doors.'),('Easy to identify','A recent photo, a name bracelet or necklace, and clothing that is easy to spot.'),('Teach skills','Stopping when told, giving their name and phone number, crossing the road, swimming.'),('Water safety','Find the nearest drains, rivers, ponds or beaches before a holiday or a trip to the kampung.'),('Before going out','Explain what is going to happen. Practise holding hands.')],
  h='Family emergency plan',s2='Share it with relatives, neighbours, the school and the police.',u=['Our child’s photo and description','Places they are likely to head for','Dangerous spots to check first','Phone numbers to call'],
  n='<b>If your child goes missing:</b> ask the police for help straight away, while other family members check any water nearby.',
  f='<b>Sources:</b> CDC (2026); American Academy of Pediatrics (2023); Raising Children Network (2025).')}
def merayau(b):
    t=MA[b]
    x=langkah(t['l'],MR_SENI)+f'<div class="jalur jaga"><h2>{t["h"]}</h2><p>{t["s2"]}</p>{senarai(t["u"])}</div><div class="nota">{t["n"]}</div>'
    return halaman(t['k'],t['t'],t['s'],x,t['f'],'ringkas')

# ---------- anak perempuan ----------
def gadis(x,y,s=1,senyum=True): return c(x-25*s,y-7*s,9*s,'p')+c(x+25*s,y-7*s,9*s,'p')+orang(x,y,s,senyum)+p(f'M{x-18*s} {y}c0 {-27*s} {36*s} {-27*s} {36*s} 0q{-10*s} {-3*s} {-18*s} {-11*s}q{-8*s} {8*s} {-18*s} {11*s}z','p')
AP_SENI = [
  gambar(gadis(84,74,1.2)+p('M146 50q24-12 48 0v26q0 26-24 32q-24-6-24-32z','F')+dot(160,68,3)+dot(180,68,3)+p('M159 82q11 10 22 0')+p('M170 108v26','m'),'A'),
  gambar(gadis(64,78,.9)+gadis(176,78,.9)+gadis(120,68,1.05),'C'),
  gambar(gadis(80,76,1.15)+p('M176 60c-14-24 14-24 0 0c24-14 24 14 0 0c14 24-14 24 0 0c-24 14-24-14 0 0','p')+c(176,60,6,'a')+p('M176 72v52M176 104q14-2 18-14','m')+bintang(214,40),'B')]
AA = {'ms': dict(k='Artikel', t='Anak perempuan dan autisme dalam angka', s='Apa yang kajian 2026 tunjukkan, dan kenapa mereka mudah terlepas pandang.',
  h1='Purata umur semasa diagnosis',g='Perempuan',l='Lelaki',y='tahun',c1='Satu sistem kesihatan di Amerika Syarikat, 2016 hingga 2024 (Messias et al., 2026).',
  h2='Berapa lelaki bagi setiap perempuan?',c2='Anggaran nisbah diagnosis kumulatif sehingga umur 20 tahun, Sweden (Fyfe et al., 2026).',
  h3='Kenapa mudah terlepas pandang',a=[('Masking','Menyembunyikan ciri autistik'),('Di sekolah','Ada kawan atau pencapaian baik'),('Minat','Kelihatan seperti minat biasa')],
  n='<b>Angka ini bukan data Malaysia.</b> Jika anda risau tentang perkembangan anak, berbincanglah dengan doktor walaupun anak kelihatan pandai bergaul.',
  f='<b>Sumber:</b> Messias et al. (2026); Fyfe et al. (2026); National Autistic Society (t.t.).'),
 'en': dict(k='Article', t='Girls and autism in numbers', s='What 2026 research shows, and why girls are easy to miss.',
  h1='Average age at diagnosis',g='Female',l='Male',y='years',c1='One US health system, 2016 to 2024 (Messias et al., 2026).',
  h2='How many males for every female?',c2='Estimated cumulative diagnosis ratio up to age 20, Sweden (Fyfe et al., 2026).',
  h3='Why girls are easy to miss',a=[('Masking','Hiding autistic traits'),('At school','Has friends or does well'),('Interests','Look like ordinary interests')],
  n='<b>These are not Malaysian figures.</b> If you are worried about your daughter’s development, talk to a doctor even if she seems sociable.',
  f='<b>Sources:</b> Messias et al. (2026); Fyfe et al. (2026); National Autistic Society (n.d.).')}
def perempuan(b):
    t=AA[b]; bar=lambda n,v,k:f'<div class="bar"><span>{n}</span><div><i style="width:{v/15.7*270:.0f}px;background:{k}"></i><em>{v} {t["y"]}</em></div></div>'
    x=f'<div class="carta"><h3>{t["h1"]}</h3>{bar(t["g"],15.7,"#B02E6E")}{bar(t["l"],12.3,"#A79AA2")}<small>{t["c1"]}</small></div>'
    x+=f'<div class="carta"><h3>{t["h2"]}</h3><div class="nisbah"><div><em>1.9</em>2016</div><svg width="60" height="24" viewBox="0 0 60 24"><path d="M2 12h52M44 3l11 9l-11 9" fill="none" stroke="#B02E6E" stroke-width="3" stroke-linecap="round"/></svg><div><em>1.2</em>2022</div></div><small>{t["c2"]}</small></div>'
    x+=f'<h2>{t["h3"]}</h2><div class="tiga">'+''.join(petak(AP_SENI[i],h,d) for i,(h,d) in enumerate(t['a']))+f'</div><div class="nota">{t["n"]}</div>'
    return halaman(t['k'],t['t'],t['s'],x,t['f'],'ringkas')

def semua():
    import infografik_artikel
    return {'diagnosis': diagnosis, 'stimming': stimming, 'tidur': tidur, 'merayau': merayau, 'perempuan': perempuan, **infografik_artikel.SEMUA}
if __name__=='__main__':
    sys.modules['infografik'] = sys.modules['__main__']
    kunci,keluar=sys.argv[1:3]; d=tempfile.mkdtemp(); os.makedirs(keluar,exist_ok=True)
    for b in ('ms','en'): open(f'{d}/{b}.html','w').write(semua()[kunci](b))
    open(d+'/r.js','w').write('''const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all(['ms','en'].map(async l=>{
const p=await b.newPage({viewport:{width:680,height:800},deviceScaleFactor:2});await p.goto('file://'+__dirname+'/'+l+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:__dirname+'/'+l+'.png',fullPage:true})}));await b.close()})()''')
    subprocess.run(['node',d+'/r.js'],check=True)
    for b,n in (('ms','bm'),('en','en')):
        im=Image.open(f'{d}/{b}.png').convert('RGB'); im.save(f'{keluar}/{kunci}-{n}.jpg',quality=85,optimize=True,progressive=True); print(kunci,n,im.size)
