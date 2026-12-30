"""Lakaran kecil untuk senarai Artikel dan Panduan (tanpa teks, jadi sama untuk BM dan EN).
Guna: python3 lakaran-senarai.py <folder-keluar> [slug ...]
Tambah satu entri dalam S untuk setiap artikel/panduan baharu. Kanvas 240x160.
Perlu: Playwright (node) dan Pillow. Hasil: <slug>.webp 480x320."""
import sys, os, subprocess, json, tempfile
from PIL import Image

# b = garisan utama, m = garisan aksen, F = isian putih, p = isian lembut
def c(x,y,r,k='b'): return f'<circle class="{k}" cx="{x}" cy="{y}" r="{r}"/>'
def p(d,k='b'): return f'<path class="{k}" d="{d}"/>'
def r(x,y,w,h,k='b',q=5): return f'<rect class="{k}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}"/>'
def dot(x,y,s=2.4): return f'<circle class="d" cx="{x}" cy="{y}" r="{s}"/>'
def muka(x,y,s=1,senyum=True):
    m = f'M{x-5*s} {y+5*s}q{5*s} {5*s} {10*s} 0' if senyum else f'M{x-4*s} {y+7*s}q{4*s} {-4*s} {8*s} 0'
    return dot(x-6*s,y-2*s,2*s)+dot(x+6*s,y-2*s,2*s)+p(m)
def orang(x,y,s=1,senyum=True,badan='F'):
    return p(f'M{x-24*s} {y+58*s}v{-12*s}a{24*s} {24*s} 0 0 1 {48*s} 0v{12*s}z',badan)+c(x,y,18*s,'F')+muka(x,y,s,senyum)
def tudung(x,y,s=1):
    return (p(f'M{x-28*s} {y+58*s}v{-10*s}q{4*s} {-20*s} {28*s} {-20*s}t{28*s} {20*s}v{10*s}z','F')
      +p(f'M{x} {y-24*s}c{-22*s} 0 {-27*s} {18*s} {-25*s} {36*s}q{2*s} {18*s} {25*s} {20*s}q{23*s} {-2*s} {25*s} {-20*s}c{2*s} {-18*s} {-3*s} {-36*s} {-25*s} {-36*s}z','p')
      +c(x,y,16*s,'F')+muka(x,y,s))
def rambut(x,y,s=1): return p(f'M{x-18*s} {y-2*s}c0 {-24*s} {36*s} {-24*s} {36*s} 0q{-14*s} {-2*s} {-20*s} {-10*s}q{-6*s} {8*s} {-16*s} {10*s}z','p')
def budak(x,y,s=1,senyum=True): return orang(x,y,s,senyum)+rambut(x,y,s)
def hati(x,y,s=1,k='a'): return p(f'M{x} {y+9*s}c{-16*s} {-10*s} {-10*s} {-22*s} 0 {-13*s}c{10*s} {-9*s} {16*s} {3*s} 0 {13*s}z',k)
def pin(x,y,s=1): return p(f'M{x} {y+20*s}c{-20*s} {-22*s} {-14*s} {-38*s} 0 {-38*s}s{20*s} {16*s} 0 {38*s}z','a')+c(x,y-4*s,5*s,'F')
def rumah(x,y,s=1): return p(f'M{x-26*s} {y}v{36*s}h{52*s}v{-36*s}','F')+p(f'M{x-34*s} {y+4*s}L{x} {y-26*s}L{x+34*s} {y+4*s}z','p')+r(x-7*s,y+14*s,14*s,22*s,'b',2)
def tanda(x,y,s=1): return p(f'M{x-7*s} {y}l{5*s} {6*s}l{10*s} {-13*s}','m')
def bintang(x,y,s=5): return p(f'M{x} {y-s}v{2*s}M{x-s} {y}h{2*s}','m')
def blok(x,y,s=20,k='F'): return r(x,y,s,s,k,3)

S = {
# --- artikel ---
'latihan-tandas-anak-autisme': ('A',
  budak(56,66,1.1)+p('M18 134h204')
  +r(180,62,28,40,'F',4)+p('M186 72h8','m')+p('M132 98h70q0 16-22 20l4 16h-34l3-16q-19-4-21-20z','F')+r(128,90,54,9,'a',4)
  +r(100,26,62,38,'F',5)+tanda(116,40,.7)+p('M126 40h24')+tanda(116,54,.7)+p('M126 54h24')
  +hati(104,92,.9)+bintang(192,38)+bintang(28,36,4)),
'autisme-mendalam-profound-autism-kajian': ('B',
  budak(66,66,1.1)+p('M18 134h204')
  +p('M112 40h40a8 8 0 0 1 8 8v18a8 8 0 0 1-8 8h-28l-12 10v-10a8 8 0 0 1-8-8v-18a8 8 0 0 1 8-8z','F')+p('M118 57q5-10 10 0t10 0t10 0','m')
  +r(164,54,50,68,'F',6)+r(178,48,22,12,'a',4)+tanda(177,78,.7)+p('M188 78h16')+tanda(177,96,.7)+p('M188 96h16')+hati(136,108,1)+bintang(196,32)+bintang(30,38,4)),
'sokongan-visual-jadual-visual-anak-autisme': ('C',
  budak(58,66,1.1)+p('M18 134h204')
  +r(100,46,48,62,'F',6)+p('M110 86v-14h12l4 8q12 1 12 8v2h-28z','a')
  +r(172,46,48,62,'F',6)+p('M178 88v-10l6-2l4-9h16l4 9l6 2v10z','p')+c(186,89,4,'F')+c(206,89,4,'F')
  +p('M152 77h15M162 71l6 6l-6 6','m')+tanda(122,122,.8)+bintang(196,30)+bintang(98,28,4)),
'anak-autisme-memilih-makanan-kajian': ('A',
  budak(74,58,1.15)+p('M18 134h204')
  +p('M124 116h74q-4 18-22 18h-30q-18 0-22-18z','F')+p('M136 116q0-18 14-18t14 18z','p')+p('M164 116q2-14 12-14t12 14z','a')
  +p('M150 98q0-8 7-10','m')+p('M210 92v42M205 92v10q0 5 5 5t5-5v-10')
  +p('M136 70q-5-7 0-13t0-13M162 74q-5-7 0-13t0-13','m')+bintang(192,50)+bintang(30,40,4)),
'bunga-api-tahun-baharu-anak-autisme': ('D',
  budak(120,76,1.1)+p('M98 72a22 24 0 0 1 44 0')+r(91,68,11,20,'a',5)+r(138,68,11,20,'a',5)
  +p('M44 50v-16M44 62v16M38 56h-16M50 56h16M40 52l-10-10M48 52l10-10M40 60l-10 10M48 60l10 10','m')
  +p('M196 46v-14M196 58v14M190 52h-14M202 52h14M192 48l-9-9M200 48l9-9M192 56l-9 9M200 56l9 9','m')
  +p('M44 90v36M196 84v42')+bintang(82,28,4)+bintang(158,26,4)),
'terapi-carakerja-anak-autisme': ('C',
  budak(66,70,1.15)+p('M22 134h196M42 134v14M198 134v14')
  +r(112,92,42,42,'F',5)+c(133,113,9,'p')+blok(162,112,22,'a')+blok(188,112,22)+blok(175,89,22,'p')
  +p('M94 112q8 4 16 0','m')+hati(150,48,1.1)+bintang(196,54)+bintang(112,34,4)),
'disleksia-ppki-kenyataan-kpm-2026': ('B',
  budak(120,58,1.15)+p('M120 106q-28-14-64-7v40q36-7 64 7q28-14 64-7v-40q-36-7-64 7z','F')+p('M120 106v40')
  +p('M74 110v18M74 119a5 5 0 1 1 0 9M106 114v18M106 123a5 5 0 1 0 0 9M136 116q18-6 36-6M136 128q18-6 36-6','m')
  +p('M46 40v26M46 53a7 7 0 1 1 0 13M200 40v26M200 53a7 7 0 1 0 0 13')+bintang(74,34,4)+bintang(170,34,4)),
'anak-perempuan-autisme-lewat-dikesan-kajian': ('A',
  c(66,62,12,'p')+c(134,62,12,'p')+orang(100,72,1.35)+p('M75 68c0-36 50-36 50 0q-14-4-25-15q-11 11-25 15z','p')
  +c(174,82,27,'F')+p('M163 82a12 12 0 0 1 12-12','m')+p('M193 102l20 22','m')),
'stimming-anak-autisme': ('B',
  p('M92 92Q62 88 56 58M148 92Q178 88 184 58')+budak(120,64,1.25)
  +c(55,50,8,'F')+c(185,50,8,'F')
  +p('M36 38q-7 12 0 25M24 34q-10 16 0 33M204 38q7 12 0 25M216 34q10 16 0 33','m')),
'anak-autisme-merayau-panduan-keselamatan': ('C',
  rumah(58,72,1.05)+p('M78 118c30 24 50-4 70 4s30-14 34-34','t')+pin(186,56,1.25)+bintang(134,46)+bintang(218,104,4)),
'membaca-buku-bersama-anak-autisme-kajian': ('A',
  tudung(88,54,1.1)+budak(152,66,.95)
  +p('M120 104q-28-16-66-8v42q38-8 66 8q28-16 66-8v-42q-38-8-66 8z','F')+p('M120 104v42')+p('M68 110q18-3 38 5M68 122q18-3 38 5M172 110q-18-3-38 5M172 122q-18-3-38 5','m')),
'ekolalia-anak-mengulang-kata-kata': ('B',
  budak(64,86,1.15)+p('M104 34h50a9 9 0 0 1 9 9v20a9 9 0 0 1-9 9h-36l-14 12v-12a9 9 0 0 1-9-9v-20a9 9 0 0 1 9-9z','F')+p('M108 54q6-10 12 0t12 0t12 0','m')
  +p('M166 88h42a8 8 0 0 1 8 8v16a8 8 0 0 1-8 8h-30l-12 11v-11a8 8 0 0 1-8-8v-16a8 8 0 0 1 8-8z','F')+p('M172 104q5-8 10 0t10 0t10 0','m')),
'terbang-bersama-anak-autisme-klia': ('C',
  p('M20 128q46 4 78-26','t')
  +p('M104 96l84-46q16-8 22 0t-8 18l-84 40q-18 6-26-2l-14-22l12-4z','F')+p('M150 71l-34-28l14-6l48 22M160 84l4 40l14-8l12-46','p')+dot(186,62)+dot(174,68)
  +p('M30 62a11 11 0 0 1 4-21a16 16 0 0 1 30-2a12 12 0 0 1 6 23z','F')),
'anak-autisme-sukar-tidur-kajian': ('D',
  p('M190 22a24 24 0 1 0 20 36a20 20 0 0 1-20-36z','a')+bintang(146,34)+bintang(112,22,4)+bintang(222,84,4)
  +p('M28 60v82M28 126h184M212 142v-34')+r(36,84,46,24,'F',8)+c(68,82,16,'F')+p('M59 82q3 3 6 0M71 82q3 3 6 0')+p('M52 80c0-22 32-22 32-2q-12 0-18-8q-6 8-14 10z','p')
  +p('M82 126v-22q34-18 66-10t64 8v24z','p')+p('M104 58h10l-10 12h10M124 40h8l-8 10h8','m')),
'pusat-intervensi-awal-autisme-2026': ('A',
  r(66,64,108,72,'F',3)+p('M56 66L120 28l64 38z','p')+hati(120,54,.9)+r(108,102,24,34,'b',2)+r(78,80,18,16,'m',2)+r(144,80,18,16,'m',2)
  +p('M26 136h188')+p('M42 136v-18M198 136v-18')+c(42,106,13,'p')+c(198,106,13,'p')),
'lawatan-klinik-gigi-anak-autisme': ('B',
  p('M66 44q18-14 36-3q18-11 36 3q14 18 2 44q-6 14-9 38q-3 14-12 0l-8-26q-9-10-18 0l-8 26q-9 14-12 0q-3-24-9-38q-12-26 2-44z','F')+dot(92,72,3)+dot(114,72,3)+p('M94 84q9 8 18 0')
  +p('M176 134l16-72','m')+p('M184 62l5-24l18 4l-5 24z','F')+p('M190 38l-3 22M196 40l-4 22M202 41l-4 22')+bintang(158,38)+bintang(50,34,4)),
'apa-itu-rpi-rancangan-pendidikan-individu': ('C',
  r(62,30,86,112,'F',7)+r(88,22,34,16,'p',4)+tanda(80,64)+p('M98 64h36')+tanda(80,90)+p('M98 90h36')+tanda(80,116)+p('M98 116h26')
  +p('M168 116l28-68l16 7l-28 68l-18 12z','p')+p('M168 116l16 7')+p('M190 62l16 7')),
'akomodasi-kelas-adhd-kajian-2026': ('A',
  c(78,70,40,'F')+p('M78 44v26l18 12','m')+p('M78 34v4M78 102v4M42 70h4M110 70h4')+p('M50 32l-10 10M106 32l10 10')
  +p('M132 62h66v76h-66z','F')+p('M144 80h42M144 94h42M144 108h26')+tanda(182,122)+p('M22 142h196')),
'berita-oku-disember-2026': ('B',
  r(46,34,104,104,'F',5)+p('M58 52h80','m')+r(58,66,36,30,'p',3)+p('M104 70h34M104 82h34M104 94h34M58 110h80M58 122h58')
  +p('M168 86l34-20v52l-34-18z','p')+r(156,84,14,18,'F',3)+p('M164 102l4 20h10l-4-18')+p('M212 78q7 14 0 28M222 70q11 22 0 44','m')),
'adik-beradik-anak-autisme': ('C',
  budak(84,68,1.25)+orang(158,78,1.05)+c(140,62,6,'p')+c(176,62,6,'p')+p('M139 76c0-26 38-26 38 0q-10-3-19-12q-9 9-19 12z','p')+hati(122,36,1.2)),
'perbezaan-deria-autisme': ('A',
  budak(120,74,1.45)+p('M91 74c-4-52 62-52 58 0','m')+r(82,66,15,28,'a',6)+r(143,66,15,28,'a',6)
  +p('M62 62q-9 16 0 34M46 54q-14 25 0 50M178 62q9 16 0 34M194 54q14 25 0 50','m')),
'intervensi-melalui-ibu-bapa-autisme': ('B',
  tudung(72,58,1.15)+budak(172,70,1)+p('M24 126h192M40 126v18M200 126v18')
  +blok(100,104,22,'a')+blok(124,104,22)+blok(112,81,22,'p')),
'kelas-khas-autisme-2027': ('C',
  r(50,24,140,66,'F',4)+p('M66 44h50M66 58h34','m')+c(156,54,14,'p')+p('M156 46v9l6 4')
  +p('M44 118h42M50 118v24M80 118v24M99 118h42M105 118v24M135 118v24M154 118h42M160 118v24M190 118v24')+r(56,106,18,12,'p',2)+r(111,106,18,12,'a',2)+r(166,106,18,12,'p',2)),
'cuti-sekolah-akhir-tahun-anak-autisme': ('A',
  r(40,46,96,90,'F',7)+p('M40 70h96')+p('M62 36v18M114 36v18','m')+''.join(dot(x,y,3) for y in (86,102,118) for x in (60,78,96,114))+c(96,102,10,'m')
  +c(182,66,18,'a')+p('M182 34v-8M182 98v8M150 66h-6M214 66h6M160 44l-5-5M204 44l5-5M204 88l5 5')+p('M152 136q30-26 62 0','p')),
'meltdown-atau-tantrum': ('D',
  budak(120,92,1.2,False)+p('M84 52a14 14 0 0 1 4-27a20 20 0 0 1 36-8a18 18 0 0 1 32 10a13 13 0 0 1 2 25z','F')+p('M104 38q8-12 18-4t-4 12t12 0t10-10','m')
  +p('M62 78l-16-6M58 98H40M178 78l16-6M182 98h18','m')),
'belanjawan-2027-oku-autisme': ('B',
  p('M52 62h112a8 8 0 0 1 8 8v58a8 8 0 0 1-8 8H52a8 8 0 0 1-8-8V54a8 8 0 0 1 8-8h96v16','F')+r(140,86,42,26,'p',7)+dot(154,99,3.5)
  +c(92,34,13,'a')+c(122,28,13,'F')+p('M122 22v12','m')+p('M204 122V58M192 72l12-16l12 16','m')),
'konsensus-adhd-2026': ('C',
  c(120,84,44,'F')+p('M76 84h88M120 40v88M120 40c-30 24-30 64 0 88M120 40c30 24 30 64 0 88')
  +c(46,58,12,'p')+p('M26 92v-4a20 18 0 0 1 40 0v4z','p')+c(194,58,12,'p')+p('M174 92v-4a20 18 0 0 1 40 0v4z','p')
  +c(160,122,17,'a')+p('M152 122l6 7l11-13','w')),
# --- panduan ---
'apa-itu-autisme': ('A',
  p('M120 66C94 24 44 30 44 66s50 42 76 0s76-36 76 0s-50 42-76 0z','a2')
  +p('M44 128h152')+c(58,128,7,'F')+c(94,128,7,'p')+c(140,128,7,'a')+c(182,128,7,'F')),
'ciri-ciri-autisme-kkm': ('B',
  budak(62,62,1.15)+p('M20 130h200')+blok(92,108,20,'a')+blok(118,108,20)+blok(144,108,20,'p')+blok(170,108,20)
  +c(166,56,24,'F')+p('M155 56a11 11 0 0 1 11-11','m')+p('M184 74l16 16','m')),
'apa-itu-adhd': ('C',
  p('M84 140v-24q-26-18-22-50c4-54 98-56 100-2l12 26q2 6-6 7l-6 1v14q0 10-12 9l-14-1v20z','F')
  +p('M94 78q-10-14 6-22q6-14 22-8q16-4 18 10q10 12-4 20q-4 12-20 6q-16 6-22-6z','p')+p('M106 66q8-8 14 2t14-4','m')
  +p('M188 44l14-10M194 62h18M176 28l6-14','m')),
'ciri-ciri-adhd': ('A',
  c(134,40,17,'F')+muka(136,40,.9)+p('M117 38c0-24 34-24 34-2q-12-1-18-8q-6 8-16 10z','p')
  +p('M126 60q14 2 14 10l-6 32h-24l4-30q2-12 12-12z','p')+p('M138 72l24 12l16-12M116 72l-22 6l-8 18')+p('M130 102l22 14l-4 24M114 102l-10 22l-26 4')
  +p('M34 58h34M24 80h36M40 104h22','m')+p('M60 146h140')),
'diagnosis': ('B',
  r(48,30,84,108,'F',7)+r(73,22,34,16,'p',4)+c(90,66,13,'p')+p('M68 96h44M68 110h44M68 124h28')
  +p('M152 34v24a20 20 0 0 0 40 0V34M172 78v18a20 20 0 0 0 40 0v-4','m')+p('M146 34h12M186 34h12')+c(212,82,9,'a')),
'kelebihan-kad-oku': ('C',
  r(44,42,152,92,'F',10)+p('M44 64h152','m')+c(82,88,11,'p')+p('M62 120a20 16 0 0 1 40 0z','p')+p('M118 84h60M118 98h60M118 112h36')+hati(176,118,.9)),
'pecs': ('A',
  '<g transform="rotate(-8 66 78)">'+r(38,44,56,70,'F',6)+p('M66 66c-20-8-22 26 0 30c22-4 20-38 0-30z','a')+p('M66 66q0-8 7-11')+'</g>'
  +r(98,38,56,70,'F',6)+p('M112 62h24v20a6 6 0 0 1-6 6h-12a6 6 0 0 1-6-6z','p')+p('M136 66h5a6 6 0 0 1 0 14h-5')+p('M120 54q-3-4 0-8M128 54q-3-4 0-8','m')
  +'<g transform="rotate(8 186 78)">'+r(158,44,56,70,'F',6)+c(186,78,15,'p')+p('M171 78h30M186 63v30')+'</g>'
  +p('M60 138h132','t')),
'kolaborasi-ibu-bapa-sekolah': ('B',
  rumah(58,76,1.05)+r(148,72,62,42,'F',2)+p('M142 74l37-22l37 22z','p')+p('M179 52V30l16 6l-16 6','m')+r(172,92,14,22,'b',2)+r(154,82,11,10,'m',1)+r(193,82,11,10,'m',1)
  +p('M100 84q18-10 34 0M128 78l7 6l-8 5M134 102q-18 10-34 0M106 108l-7-6l8-5','m')+p('M22 116h196')+hati(117,54,1)),
'pembelajaran-di-rumah': ('C',
  budak(72,76,1.12)+r(128,26,84,112,'F',7)+c(148,48,9,'a')+p('M168 48h32')+p('M140 76h16v8h-16zM148 76v-7','p')+p('M168 78h32')+p('M141 104q7-6 14 0v10h-14z','p')+p('M168 108h22')
  +tanda(203,34,.8)+p('M98 108q16 2 24-10','m')+p('M24 142h196')),
'kesejahteraan-ibu-bapa': ('A',
  tudung(92,68,1.35)+p('M146 98h38v22a11 11 0 0 1-11 11h-16a11 11 0 0 1-11-11zM184 104h6a8 8 0 0 1 0 16h-6','a')+p('M158 88q-6-7 0-14M172 88q-6-7 0-14','m')+hati(188,46,1.1)
  +bintang(44,46)+p('M36 146h172')),
}
# latar: (latar, bulatan, garisan, aksen, isian, isian lembut, isian aksen)
T = {'A':('#F4E9E7','#FBF6F4','#7A244F','#B02E6E','#FFFFFF','#E6C6CF','#B02E6E'),
     'B':('#E9D3D6','#F4E9E7','#7A244F','#B02E6E','#FFFFFF','#D9A9B8','#B02E6E'),
     'C':('#F1E6DA','#FAF4EC','#7A244F','#B02E6E','#FFFFFF','#E3C3C6','#B02E6E'),
     'D':('#7A244F','#8A3560','#F8F5F0','#F0B9CF','#96476E','#A85C82','#F0B9CF')}
def svg(slug):
    t,isi=S[slug]; g,o,b,m,F,P,a=T[t]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="240" height="160" viewBox="0 0 240 160"><style>
path,circle,rect{{fill:none;stroke:{b};stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round}}
.m{{stroke:{m}}} .F{{fill:{F}}} .p{{fill:{P}}} .a{{fill:{a};stroke:{b}}} .a2{{stroke:{m};stroke-width:9}} .d{{fill:{b};stroke:none}} .w{{stroke:#fff}} .t{{stroke:{m};stroke-dasharray:1 9;stroke-width:4}}
.bg{{stroke:none;fill:{g}}} .o{{stroke:none;fill:{o}}}</style>
<filter id="w" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="3"/></filter>
<rect class="bg" width="240" height="160"/><ellipse class="o" cx="120" cy="86" rx="104" ry="66"/><g filter="url(#w)">{isi}</g></svg>'''
def jana(out, slugs, skala=2):
    os.makedirs(out,exist_ok=True)
    d=tempfile.mkdtemp(); json.dump({s:svg(s) for s in slugs},open(d+'/s.json','w'))
    open(d+'/r.js','w').write('''const {chromium}=require('playwright');const s=require('./s.json');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:240,height:160},deviceScaleFactor:SKALA});
for(const k in s){await p.setContent('<body style="margin:0">'+s[k].replace('<svg','<svg style="display:block"'));await p.screenshot({path:__dirname+'/'+k+'.png'})}await b.close()})()'''.replace('SKALA',str(skala)))
    subprocess.run(['node',d+'/r.js'],check=True)
    for s in slugs: Image.open(f'{d}/{s}.png').convert('RGB').save(f'{out}/{s}.webp',quality=86,method=6)
if __name__=='__main__':
    jana(sys.argv[1], sys.argv[2:] or list(S))
