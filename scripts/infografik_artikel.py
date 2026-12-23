"""Isi infografik bagi artikel. Setiap teks ialah pasangan (BM, EN); setiap infografik ialah senarai blok.
Dijana melalui infografik.py: python3 scripts/infografik.py <kunci> <folder-keluar>
Untuk artikel baharu: tambah satu entri artikel(...) dalam SEMUA."""
import importlib.util, os
import infografik as I
from infografik import c,p,r,dot,muka,orang,tudung,rambut,budak,hati,pin,rumah,tanda,bintang,blok,gambar,L
_s = importlib.util.spec_from_file_location('lp', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lakaran-peace.py'))
P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)
G = {**{k:v[1] for k,v in L.S.items() if k!='_'}, **{k:v[1] for k,v in P.P.items()}, **{k:v[1] for k,v in P.A.items()}}

# ---- blok ----
def T(x,b): return x if isinstance(x,str) else x[0 if b=='ms' else 1]
def seni(k,t): return gambar(G[k],t)
def langkah(*x): return lambda b: I.langkah([(T(h,b),T(d,b)) for _,_,h,d in x],[seni(k,t) for k,t,_,_ in x])
def petak(kelas,*x): return lambda b: f'<div class="{kelas}">'+''.join(I.petak(seni(k,t),T(h,b),T(d,b)) for k,t,h,d in x)+'</div>'
def banding(a,z):
    def f(b):
        o='<div class="dua">'
        for (k,t,h,l,akhir),kelas in ((a,''),(z,'jaga')):
            o+=f'<div class="petak {kelas}">{seni(k,t)}<h3>{T(h,b)}</h3>{I.senarai([T(i,b) for i in l])}'+(f'<div class="tindak">{T(akhir,b)}</div>' if akhir else '')+'</div>'
        return o+'</div>'
    return f
def jalur(h,l,sub=None): return lambda b: f'<div class="jalur jaga"><h2>{T(h,b)}</h2>'+(f'<p>{T(sub,b)}</p>' if sub else '')+I.senarai([T(i,b) for i in l])+'</div>'
def masa(h,x): return lambda b: f'<div class="jalur"><h2>{T(h,b)}</h2><div class="masa">'+''.join(f'<div><em>{T(a,b)}</em>{T(d,b)}</div>' for a,d in x)+'</div></div>'
def nota(x): return lambda b: f'<div class="nota">{T(x,b)}</div>'
def tajuk(x): return lambda b: f'<h2>{T(x,b)}</h2>'
def angka(*x): return lambda b: '<div class="angka">'+''.join(f'<div><em>{T(n,b)}</em>{T(d,b)}</div>' for n,d in x)+'</div>'
def naik(h,x): return lambda b: f'<div class="carta"><h3>{T(h,b)}</h3>'+''.join(f'<div class="naik"><span><b>{T(n,b)}</b>{T(d,b)}</span><em><small>{a}</small> → {z}</em></div>' for n,d,a,z in x)+'</div>'
def umur(h,s,x): return lambda b: f'<div class="jalur"><h2>{T(h,b)}</h2><p>{T(s,b)}</p><div class="umur">'+''.join(f'<div><i>{n}</i>{T(d,b)}</div>' for n,d in x)+'</div></div>'
def artikel(t,s,sumber,*blok_,jenis=('Artikel','Article')):
    return lambda b: I.halaman(T(jenis,b),T(t,b),T(s,b),''.join(f(b) for f in blok_),f'<b>{T(("Sumber:","Sources:"),b)}</b> '+T(sumber,b),'ringkas')

# ---- lakaran tambahan ----
def awan(x,y,s=1): return p(f'M{x} {y}a{11*s} {11*s} 0 0 1 {3*s} {-21*s}a{16*s} {16*s} 0 0 1 {30*s} {-4*s}a{13*s} {13*s} 0 0 1 {24*s} {6*s}a{10*s} {10*s} 0 0 1 0 {19*s}z','F')
def bual(x,y,w,h): return p(f'M{x+8} {y}h{w-16}a8 8 0 0 1 8 8v{h-16}a8 8 0 0 1-8 8h{-(w-34)}l-12 11v-11h-6a8 8 0 0 1-8-8v{-(h-16)}a8 8 0 0 1 8-8z','F')
def kertas(x,y,w=70,h=88): return r(x,y,w,h,'F',5)+''.join(p(f'M{x+12} {y+18+i*16}h{w-24}') for i in range(int((h-24)//16)))
G.update({
'tantrum': budak(88,82,1.25,False)+r(170,70,34,34,'a',4)+p('M170 87h34M187 70v34')+p('M126 58l12-8M130 74h14','m')+p('M66 90q-2 8 2 10M108 90q2 8-2 10','m'),
'peka': budak(120,80,1.35,False)+p('M80 128L92 84M160 128L148 84')+c(93,82,8,'F')+c(147,82,8,'F')+p('M60 56l14 8M52 82h16M180 56l-14 8M188 82h-16M66 32l10 14M174 32l-10 14','m'),
'kurang-peka': budak(120,84,1.25)+p('M70 44q50-34 100 0M170 44l-3-13M170 44l-13 3','m')+p('M66 136q54 16 108 0M66 136l3-12M66 136l13 3','m')+c(48,90,13,'a')+p('M36 90h24M48 78v24')+hati(196,86,1),
'telefon-klinik': r(56,30,60,110,'F',9)+p('M74 124h24')+p('M70 50h32M70 66h32M70 82h20','m')+rumah(168,76,1.05)+p('M168 56v14M161 63h14','m'),
'gigi-rumah': budak(82,84,1.2)+p('M106 104h46v9h-46zM106 104v-8h16v8','F')+p('M152 113q14 8 14 22','m')+p('M160 34h44v36h-44z','F')+p('M172 44q5-4 10 0q5-4 10 0q3 6-1 16h-3l-6-6l-6 6h-3q-4-10-1-16z','a'),
'kerusi-gigi': p('M54 58l22 48h68l20 22M76 106v30M56 138h64','b')+p('M46 52q8-8 16 2l22 44h62v14H76z','p')+c(150,42,18,'F')+p('M150 60v14M186 30v60M150 24V14h36v16','b')+p('M138 74l-10 14M150 78v14M162 74l10 14','m')+I.muka(150,42,.8),
'daftar': r(52,26,84,112,'F',7)+c(94,58,13,'p')+p('M72 90a22 16 0 0 1 44 0z','p')+p('M70 106h48M70 120h30')+p('M184 40a20 16 0 0 1 0 30a20 16 0 0 1 0-30M184 55c-30-34-44 8-6 6c-26 14-8 32 6-2c14 34 32 16 6 2c38 2 24-40-6-6z','a')+p('M184 48v24'),
'beratur': budak(58,84,.9)+budak(110,84,.9)+budak(162,84,.9)+p('M200 40v98M200 48h22v20h-22','m')+p('M30 138h190','t'),
'beg': p('M84 48v-8a16 16 0 0 1 16-16h40a16 16 0 0 1 16 16v8')+r(64,46,112,92,'F',14)+r(80,84,80,40,'p',8)+p('M80 100h80')+hati(120,66,.8)+r(50,78,14,44,'p',5)+r(176,78,14,44,'p',5),
'bilik-tenang': p('M40 138V34h160v104')+p('M56 138v-26q0-18 20-18t20 18v26z','p')+p('M56 118H44v20h64v-20H96')+c(160,58,16,'a')+p('M160 34v8M130 100q8-10 16 0t16 0t16 0M130 116q8-10 16 0t16 0t16 0','m')+p('M28 138h184'),
'ulang-segera': tudung(62,82,1.1)+budak(180,90,1.05)+bual(82,22,48,32)+bual(140,34,48,32)+p('M94 38q6-9 12 0t12 0M152 50q6-9 12 0t12 0','m'),
'ulang-tertunda': budak(166,90,1.15)+r(30,46,68,48,'F',6)+p('M50 94v12M78 94v12M44 106h40')+p('M56 60l18 10l-18 10z','a')+c(124,38,15,'F')+p('M124 30v8l6 4','m')+bual(158,20,50,30)+p('M170 35q6-9 12 0t12 0','m'),
'gambar-isyarat': tudung(72,74,1.15)+r(120,40,46,56,'F',6)+p('M133 60h20v14a5 5 0 0 1-5 5h-10a5 5 0 0 1-5-5zM153 63h3a4 4 0 0 1 0 9h-3','a')+p('M98 118q20-4 28-20')+r(176,52,38,46,'p',6)+p('M187 82v-14M193 82v-18M199 82v-18M205 82v-12','m'),
'flap': p('M120 48q-30-16-70-8v80q40-8 70 8q30-16 70-8V40q-40-8-70 8zM120 48v80','F')+r(64,58,40,36,'p',3)+p('M136 60l40-6v36l-40 6z','a')+p('M150 114q14-4 28-2M62 108q20-2 44 4','m'),
'minat': r(40,70,62,38,'F',5)+r(52,52,20,18,'p',3)+c(56,114,9,'a')+c(86,114,9,'a')+p('M102 90h12M46 46q-6-10 4-16','m')+r(114,76,44,32,'p',4)+c(126,114,8,'a')+c(148,114,8,'a')+p('M26 124h190')+hati(188,64,1.4),
'jeda': budak(150,86,1.15)+c(68,62,30,'F')+p('M59 50v24M77 50v24','m')+c(108,96,4,'F')+c(98,104,3,'F'),
'uniform': p('M84 34l-28 18l12 26l14-6v64h76V72l14 6l12-26l-28-18q-36 22-72 0z','F')+p('M104 42l16 18l16-18M120 60v76','b')+r(134,86,16,16,'p',3)+p('M114 60h12l4 34l-10 10l-10-10z','a')+dot(196,110,3)+p('M184 120h30v18h-30z','p'),
'ibu-bapa-bawa': tudung(82,74,1.25)+r(134,60,68,76,'F',6)+rumah(168,92,.65)+p('M150 122h36','m')+hati(150,40,.8),
'guru-bawa': orang(82,76,1.2)+p('M61 72c0-30 42-30 42 0q-21-10-42 0z','p')+r(126,36,88,62,'F',4)+p('M138 52h44M138 66h60M138 80h34','m')+p('M112 118l30-26'),
'sasaran': c(108,82,46,'F')+c(108,82,30,'p')+c(108,82,13,'a')+p('M108 82l70-48M178 34l4 14l16-10l-14-4z','m'),
'berdua': orang(74,82,1.1)+rambut(74,82,1.1)+tudung(166,78,1.1)+bual(94,20,52,30)+tanda(120,36),
'semula': r(50,40,88,92,'F',7)+p('M50 64h88M74 30v18M114 30v18')+tanda(94,96,1.6)+p('M204 82a26 26 0 1 1-8-19M196 48v16h-16','m'),
'ubat-puji': p('M38 40h72v52H38z','F')+p('M52 56l8 8l14-16','m')+p('M82 56h16M52 78h46')+bintang(130,40,7)+p('M160 34l6 13l14 2l-10 10l3 14l-13-7l-13 7l3-14l-10-10l14-2z','a')+'<g transform="rotate(-30 160 114)">'+r(130,102,60,24,'F',12)+p('M160 102h18a12 12 0 0 1 0 24h-18z','p')+'</g>',
'otak-imbas': r(44,30,112,84,'F',7)+p('M88 114v18M112 114v18M72 134h56')+p('M78 74q-8-12 5-20q8-13 22-6q16-3 18 10q9 12-5 18q-6 10-20 5q-14 4-20-7z','p')+p('M172 58l34 34M206 58l-34 34','m'),
'dna': p('M66 28c0 34 48 36 48 70s-48 20-48 44M114 28c0 34-48 36-48 70s48 20 48 44')+p('M72 42h36M76 56h28M72 100h36M76 114h28','m')+budak(176,84,1.05),
'lari-main': budak(74,72,1.05)+p('M50 132l12-22h24l14 22')+c(172,104,24,'F')+p('M150 96q22 14 44 0M172 80v48','m')+p('M130 60q18-22 36-4M166 56l2-12M166 56l-12 1','m')+p('M30 138h184'),
'suplemen': r(70,52,60,84,'F',8)+r(76,34,48,18,'p',4)+r(70,74,60,34,'p',2)+p('M86 91h28','m')+c(160,122,8,'a')+c(180,126,6,'F')+p('M168 44a11 11 0 1 1 14 11q-5 2-5 9','m')+dot(177,76,3),
'megafon': p('M76 78l64-34v78l-64-30z','p')+r(52,74,26,24,'F',4)+p('M66 98l6 30h16l-6-28','F')+p('M156 66q12 18 0 36M172 54q20 30 0 60','m'),
'tanda-soal': orang(72,84,1.15)+p('M52 82c0-28 40-28 40 0q-20-10-40 0z','p')+bual(112,26,92,62)+p('M140 50q2-10 11-10t10 9q0 7-10 11v4','m')+dot(150,74,3)+dot(176,58,3)+dot(188,58,3),
'fail': p('M44 50h50l12 14h88v72H44z','p')+p('M44 78h150v58H44z','F')+p('M66 98h60M66 114h84','m')+c(168,106,11,'a'),
'suara': budak(68,88,1.05)+tudung(130,76,1.1)+p('M168 62l26-14M172 78h28M168 94l26 12','m')+hati(100,36,.9),
'kedah': pin(182,50,1.15)+r(50,76,96,60,'F',3)+p('M40 78l58-34l58 34z','p')+r(90,104,18,32,'b',2)+r(60,88,16,14,'m',2)+r(120,88,16,14,'m',2)+p('M28 136h184')+p('M98 44V26l14 6l-14 6','m'),
'kelantan': p('M56 136V72h72v64M44 136h152')+p('M56 72h72M56 92h72M56 114h72M80 72v64M104 72v64','b')+p('M150 136V30h52M150 44l20-14M190 30v26','m')+r(180,56,20,16,'a',2),
'sabah': budak(120,84,1.2)+p('M84 54l36-16l36 16l-36 16z','a')+p('M148 58v22')+bintang(52,60)+bintang(192,64)+p('M40 138h160','t')+r(176,94,30,38,'F',3)+p('M182 106h18M182 116h12','m'),
'kad-ramai': r(38,40,100,68,'F',8)+c(64,66,9,'p')+p('M48 94a16 13 0 0 1 32 0z','p')+p('M92 62h34M92 76h34M92 90h20','m')+r(104,72,100,66,'F',8)+c(130,96,9,'a')+p('M114 124a16 13 0 0 1 32 0z','p')+p('M158 94h34M158 108h34','m'),
'tabika': r(40,34,96,54,'F',4)+p('M52 50h20M52 64h36','m')+c(112,58,11,'a')+budak(74,112,.8)+budak(124,112,.8)+blok(162,116,20,'a')+blok(184,116,20)+blok(173,95,20,'p'),
'terapi': tudung(68,72,1.15)+budak(170,84,1.05)+c(120,112,20,'a')+p('M102 104q18 12 36 0M120 92v40'),
'kerja': orang(120,62,1.15)+p('M98 58c0-30 44-30 44 0q-22-10-44 0z','p')+p('M58 104h124v32H58z','F')+r(96,84,48,28,'p',3)+p('M46 104h148M186 60h22v18h-22zM192 60v-6h10v6','b')+hati(120,102,.7),
'temu': orang(62,84,1.05)+rambut(62,84,1.05)+orang(178,84,1.05)+p('M160 80c0-24 36-24 36 0q-18-9-36 0z','p')+p('M96 112h48','m')+hati(120,60,1.2),
'baju-langkah': p('M34 48l-12 10l7 12l7-4v40h32v-40l7 4l7-12l-12-10q-18 10-36 0z','F')+p('M102 56l22 18l-22 18','m')+p('M150 48l-12 10l7 12l7-4v40h32v-40l7 4l7-12l-12-10q-18 10-36 0z','p')+tanda(210,112,1.2)+p('M30 132h180','t'),
'langkah-akhir': p('M30 134h40v-22h40v-22h40V68h48v66z','F')+r(150,68,48,66,'p',2)+budak(174,34,.55)+p('M42 96q14-34 66-46','m')+p('M108 50l-14-2M108 50l-8 11','m')+hati(214,40,.7),
'papan-pilihan': r(30,30,180,92,'F',8)+r(44,44,44,50,'p',5)+r(98,44,44,50,'b',5)+r(152,44,44,50,'p',5)+c(66,69,12,'a')+p('M106 62q7-5 14 0q7-5 14 0v18q-7-5-14 0q-7-5-14 0zM120 62v18')+blok(162,66,12,'F')+blok(174,66,12,'a')+blok(168,54,12,'F')+p('M120 140v-34M112 114l8-9l8 9','m'),
'dahulu-kemudian': r(26,40,80,80,'F',8)+r(134,40,80,80,'p',8)+p('M48 100l30-36','m')+r(74,52,18,12,'a',3)+p('M112 80h14M120 73l8 7l-8 7','m')+p('M150 64q12-7 24 0q12-7 24 0v32q-12-7-24 0q-12-7-24 0zM174 64v32','F'),
'pinggan-esok': c(82,88,38,'F')+c(82,88,24,'p')+p('M134 128a40 12 0 0 1 80 0z','p')+c(174,58,20,'a')+p('M174 28v-7M204 58h7M195 37l5-5M153 37l-5-5','m')+p('M26 134h190'),
'teh': p('M70 66h76v44a22 22 0 0 1-22 22h-32a22 22 0 0 1-22-22zM146 76h12a15 15 0 0 1 0 30h-12','a')+p('M92 52q-9-12 0-24M112 52q-9-12 0-24M132 52q-9-12 0-24','m')+p('M50 138h124')+hati(196,56,1),
'nafas': tudung(92,72,1.35)+p('M140 78q14-10 28 0t28 0M140 94q14-10 28 0t28 0M140 62q14-10 28 0t28 0','m'),
})

DUA = ('t.t.','n.d.')
SEMUA = {
# ================= kehidupan harian =================
'meltdown': artikel(('Tantrum atau meltdown?','Tantrum or meltdown?'),('Nampak serupa, tetapi punca dan cara membantu berbeza.','They look alike, but the cause and the way to help differ.'),
  ('MedlinePlus (2025); Cleveland Clinic (2025); National Autistic Society (2020); Misheva (2025).',)*2,
  banding(('tantrum','A',('Tantrum','Tantrum'),[('Sering kerana kehendak tidak dipenuhi','Often about an unmet want or need'),('Lebih kerap ketika letih, lapar atau sakit','More frequent when tired, hungry or unwell'),('Jarang selepas umur 5 tahun','Rare after age 5')],('<b>Kekal tenang</b>, jangan mengalah, dan puji apabila anak bertenang.','<b>Stay calm</b>, do not give in, and praise your child for calming down.')),
          ('meltdown-atau-tantrum','D',('Meltdown','Meltdown'),[('Terbeban oleh deria atau emosi','Overwhelmed by senses or emotions'),('Selalunya di luar kawalan anak','Usually beyond the child’s control'),('Bukan tingkah laku nakal','Not naughty behaviour')],('<b>Kurangkan beban</b>: ruang tenang, beri masa, jangan menghakimi.','<b>Reduce the load</b>: a calm space, time, and no judgement.'))),
  jalur(('Tanda awal sebelum meltdown','Early signs before a meltdown'),[('Berjalan mundar-mandir','Pacing'),('Bertanya soalan yang sama berulang kali','Asking the same question again and again'),('Menggoyangkan badan','Rocking'),('Tiba-tiba menjadi sangat kaku','Suddenly going very still')]),
  nota(('<b>Shutdown</b> lebih senyap: anak menjadi diam atau menarik diri. Ia juga tanda anak terbeban.','<b>A shutdown</b> is quieter: a child goes silent or withdraws. It is also a sign of being overwhelmed.'))),
'deria': artikel(('Terlalu peka atau kurang peka?','Over- or under-sensitive?'),('Seorang anak boleh mengalami kedua-duanya, ikut deria, situasi dan masa.','One child can be both, depending on the sense, the situation and the time.'),
  ('National Autistic Society (t.t.); Autistica (2021).','National Autistic Society (n.d.); Autistica (2021).'),
  banding(('peka','A',('Terlalu peka','Over-sensitive'),[('Bunyi terasa jauh lebih kuat','Sounds feel much louder'),('Menutup telinga di majlis','Covers ears at gatherings'),('Terganggu oleh label baju','Bothered by clothing labels')],None),
          ('kurang-peka','C',('Kurang peka','Under-sensitive'),[('Mencari rangsangan, contohnya membuat bunyi','Seeks input, such as making noise'),('Suka dipeluk erat atau berpusing','Loves tight hugs or spinning'),('Mungkin kurang sedar kesakitan','May not notice pain')],None)),
  tajuk(('Apa yang boleh kita buat','What we can do')),
  petak('empat',('log-pemerhatian','A',('Catat','Take notes'),('Bila, di mana dan apa pencetusnya.','When, where and what set it off.')),('perbezaan-deria-autisme','B',('Sediakan alat','Offer tools'),('Fon kepala, cermin mata hitam, lampu malap.','Headphones, sunglasses, dimmer lights.')),
        ('ekolalia-anak-mengulang-kata-kata','C',('Beritahu awal','Tell them early'),('Terangkan suasana tempat yang akan dikunjungi.','Describe the place you are going to visit.')),('ko-regulasi','A',('Jangan paksa','Do not force'),('Elak mendedahkan anak kepada pencetus yang diketahui.','Avoid exposing your child to known triggers.'))),
  nota(('<b>Tanda bebanan deria:</b> berhenti bercakap, mundar-mandir, menggoyangkan badan, atau reaksi yang sangat kuat.','<b>Signs of sensory overload:</b> going quiet, pacing, rocking, or very strong reactions.'))),
'adik': artikel(('5 cara menyokong adik‑beradik','5 ways to support siblings'),('Supaya anak yang lain tahu kita nampak mereka juga.','So our other children know we see them too.'),
  ('Raising Children Network (t.t.); Aspect (t.t.).','Raising Children Network (n.d.); Aspect (n.d.).'),
  langkah(('ulang-segera','A',('Terangkan autisme','Explain autism'),('Guna bahasa yang sesuai dengan umurnya. Tanya dahulu apa yang dia sudah tahu.','Use words that suit their age. First ask what they already know.')),
          ('membaca-buku-bersama-anak-autisme-kajian','B',('Masa berdua','One-on-one time'),('Cerita sebelum tidur atau permainan papan pun memadai.','A bedtime story or a board game is enough.')),
          ('sasaran','C',('Adil, tidak semestinya sama','Fair, not always the same'),('Peraturan yang jelas. Tugasan ikut umur dan kebolehan.','Clear rules. Chores that match age and ability.')),
          ('dunia-emosi','A',('Dengar perasaan mereka','Hear their feelings'),('Cemburu, malu atau risau itu normal. Akui tanpa menghakimi.','Jealousy, embarrassment or worry is normal. Accept it without judging.')),
          ('adik-beradik-anak-autisme','B',('Seronok bersama','Have fun together'),('Cari aktiviti yang semua anak suka, dan kumpulan sokongan adik-beradik.','Find activities everyone enjoys, and sibling support groups.'))),
  nota(('<b>Pertimbangkan bantuan kaunselor</b> jika anak menarik diri, mudah marah, cemas atau murung.','<b>Consider a counsellor</b> if a child withdraws, is easily angered, anxious or low.'))),
'gigi': artikel(('Bersedia ke klinik gigi','Getting ready for the dentist'),('Tiga peringkat, ikut rentak anak.','Three stages, at your child’s pace.'),
  ('National Autistic Society (2020); Raising Children Network (2025); Sarris (2023).',)*2,
  langkah(('telefon-klinik','A',('Hubungi klinik','Contact the clinic'),('Beritahu perkara yang membantu anak sebelum hari temu janji.','Before the day, tell them what helps your child.')),
          ('gigi-rumah','B',('Berlatih di rumah','Practise at home'),('Cerita sosial, gambar setiap langkah, dan main “doktor gigi”.','Social stories, a picture for each step, and playing “dentist”.')),
          ('kerusi-gigi','C',('Hari lawatan','On the day'),('Bawa barang penenang, fon kepala dan snek. Minta rehat jika anak tertekan.','Bring comfort items, headphones and snacks. Ask for a break if your child is distressed.'))),
  jalur(('Boleh tanya klinik','What to ask the clinic'),[('Giliran pertama atau slot yang lebih panjang?','The first slot of the day, or a longer one?'),('Boleh singgah dahulu untuk melihat bilik?','Can we visit first to see the room?'),('Boleh malapkan lampu atau guna bilik yang senyap?','Can the lights be dimmed, or is there a quieter room?'),('Boleh bercakap perlahan-lahan dengan ayat mudah?','Can the dentist speak slowly in simple sentences?')]),
  nota(('<b>Jangan tunggu</b> jika anak sakit gigi, bengkak atau tidak mahu makan. Hubungi klinik gigi atau doktor secepat mungkin.','<b>Do not wait</b> if your child has toothache, swelling or refuses to eat. Call a dentist or doctor as soon as possible.'))),
'terbang': artikel(('Terbang dari KLIA bersama anak','Flying from KLIA with your child'),('Lima perkara untuk diatur, dari rumah hingga lapangan terbang.','Five things to arrange, from home to the airport.'),
  ('Malaysia Airports (t.t.); Routes (2025); The Sun (2026); Aspect (t.t.); Child Mind Institute (2026).','Malaysia Airports (n.d.); Routes (2025); The Sun (2026); Aspect (n.d.); Child Mind Institute (2026).'),
  langkah(('daftar','A',('Daftar Butterfly Effect','Register for Butterfly Effect'),('Sekurang-kurangnya <b>3 hari</b> sebelum terbang, dengan kad OKU atau surat hospital atau klinik.','At least <b>3 days</b> before flying, with an OKU card or a hospital or clinic letter.')),
          ('beratur','B',('Berlatih dahulu','Practise first'),('Beratur, pemeriksaan keselamatan dan tali pinggang keledar.','Queuing, security checks and wearing a seat belt.')),
          ('beg','C',('Kemas beg deria','Pack a sensory bag'),('Fon kepala, snek biasa, peranti dicas dan pakaian ganti.','Headphones, familiar snacks, a charged device and spare clothes.')),
          ('terbang-bersama-anak-autisme-klia','A',('Tiba awal','Arrive early'),('Maklumkan keperluan anak kepada syarikat penerbangan dan anak kapal.','Tell the airline and cabin crew what your child needs.')),
          ('bilik-tenang','B',('Bilik Tenang','Calm Room'),('Ruang rendah rangsangan di kedua-dua terminal KLIA.','A low-stimulation space in both KLIA terminals.'))),
  nota(('<b>Terlepas pendaftaran?</b> Minta bantuan di kaunter informasi. Syarat boleh berubah, jadi semak laman Malaysia Airports dahulu.','<b>Missed registration?</b> Ask at the information counter. Requirements can change, so check the Malaysia Airports website first.'))),
'ekolalia': artikel(('Apabila anak mengulang kata‑kata','When your child repeats words'),('Dua jenis ekolalia, dan cara kita boleh membalasnya.','Two types of echolalia, and how we can respond.'),
  ('Cleveland Clinic (2023); Cohn et al. (2022).',)*2,
  petak('dua',('ulang-segera','A',('Segera','Immediate'),('Anak mengulang sejurus selepas mendengarnya.','Your child repeats it right after hearing it.')),('ulang-tertunda','B',('Tertunda','Delayed'),('Dialog kartun muncul semula beberapa hari kemudian.','A cartoon line comes back days later.'))),
  jalur(('Ulangan boleh bermaksud','Repeating can mean'),[('“Ini giliran saya bercakap”','“It is my turn to talk”'),('“Saya mahu itu”','“I want that”'),('“Saya tidak mahu”','“I do not want to”'),('“Ya”','“Yes”')]),
  tajuk(('Cara membalas di rumah','How to respond at home')),
  petak('tiga',('ko-regulasi','A',('Balas maksud','Answer the meaning'),('Bukan perkataannya semata-mata','Not just the words')),('gambar-isyarat','C',('Guna gambar','Use pictures'),('Atau isyarat tangan','Or hand gestures')),('log-pemerhatian','B',('Catat frasa','Note phrases'),('Dan dari mana ia datang','And where they came from'))),
  nota(('<b>Hubungi doktor</b> jika ekolalia berterusan selepas umur 3 tahun, atau anak yang sudah berkomunikasi dengan baik kembali mengulang.','<b>Call a doctor</b> if echolalia continues after age 3, or a child who was communicating well starts repeating again.'))),
'membaca': artikel(('Membaca bersama anak autisme','Reading with your autistic child'),('Apa yang kajian 2026 temui, dan idea untuk malam ini.','What a 2026 study found, and ideas for tonight.'),
  ('Pecukonis &amp; Geffin (2026); Dolan (2026); Raising Children Network (2026).',)*2,
  angka(('1,217',('kanak-kanak autistik di Amerika Syarikat','autistic children in the United States')),(('2–5','2–5'),('tahun, umur mereka','years, their age range'))),
  petak('dua',('membaca-buku-bersama-anak-autisme-kajian','A',('Kerap dibacakan buku','Read to more often'),('Cenderung mempunyai bahasa yang lebih kukuh.','Tended to have stronger language.')),('kandungan-media-sosial','B',('Masa skrin','Screen time'),('Tidak berkait dengan bahasa dalam kajian ini. Kualitinya tidak diukur.','Not linked to language in this study. Its quality was not measured.'))),
  tajuk(('Cuba di rumah','Try at home')),
  petak('tiga',('flap','A',('Buku timbul','Flap books'),('Bergilir membuka setiap lipatan','Take turns opening each flap')),('jeda','C',('Berhenti seketika','Pause'),('Beri anak masa untuk membalas','Give your child time to respond')),('minat','B',('Ikut minat','Follow interests'),('Kereta api, haiwan atau watak','Trains, animals or characters'))),
  nota(('<b>Kaitan bukan punca.</b> Kajian ini tidak membuktikan bahawa membaca menyebabkan bahasa bertambah baik.','<b>A link is not a cause.</b> The study does not prove that reading made language better.'))),
'cuti': artikel(('Cuti sekolah yang lebih tenang','A calmer school holiday'),('Daripada hari pertama cuti hingga minggu pertama sekolah.','From the first day off to the first week of school.'),
  ('Amaze (2023); NAS (t.t.); Queensland Government (2013); Aspect (2026); Raising Children Network (t.t.); Bernama (2026).','Amaze (2023); NAS (n.d.); Queensland Government (2013); Aspect (2026); Raising Children Network (n.d.); Bernama (2026).'),
  langkah(('rutin-harian','A',('Kekalkan rutin','Keep some routine'),('Beberapa waktu tetap: bangun, makan tengah hari, mandi petang.','A few fixed points: waking up, lunch, evening bath.')),
          ('cuti-sekolah-akhir-tahun-anak-autisme','B',('Kalendar visual','Visual calendar'),('Tunjukkan berapa lama cuti dan apa yang dirancang.','Show how long the break is and what is planned.')),
          ('kit-tenang','C',('Keluar dengan pelan','Go out with a plan'),('Kit deria, sudut tenang, dan isyarat untuk minta rehat.','A sensory kit, a quiet corner, and a signal for a break.')),
          ('refleksi-ibu-bapa','A',('Rehat untuk kita','Rest for us'),('Minta bantuan tanpa rasa bersalah. Ingat adik-beradik juga.','Ask for help without guilt. Remember siblings too.')),
          ('uniform','B',('Berlatih untuk sekolah','Practise for school'),('Pakai seragam, guna bekas makanan, dan lawat sekolah.','Wear the uniform, use the lunch box, and visit the school.'))),
  masa(('Sekolah dibuka','School reopens'),[(('4 Januari 2027','4 January 2027'),('sesi persekolahan 2027 bermula','the 2027 school session begins')),(('Minggu pertama','First weeks'),('beri masa rehat selepas sekolah','allow rest time after school'))])),
# ================= sekolah, kajian, dasar =================
'rpi': artikel(('RPI: dirancang bersama','The RPI: planned together'),('Pelan pembelajaran untuk seorang anak, bukan seluruh kelas.','A learning plan for one child, not the whole class.'),
  ('KPM (2015); Faizanah Abdul Alim Sidique (2026).','Ministry of Education Malaysia (2015); Faizanah Abdul Alim Sidique (2026).'),
  banding(('ibu-bapa-bawa','A',('Ibu bapa kongsi','Parents share'),[('Apa yang membantu di rumah','What helps at home'),('Bunyi atau situasi yang mengganggu','Sounds or situations that upset'),('Kemahiran kecil yang baru dikuasai','Small skills newly learned')],None),
          ('guru-bawa','B',('Guru kongsi','Teachers share'),[('Pemerhatian di kelas','What they notice in class'),('Kekuatan anak di sekolah','Your child’s strengths at school')],None)),
  tajuk(('Setuju tentang tiga perkara','Agree on three things')),
  petak('tiga',('sasaran','A',('Matlamat','Goals'),('Yang boleh diukur','That can be measured')),('berdua','C',('Siapa','Who'),('Yang memberi sokongan','Will give support')),('semula','B',('Bila','When'),('Kemajuan disemak semula','Progress is reviewed'))),
  nota(('<b>Tidak setuju dengan keputusan panel penempatan?</b> Rayuan bertulis boleh dibuat dalam masa <b>30 hari</b>.','<b>Disagree with the placement panel?</b> You can appeal in writing within <b>30 days</b>.'))),
'akomodasi': artikel(('Akomodasi kelas ADHD: apa yang diuji','ADHD classroom accommodations: what was tested'),('Satu ujian klinikal rawak di Amerika Syarikat, 2026.','One randomised clinical trial in the United States, 2026.'),
  ('Fabiano et al. (2026); FIU (2026); Dolan (2026).',)*2,
  angka(('280',('didaftarkan','enrolled')),('255',('memulakan program','started')),('235',('menamatkannya','completed'))),
  banding(('akomodasi-kelas-adhd-kajian-2026','A',('Empat akomodasi','Four accommodations'),[('Masa tambahan','Extra time'),('Rehat yang kerap','Frequent breaks'),('Ruang kurang gangguan','A low-distraction space'),('Berdiri di meja','Standing at the desk')],('<b>Tiada peningkatan signifikan</b> pada tingkah laku atau akademik.','<b>No significant improvement</b> in behaviour or academic work.')),
          ('ubat-puji','B',('Rawatan lain','Other treatments'),[('Intervensi tingkah laku: papan mata, pujian khusus, kad laporan harian','Behavioural support: points board, specific praise, daily report card'),('Ubat perangsang','Stimulant medicine')],('<b>Kurang pelanggaran</b> peraturan kelas.','<b>Fewer</b> classroom rule violations.'))),
  nota(('<b>Jangan buang akomodasi secara tiba-tiba.</b> Kajian ini jangka pendek dan dibuat dalam program musim panas, bukan sekolah biasa. Semak bersama guru sama ada setiap satu membantu anak.','<b>Do not drop accommodations suddenly.</b> This was a short-term study in a summer programme, not a regular school. Check with the teacher whether each one helps your child.')),
  nota(('Keputusan tentang ubat mesti dibuat bersama doktor.','Any decision about medicine must be made with a doctor.'))),
'intervensi': artikel(('Intervensi melalui ibu bapa','Parent-mediated intervention'),('Kesan kecil tetapi positif bagi anak bawah tiga tahun.','Small but positive effects for children under three.'),
  ('Zhao et al. (2025); KKM (2014).','Zhao et al. (2025); Ministry of Health Malaysia (2014).'),
  angka(('31',('kajian disemak','studies reviewed')),('26',('digabung dalam meta-analisis','pooled in the meta-analysis'))),
  banding(('intervensi-melalui-ibu-bapa-autisme','A',('Peningkatan kecil','Small gains'),[('Interaksi ibu bapa dan anak','Parent–child interaction'),('Kemahiran hidup harian','Daily living skills'),('Komunikasi sosial','Social communication')],None),
          ('apa-itu-adhd','B',('Tiada kesan signifikan','No significant effect'),[('Kebolehan kognitif','Cognitive ability'),('Bahasa','Language'),('Kemahiran motor','Motor skills')],None)),
  tajuk(('Apa yang boleh kita buat','What we can do')),
  petak('tiga',('berdua','A',('Tanya','Ask'),('Minta ahli terapi tunjukkan strategi','Ask the therapist to show you strategies')),('rutin-harian','C',('Pilih rutin','Pick a routine'),('Satu atau dua sahaja, seperti waktu makan','Just one or two, such as mealtimes')),('minggu-3','B',('Jangan membebani diri','Go easy on yourself'),('Kemajuan anak bukan ukuran kita','Progress is not a measure of us'))),
  nota(('<b>Melengkapkan, bukan menggantikan</b> penilaian dan terapi oleh pakar. Tahap keyakinan bukti ini sederhana hingga rendah.','<b>It adds to, and does not replace,</b> specialist assessment and therapy. Confidence in this evidence is moderate to low.'))),
'konsensus': artikel(('Konsensus ADHD 2026 secara ringkas','The 2026 ADHD consensus in brief'),('Empat dapatan yang paling berkaitan dengan ibu bapa.','The four findings that matter most to parents.'),
  ('AADPA (2026), kemas kini Kenyataan Konsensus Antarabangsa Persekutuan ADHD Sedunia.','AADPA (2026), update to the World Federation of ADHD International Consensus Statement.'),
  angka(('118',('penulis','authors')),('29',('negara','countries')),('252',('pernyataan baharu','new statements'))),
  petak('empat',('otak-imbas','A',('Tiada ujian tunggal','No single test'),('Imbasan otak atau satu ujian tidak boleh mendiagnosis ADHD. Penilaian klinikal penuh diperlukan.','No brain scan or single test can diagnose ADHD. It takes a full clinical assessment.')),
        ('dna','B',('Bukan salah ibu bapa','Not the parents’ fault'),('Pengaruh genetik ADHD adalah tinggi, di samping faktor persekitaran.','Genetic influence on ADHD is high, alongside environmental factors.')),
        ('lari-main','C',('Sokongan berbukti','Backed by evidence'),('Latihan ibu bapa dan aktiviti fizikal, selain ubat dengan pemantauan.','Parent training and physical activity, as well as monitored medicine.')),
        ('suplemen','A',('Berhati-hati','Be careful'),('Suplemen yang dikaji dan neurofeedback tidak disokong sebagai rawatan simptom teras.','The supplements studied and neurofeedback are not supported as treatments for core symptoms.'))),
  nota(('<b>Ragu dengan dakwaan tentang ADHD?</b> Tanya doktor atau pakar yang merawat anak.','<b>Unsure about a claim on ADHD?</b> Ask the doctor or specialist who treats your child.'))),
'kelas': artikel(('Kelas khas autisme 2027','Autism-specific classes in 2027'),('Apa yang sudah diumumkan, dan apa yang belum.','What has been announced, and what has not.'),
  ('BERNAMA (2026); Jeevita (2026a, 2026b); Faizanah Abdul Alim Sidique (2026).',)*2,
  banding(('megafon','A',('Sudah diumumkan','Announced'),[('Kelas khusus bermula pada 2027','Specific classes start in 2027'),('Pembelajaran yang lebih bersasar','More targeted learning'),('Melengkapkan program Permata','Adds to the Permata programme')],None),
          ('tanda-soal','B',('Belum jelas','Still unclear'),[('Bentuk sokongan tambahan','The extra support given'),('Siapa menentukan penempatan','Who decides on placement'),('Siapa yang layak','Who qualifies'),('Bilangan tempat dan guru','Number of places and teachers')],None)),
  tajuk(('Bilangan murid sekelas','Pupils per class')),
  angka(('7',('murid dalam kelas PPKI yang ideal','pupils in an ideal PPKI class')),('10',('murid dalam sesetengah kelas sekarang','pupils in some classes now'))),
  tajuk(('Sementara menunggu','While we wait')),
  petak('tiga',('guru-bawa','A',('Tanya sekolah','Ask the school'),('Adakah sekolah anak terlibat?','Is your child’s school involved?')),('fail','C',('Simpan laporan','Keep reports'),('Doktor, terapi dan nota tentang anak','Doctor, therapy and notes on your child')),('suara','B',('Bersuara','Speak up'),('Kita mengenali anak dengan baik','We know our child well')))),
'pusat': artikel(('Pusat intervensi awal: tiga negeri','Early intervention centres: three states'),('Mana yang sudah dibuka, dan mana yang perlu ditunggu.','What is open now, and what is still to come.'),
  ('Adib Haiqal (2026); Sinar Harian (2026); Warta Oriental (2026); KKM (2014).','Adib Haiqal (2026); Sinar Harian (2026); Warta Oriental (2026); Ministry of Health Malaysia (2014).'),
  langkah(('kedah','A',('Kedah: sudah dirasmikan','Kedah: officially opened'),('PERMATA Kurnia, 14 Jun 2026. Boleh menerima hingga <b>140 murid</b> apabila beroperasi sepenuhnya.','PERMATA Kurnia, 14 June 2026. Room for up to <b>140 pupils</b> once fully running.')),
          ('kelantan','C',('Kelantan: dijangka 2028','Kelantan: expected in 2028'),('Pusat USM di Kubang Kerian, untuk mengesan autisme seawal 18 bulan.','A USM centre in Kubang Kerian, to detect autism from 18 months.')),
          ('sabah','B',('Sabah: konvokesyen pertama','Sabah: first convocation'),('<b>35 kanak-kanak</b> PAUS ditawarkan tempat dalam PPKI.','<b>35 children</b> from PAUS were offered places in PPKI.'))),
  umur(('Mula saringan sekarang','Start screening now'),('Saringan M-CHAT tidak perlu menunggu pusat baharu.','M-CHAT screening does not have to wait for a new centre.'),[('18',('<b>bulan</b><br>saringan pertama','<b>months</b><br>first screening')),('24',('<b>bulan</b><br>ulang jika lulus','<b>months</b><br>repeat if passed')),('30',('<b>bulan</b><br>had umur jika terlepas','<b>months</b><br>upper limit if missed'))]),
  nota(('<b>Lulus saringan tetapi masih risau?</b> Garis panduan KKM menyebut anak perlu dirujuk pada apa-apa umur jika keluarga mengesyaki autisme.','<b>Passed the screening but still worried?</b> MOH guidelines say a child should be referred at any age if the family suspects autism.'))),
'berita': artikel(('Berita OKU Disember 2026','OKU news, December 2026'),('Empat angka, dan siapa yang perlu ditanya.','Four numbers, and who to ask.'),
  ('RTM (2026); Bernama (2026); The Star (2026a, 2026b, 2026c).',)*2,
  petak('empat',('kad-ramai','A',('881,679','881,679'),('OKU berdaftar. Kira-kira <b>41%</b> dalam kategori pembelajaran.','registered OKU. About <b>41%</b> in the learning category.')),
        ('tabika','B',('151 kelas','151 classes'),('Tabika Tunas Istimewa mulai Januari, untuk umur 5 dan 6 tahun.','of Tabika Tunas Istimewa from January, for ages 5 and 6.')),
        ('terapi','C',('15 pusat','15 centres'),('PDK dinaik taraf untuk OKU sindrom Down. Lokasi belum diumumkan.','PDK upgraded for people with Down syndrome. Locations not yet announced.')),
        ('kerja','A',('6%','6%'),('Sasaran minimum OKU dalam perkhidmatan awam, daripada 1%.','Minimum target for OKU in the public service, up from 1%.'))),
  jalur(('Siapa yang perlu ditanya','Who to ask'),[('<b>JKM</b>: pendaftaran OKU','<b>JKM</b>: OKU registration'),('<b>KEMAS</b>: Tabika Tunas Istimewa','<b>KEMAS</b>: Tabika Tunas Istimewa'),('<b>PDK</b>: pusat sindrom Down','<b>PDK</b>: Down syndrome centres'),('<b>JPA</b>: peluang kerja','<b>JPA</b>: job opportunities')])),
'belanjawan': artikel(('Belanjawan 2027 untuk keluarga OKU','Budget 2027 for OKU families'),('Kadar yang naik, dan sokongan lain untuk anak kita.','Rates that go up, and other support for our children.'),
  ('Bernama (2026a, 2026b); The Star (2026a, 2026b).',)*2,
  naik(('Kadar yang dinaikkan','Rates that go up'),[(('Elaun EMBPK','EMBPK allowance'),('murid berkeperluan khas, sebulan','pupils with special needs, monthly'),'RM150','RM200'),
     (('Elaun penjagaan','Care allowance'),('OKU terlantar atau pesakit kronik, sebulan','bedridden OKU or chronic patients, monthly'),'RM500','RM600'),
     (('Had pendapatan Elaun Pekerja OKU','OKU Worker Allowance income limit'),('untuk layak menerima elaun','to qualify for the allowance'),'RM1,700','RM2,000')]),
  tajuk(('Sokongan lain','Other support')),
  petak('tiga',('tabika','A',('130+ kelas','130+ classes'),('Tabika Tunas Istimewa baharu di luar bandar','New Tabika Tunas Istimewa in rural areas')),('kedah','C',('2 pusat','2 centres'),('Permata Kurnia baharu di Melaka dan Pahang','New Permata Kurnia in Melaka and Pahang')),('kelebihan-kad-oku','B',('RM1,000','RM1,000'),('Subsidi sekali bagi anak autisme yang layak, mulai 2026','One-off subsidy for eligible autistic children, from 2026'))),
  nota(('<b>Kad OKU</b> kadangkala menjadi syarat bantuan. Banyak butiran belum diumumkan, jadi tanya sekolah, KEMAS atau JKM.','<b>The OKU card</b> is sometimes a condition for support. Many details are not out yet, so ask the school, KEMAS or JKM.'))),
# ================= panduan ibu bapa =================
'pembelajaran-di-rumah': artikel(('Belajar di rumah, satu kemahiran dahulu','Learning at home, one skill at a time'),('Dalam rutin yang memang berlaku setiap hari.','In routines that happen every day anyway.'),
  ('Raising Children Network (2026a, 2026b); Sam & AFIRM Team (2024a, 2024b).',)*2,
  langkah(('sasaran','A',('Pilih satu kemahiran','Choose one skill'),('Yang diperlukan setiap hari, contohnya memakai baju‑T.','One that is needed every day, such as putting on a T‑shirt.')),
          ('baju-langkah','B',('Pecahkan kepada langkah kecil','Break it into small steps'),('Bentang, masukkan kepala, masukkan tangan, tarik ke bawah.','Lay it out, head through, arms through, pull it down.')),
          ('rutin-harian','C',('Tunjukkan dengan gambar','Show it with pictures'),('Satu gambar bagi setiap langkah, disusun ikut urutan.','One picture for each step, placed in order.')),
          ('langkah-akhir','A',('Mula dari langkah terakhir','Start from the last step'),('Kita bantu di awal. <b>Anak yang menyiapkannya.</b>','We help at the start. <b>The child finishes it.</b>')),
          ('intervensi-melalui-ibu-bapa-autisme','B',('Kurangkan bantuan','Help less over time'),('Sedikit demi sedikit, dan puji dengan cara yang anak suka.','Little by little, with praise your child enjoys.'))),
  tajuk(('Tiga sokongan visual yang mudah','Three easy visual supports')),
  petak('tiga',('pembelajaran-di-rumah','A',('Jadual visual','Visual schedule'),('Urutan sehari atau satu rutin.','The order of a day or one routine.')),('dahulu-kemudian','C',('Dahulu, kemudian','First, then'),('Dahulu gosok gigi, kemudian baca buku.','First brush teeth, then read a book.')),('papan-pilihan','B',('Papan pilihan','Choice board'),('Anak menunjuk apa yang dia mahu.','Your child points to what they want.'))),
  nota(('<b>Berhenti dahulu</b> jika anak menangis, menolak atau menutup telinga. Semak sama ada langkah itu terlalu sukar, atau anak letih dan lapar.','<b>Stop first</b> if your child cries, pushes away or covers their ears. Check whether the step is too hard, or your child is tired or hungry.')),jenis=('Panduan Ibu Bapa','Parent Guide')),
'kesejahteraan-ibu-bapa': artikel(('Jaga diri anda juga','Look after yourself too'),('Untuk ibu bapa anak autisme, pada hari yang sukar.','For parents of autistic children, on a hard day.'),
  ('Raising Children Network (2026); The Star (2026); Befrienders; UNICEF Malaysia. Nombor disemak 24 Disember 2026.','Raising Children Network (2026); The Star (2026); Befrienders; UNICEF Malaysia. Numbers checked 24 December 2026.'),
  petak('empat',('pinggan-esok','A',('Turunkan jangkaan','Lower expectations'),('Masak yang ringkas. Pinggan boleh dibasuh esok.','Cook something simple. The dishes can wait.')),('teh','C',('Rehat pendek','Take a short break'),('Secawan teh, atau beberapa minit di luar rumah.','A cup of tea, or a few minutes outside.')),
        ('nafas','B',('Tarik nafas','Breathe'),('Perlahan-lahan, apabila tekanan mula naik.','Slowly, when stress starts to build.')),('kesejahteraan-ibu-bapa','A',('Bercakap baik','Speak kindly'),('“Saya sedang buat yang terbaik yang saya mampu.”','“I’m doing the best that I can.”'))),
  tajuk(('Minta bantuan yang khusus','Ask for specific help')),
  petak('dua',('berdua','C',('Pasangan','Your partner'),('“Boleh uruskan mandi dan tidur malam ini?”','“Can you handle bath and bedtime tonight?”')),('minggu-4','A',('Keluarga dan rakan','Family and friends'),('“Boleh jaga dia Sabtu ini, pukul 3 hingga 5?”','“Could you look after them this Saturday, 3 to 5?”'))),
  nota(('<b>Jumpa doktor</b> jika tekanan terasa sangat berat atau datang setiap hari.','<b>See a doctor</b> if stress feels severe or comes every day.')),
  masa(('Perlu bercakap dengan seseorang?','Need someone to talk to?'),[('15555',('<b>Talian HEAL (KKM)</b><br>8 pagi hingga 12 tengah malam','<b>Talian HEAL (Ministry of Health)</b><br>8 am to midnight')),('03-7627 2929',('<b>Befrienders KL</b><br>24 jam','<b>Befrienders KL</b><br>24 hours')),('15999',('<b>Talian Kasih</b><br>24 jam','<b>Talian Kasih</b><br>24 hours')),('999',('<b>Kecemasan</b><br>24 jam','<b>Emergency</b><br>24 hours'))]),jenis=('Panduan Ibu Bapa','Parent Guide')),
}
