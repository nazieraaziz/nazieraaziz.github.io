"""Lakaran untuk halaman minggu P.E.A.C.E. (images/peace/) dan peranan di Advokasi (images/advokasi/). Tanpa teks: sama untuk BM dan EN.
Guna: python3 scripts/lakaran-peace.py <folder-peace> <folder-advokasi>
Nama fail P.E.A.C.E. = id topik dalam _data/peace_minggu/*.yml, atau minggu-<N> untuk kepala halaman."""
import sys, os, importlib.util
_s = importlib.util.spec_from_file_location('ls', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lakaran-senarai.py'))
L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)
c,p,r,dot,muka,orang,tudung,rambut,budak,hati,pin,rumah,tanda,bintang,blok = (getattr(L,n) for n in 'c p r dot muka orang tudung rambut budak hati pin rumah tanda bintang blok'.split())
# warna minggu, sama dengan peace.css: latar, bulatan, garisan, aksen, isian, isian lembut, isian aksen
L.T.update({'sage':('#E1EADD','#F0F5EE','#46664F','#94512F','#FFFFFF','#C3D6C2','#E3A987'),
 'blue':('#E0ECF4','#F0F6FA','#3B6580','#94512F','#FFFFFF','#BCD5E5','#E3A987'),
 'peach':('#F7E1D3','#FCF1EA','#94512F','#3B6580','#FFFFFF','#EDC3AB','#A9CBD8'),
 'sand':('#F3ECDD','#FAF6EC','#7A6233','#46664F','#FFFFFF','#E3D3AC','#A9C7AF')})
def wajah(x,y,s,jenis,k='F'):
    m={'gembira':f'M{x-6*s} {y+4*s}q{6*s} {7*s} {12*s} 0','sedih':f'M{x-5*s} {y+8*s}q{5*s} {-6*s} {10*s} 0','tenang':f'M{x-5*s} {y+6*s}h{10*s}','terkejut':f'M{x} {y+4*s}a{3*s} {3*s} 0 1 0 .1 0'}[jenis]
    return c(x,y,16*s,k)+dot(x-6*s,y-3*s,2*s)+dot(x+6*s,y-3*s,2*s)+p(m)
def kad(x,y,w,h,isi,putar=0): return f'<g transform="rotate({putar} {x+w/2} {y+h/2})">{r(x,y,w,h,"F",7)}{isi}</g>'
FONKEPALA = lambda x,y,s=1: p(f'M{x-20*s} {y+6*s}v{-6*s}a{20*s} {20*s} 0 0 1 {40*s} 0v{6*s}')+r(x-26*s,y+2*s,11*s,20*s,'a',4)+r(x+15*s,y+2*s,11*s,20*s,'a',4)
P = {
'minggu-1': ('sage', tudung(82,64,1.25)+budak(158,82,1.05)+hati(124,34,1.2)+bintang(200,46)+bintang(38,48)),
'dunia-emosi': ('sage', budak(120,92,1.05)+wajah(54,58,1.05,'gembira','a')+wajah(120,34,.95,'tenang','p')+wajah(186,58,1.05,'sedih')+p('M70 76l16 12M170 76l-16 12M120 52v12','t')),
'kad-emosi': ('sage', kad(34,46,54,72,wajah(61,82,1.05,'gembira','a'),-8)+kad(93,38,54,72,wajah(120,74,1.05,'terkejut','p'))+kad(152,46,54,72,wajah(179,82,1.05,'sedih'),8)+p('M70 138h100','t')),
'profil-komunikasi': ('sage', budak(76,84,1.15)+p('M118 30h52a8 8 0 0 1 8 8v22a8 8 0 0 1-8 8h-34l-14 12v-12h-4a8 8 0 0 1-8-8V38a8 8 0 0 1 8-8z','F')+dot(130,49,3)+dot(144,49,3)+dot(158,49,3)+kad(160,86,46,50,p('M173 100h20v14a5 5 0 0 1-5 5h-10a5 5 0 0 1-5-5zM193 103h3a4 4 0 0 1 0 9h-3','a'),6)),
'minggu-2': ('blue', budak(92,86,1.2,False)+p('M66 38a11 11 0 0 1 3-21a16 16 0 0 1 30-4a13 13 0 0 1 24 6a10 10 0 0 1 0 19z','F')+p('M98 40l-6 9h9l-5 9','m')+c(174,72,25,'F')+p('M163 72a11 11 0 0 1 11-11','m')+p('M192 91l18 20')),
'peta-pencetus': ('blue', p('M36 40l56-14l56 14l56-14v94l-56 14l-56-14l-56 14z','F')+p('M92 26v94M148 40v94')+p('M54 112c16-22 34 8 50-14s30-12 42-28','t')+pin(156,56,.95)+c(56,72,7,'p')+c(116,62,6,'p')+c(182,98,8,'p')),
'pengalaman-deria': ('blue', budak(120,80,1.1)+c(48,50,21,'F')+p('M34 50q14-14 28 0q-14 14-28 0z')+c(48,50,4,'a')+c(192,50,21,'F')+p('M185 54c-4-16 17-18 16-5c0 8-8 7-8 14q-5 4-8-1','m')+c(44,112,21,'F')+p('M36 116v-9M42 116v-14M48 116v-14M54 116v-10M36 116q0 9 9 9t9-9','m')+c(196,112,21,'F')+p('M188 122v-18l16-4v18')+c(184,122,4,'a')+c(200,118,4,'a')),
'log-pemerhatian': ('blue', r(48,26,92,112,'F',6)+p('M66 26v112')+p('M41 46h14M41 70h14M41 94h14M41 118h14','m')+p('M80 50h46M80 70h46M80 90h30M80 110h40')+c(172,70,28,'F')+p('M172 54v16l11 7','m')+p('M156 128l40-16l4 10l-40 16l-10-2z','p')),
'minggu-3': ('peach', tudung(98,66,1.35)+budak(148,92,1)+p('M70 128q46 22 92 4')+hati(192,50,1.3)+p('M22 56q8-9 16 0t16 0M22 74q8-9 16 0t16 0','m')),
'kit-tenang': ('peach', FONKEPALA(72,46,1.05)+c(168,50,18,'a')+p('M152 44q16 10 32 0M168 32v36')+c(110,42,7,'p')+c(132,42,7,'p')+c(121,58,17,'p')+dot(115,54)+dot(127,54)+p('M116 61q5 4 10 0')+p('M44 74h152l-12 64H56z','F')+p('M36 74h168')+hati(120,106,1.4)),
'ko-regulasi': ('peach', tudung(74,68,1.2)+budak(166,82,1.05)+p('M112 42q7-8 14 0t14 0M112 58q7-8 14 0t14 0M112 74q7-8 14 0t14 0','m')+p('M104 118q16 10 34-2')+c(120,122,5,'F')),
'aktiviti-regulasi': ('peach', kad(24,46,58,70,p('M34 60h38M42 60v30M64 60v30')+r(38,90,30,7,'a',3),-4)+kad(91,38,58,70,c(112,70,12,'a')+c(130,58,7,'p')+c(131,82,5,'F')+c(108,92,4,'p'))+kad(158,46,58,70,p('M170 100l24-34l8 6l-24 34l-10 4z','p')+p('M170 62q8-8 14 0','m'),4)+tanda(120,130,1.1)),
'minggu-4': ('sand', p('M54 68v72h132V68','F')+p('M38 74L120 18l82 56z','p')+tudung(92,96,.72)+orang(148,98,.68)+rambut(148,98,.68)+budak(120,110,.5)+hati(120,50,1)),
'rutin-harian': ('sand', r(28,44,54,66,'F',7)+r(93,44,54,66,'F',7)+r(158,44,54,66,'F',7)+c(55,76,11,'a')+p('M55 58v-4M55 94v4M37 76h-3M73 76h3M43 64l-3-3M67 64l3-3')+c(120,77,15,'p')+c(120,77,8,'F')+p('M100 66v22M140 66v22')+p('M190 62a17 17 0 1 0 10 26a14 14 0 0 1-10-26z','a')+p('M83 77h9M148 77h9','m')+p('M44 128h152','t')),
'refleksi-ibu-bapa': ('sand', tudung(82,66,1.25)+p('M52 126q16-8 32 0q16-8 32 0v18q-16-8-32 0q-16-8-32 0zM84 126v18','F')+p('M142 58a13 13 0 0 1 4-25a18 18 0 0 1 33-4a15 15 0 0 1 21 14a12 12 0 0 1-3 15z','F')+hati(170,44,.9)+c(134,70,4,'F')+c(126,79,2.6,'F')+p('M160 104h30v18a9 9 0 0 1-9 9h-12a9 9 0 0 1-9-9zM190 108h5a6 6 0 0 1 0 14h-5','p')+p('M169 97q-4-5 0-10M180 97q-4-5 0-10','m')),
'pelan-keluarga': ('sand', r(56,28,96,112,'F',7)+r(86,20,36,16,'p',4)+rumah(104,72,.8)+tanda(76,120,.8)+p('M90 120h44')+orang(182,84,.95)+p('M165 80c0-22 34-22 34 0q-17-8-34 0z','p')),
}
A = {
'sokongan-rakan-sebaya': ('A', tudung(70,78,1.2)+orang(174,78,1.15)+p('M154 74c0-28 40-28 40 0q-20-9-40 0z','p')+p('M98 24h44a8 8 0 0 1 8 8v16a8 8 0 0 1-8 8h-16l-10 10V56h-18a8 8 0 0 1-8-8V32a8 8 0 0 1 8-8z','F')+hati(120,38,.8)),
'kandungan-media-sosial': ('B', r(84,18,72,124,'F',11)+r(94,34,52,56,'p',5)+p('M112 50l20 12l-20 12z','a')+p('M96 104h40M96 116h26','m')+hati(190,52,1.4)+p('M30 46h30a7 7 0 0 1 7 7v14a7 7 0 0 1-7 7H46l-10 9v-9h-6a7 7 0 0 1-7-7V53a7 7 0 0 1 7-7z','F')+p('M34 60h22','m')+hati(200,98,.8)),
'komuniti-ppdk': ('C', orang(52,88,.86)+rambut(52,88,.86)+tudung(190,83,.95)+p('M84 88h72v50H84z','F')+p('M76 78h88v12H76z','p')+p('M108 84h24')+hati(120,114,1.1)+c(120,48,13,'a')+p('M120 41v14','w')+p('M36 138h168')),
'pengasas-laman': ('A', tudung(50,84,1.0)+r(92,30,118,80,'F',7)+r(100,38,102,14,'p',3)+p('M106 66h40M106 78h56M106 90h32','m')+r(168,62,28,36,'a',4)+p('M80 110h142l-10 14H90z','F')+hati(150,22,.75)),
'rehat-kerjaya': ('B', rumah(56,74,1.05)+tudung(130,76,1.05)+budak(188,92,.85)+blok(150,120,16,'a')+blok(168,120,16,'p')+blok(159,104,16,'F')+p('M24 138h192','t')+hati(160,40,1)),
}
if __name__=='__main__':
    for out,D in zip(sys.argv[1:3],(P,A)): L.S.update(D); L.jana(out,list(D),3)
