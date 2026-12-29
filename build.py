"""Writes index.html (English) and id/index.html (Indonesian). Run: python3 build.py"""
import os
TEAMS=[('volt','Volt Jackals','#ffd21f'),('titan','Iron Titans','#6f9dff'),('nebula','Nebula Wraiths','#b98aff'),('magma','Magma Rhinos','#ff7468'),('frost','Frost Sentinels','#9fe3ff'),('toxic','Toxic Vipers','#7dff3a'),('reaper','Grave Reapers','#b7a4d8'),('solar','Solar Paladins','#ff9c3a'),('raven','Storm Ravens','#5ee6ff'),('golem','Rust Golems','#e08a52'),('lynx','Phantom Lynx','#f06aba'),('kraken','Abyss Krakens','#35cdb5')]
T={
'en':dict(url='/',desc='Slamorb, a 3D arena sport from Zalbie Games. Coming soon to Android.',other='<a href="/id/" lang="id" hreflang="id">Bahasa Indonesia</a>',
 h1='Grab the orb. Fly. Slam.',lead='Slamorb is a 3D arena sport with armored fighters. Two teams, one glowing orb and a small, high hole in the rival’s wall.',soon='Coming soon to Android',watch='Watch the trailer',keyalt='Four Slamorb fighters clash over the orb in the arena',
 trailer='Slamorb trailer',
 play='Four ways to turn a match',moves=[('slam','Slam','Fly to the hole and slam the orb in for two points.'),('jet','Jetpack','Hold jump to take off and reach the hole.'),('shot','Shot','Shoot from a distance before the defense closes in.'),('super','Super shot','Fill the Super bar and fire your team’s own shot.')],
 teams='12 teams, each with its own skill',teamsp='Every team has its own fighters, skill and super shot. Which one is yours?',
 arenas='5 arenas that change how you play',ar=[('steel','Steel Cage','The classic arena'),('lunar','Lunar Pit','Low gravity'),('cryo','Cryo Rink','Slippery ice'),('dust','Dust Bowl','Loose sand'),('ember','Ember Forge','Heavy gravity')],
 modes='Play alone or together',ml=[('2v2 Match','Two against two, with friends or computer players.'),('1v1 Duel','You against one rival.'),('3v3 Brawl','Three on each side. Up to 8 people can share one game and take turns.'),('Cup','Beat three rival teams in a row.'),('Training','No clock, no pressure.')],
 together='Friends on the same WiFi join from their own device with a code or a QR code. Matches against the computer work without internet. No ads and no account.',shotalt='A 2v2 match in Slamorb',
 contact='Questions or ideas? Write to us.',priv='Slamorb privacy policy',privurl='/games/slamorb/privacy/'),
'id':dict(url='/id/',desc='Slamorb, olahraga arena 3D dari Zalbie Games. Segera hadir di Android.',other='<a href="/" lang="en" hreflang="en">English</a>',
 h1='Rebut orb. Terbang. Slam.',lead='Slamorb adalah olahraga arena 3D dengan petarung berbaju zirah. Dua tim, satu orb menyala, dan lubang kecil yang tinggi di dinding lawan.',soon='Segera hadir di Android',watch='Tonton trailer',keyalt='Empat petarung Slamorb memperebutkan orb di arena',
 trailer='Trailer Slamorb',
 play='Empat cara membalikkan laga',moves=[('slam','Slam','Terbang ke lubang dan lakukan slam untuk dua poin.'),('jet','Jetpack','Tahan tombol lompat untuk terbang mencapai lubang.'),('shot','Tembakan','Tembak dari jauh sebelum lawan menutup ruang.'),('super','Tembakan super','Isi bar Super, lalu lepaskan tembakan khas tim Anda.')],
 teams='12 tim dengan keahlian sendiri',teamsp='Setiap tim punya petarung, keahlian, dan tembakan super sendiri. Mana tim Anda?',
 arenas='5 arena yang mengubah cara bermain',ar=[('steel','Steel Cage','Arena klasik'),('lunar','Lunar Pit','Gravitasi rendah'),('cryo','Cryo Rink','Lantai es yang licin'),('dust','Dust Bowl','Pasir lepas'),('ember','Ember Forge','Gravitasi berat')],
 modes='Main sendiri atau bersama',ml=[('Laga 2v2','Dua lawan dua, bersama teman atau pemain komputer.'),('Duel 1v1','Anda melawan satu lawan.'),('Tarung 3v3','Tiga orang di tiap tim. Hingga 8 orang bisa ikut satu permainan dan bergantian.'),('Piala','Kalahkan tiga tim lawan berturut-turut.'),('Latihan','Tanpa waktu, tanpa tekanan.')],
 together='Teman di WiFi yang sama bergabung dari perangkat masing-masing dengan kode atau kode QR. Laga melawan komputer dapat dimainkan tanpa internet. Tanpa iklan dan tanpa akun.',shotalt='Laga 2v2 di Slamorb',
 contact='Ada pertanyaan atau ide? Tulis kepada kami.',priv='Kebijakan privasi Slamorb',privurl='/games/slamorb/privacy/#id')}
CSS='''@font-face{font-family:Fredoka;font-weight:700;font-display:swap;src:url(/font/fredoka-700.woff2) format("woff2")}
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth}
body{margin:0;background:#1e2440;color:#fff6e9;font:17px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
img,video{display:block;max-width:100%}
a{color:#ffc145;text-underline-offset:.2em}
:focus-visible{outline:3px solid #ffc145;outline-offset:3px}
h1,h2,h3{font-family:Fredoka,system-ui,sans-serif;font-weight:700;line-height:1.08;margin:0;text-wrap:balance}
h1{font-size:clamp(2.5rem,7vw,4.5rem)}h2{font-size:clamp(1.8rem,4.2vw,2.75rem)}h3{font-size:1.25rem}
p{margin:0;max-width:38rem}
.w{width:100%;max-width:76rem;margin:0 auto;padding-inline:max(1.1rem,4vw)}
section{padding-block:clamp(3rem,7vw,5.5rem)}
header{background:#1e2440}
header .w{display:flex;justify-content:space-between;align-items:center;padding-block:.7rem}
header img{height:3rem;width:auto}header a{color:#fff6e9;padding:.6rem 0}
.hero{position:relative;padding:0 0 clamp(2.5rem,5vw,4rem);background:#0d1122}
.hero>img{width:100%;height:clamp(24rem,76vh,46rem);object-fit:cover;object-position:50% 0;-webkit-mask:linear-gradient(#000 60%,transparent);mask:linear-gradient(#000 60%,transparent)}
.hero .w{position:relative;margin-top:-6rem}
.hero p{margin:1rem 0 1.5rem;font-size:1.15rem}
.row{display:flex;flex-wrap:wrap;gap:.75rem 1.5rem;align-items:center}
.btn{background:#ffc145;color:#1e2440;font-weight:700;text-decoration:none;padding:.8rem 1.4rem;border-radius:2rem}
.tr{background:#0d1122;padding-top:0}.tr video{width:100%;aspect-ratio:16/9;border-radius:1rem;background:#000}
.moves,.teams,.arenas{list-style:none;margin:2rem 0 0;padding:0;display:grid;gap:1.5rem}
.moves{grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr))}
.moves video{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:.75rem;margin-bottom:.9rem}
.moves p{margin-top:.3rem}
.coral{background:#ff6b4a;color:#1e2440}
.teamband{background:#12172c}.teamband h2+p,.modes h2+p{margin-top:.75rem}
.teams{grid-template-columns:repeat(6,1fr);gap:1.1rem}
.teams img{width:100%;height:auto;border-radius:.75rem;border-bottom:5px solid var(--c);margin-bottom:.5rem}
.teams b{color:var(--c);line-height:1.2;display:block}
.arenas{grid-template-columns:repeat(6,1fr);gap:1rem}
.arenas li{grid-column:span 2;position:relative;border-radius:.75rem;overflow:hidden}.arenas li:nth-child(-n+2){grid-column:span 3}
.arenas img{width:100%;height:100%;min-height:12rem;object-fit:cover}
.arenas div{position:absolute;inset:auto 0 0;padding:3rem 1rem .9rem;background:linear-gradient(transparent,#0d1122e6)}
.teal{background:#0b6f64}.modes{display:grid;gap:2.5rem;align-items:center}
.modes img{width:100%;height:auto;border-radius:1rem}
dl{margin:1.5rem 0;display:grid;gap:.8rem}dt{font-family:Fredoka,system-ui,sans-serif;font-weight:700;font-size:1.15rem;color:#ffd98a}dd{margin:0}
footer{background:#12172c;padding-block:3rem}
footer .w{display:flex;flex-wrap:wrap;gap:1.5rem 4rem;align-items:center}footer img{height:5rem;width:auto}footer a{display:inline-block;padding:.45rem 0}
@media(min-width:56rem){.modes{grid-template-columns:1fr 1fr;gap:4rem}}
@media(max-width:56rem){.teams{grid-template-columns:repeat(3,1fr)}}
@media(max-width:36rem){.hero>img{height:26rem}.hero .w{margin-top:-4rem}.teams{grid-template-columns:repeat(2,1fr)}.arenas li,.arenas li:nth-child(-n+2){grid-column:span 6}.arenas img{min-height:0;height:auto}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''
def page(k):
    t=T[k]
    moves=''.join(f'<li><video src="/video/{f}.mp4" poster="/video/{f}.jpg" muted loop playsinline preload="none" aria-hidden="true"></video><h3>{n}</h3><p>{d}</p></li>\n' for f,n,d in t['moves'])
    teams=''.join(f'<li style="--c:{c}"><img src="/img/teams/{f}.jpg" alt="" width="480" height="480" loading="lazy"><b>{n}</b></li>\n' for f,n,c in TEAMS)
    ar=''.join(f'<li><img src="/img/arenas/{f}.webp" alt="" width="640" height="278" loading="lazy"><div><h3>{n}</h3>{d}</div></li>\n' for f,n,d in t['ar'])
    ml=''.join(f'<div><dt>{n}</dt><dd>{d}</dd></div>\n' for n,d in t['ml'])
    return f'''<!DOCTYPE html>
<html lang="{k}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Zalbie</title>
<meta name="description" content="{t['desc']}">
<link rel="icon" href="/img/zalbie.svg">
<link rel="alternate" hreflang="en" href="https://zalbie-id.github.io/">
<link rel="alternate" hreflang="id" href="https://zalbie-id.github.io/id/">
<style>
{CSS}
</style>
</head>
<body>
<header><div class="w"><a href="{t['url']}"><img src="/img/zalbie-logo.svg" alt="Zalbie" width="149" height="52"></a>{t['other']}</div></header>
<main>
<section class="hero">
<img src="/img/slamorb.jpg" alt="{t['keyalt']}" width="2000" height="1125">
<div class="w"><h1>{t['h1']}</h1><p>{t['lead']}</p><div class="row"><a class="btn" href="#trailer">{t['watch']}</a><b>{t['soon']}</b></div></div>
</section>
<section class="tr" id="trailer"><div class="w"><video src="/video/trailer.mp4" poster="/video/trailer.jpg" controls playsinline preload="none" aria-label="{t['trailer']}"></video></div></section>
<section class="coral"><div class="w"><h2>{t['play']}</h2><ul class="moves">
{moves}</ul></div></section>
<section class="teamband"><div class="w"><h2>{t['teams']}</h2><p>{t['teamsp']}</p><ul class="teams">
{teams}</ul></div></section>
<section><div class="w"><h2>{t['arenas']}</h2><ul class="arenas">
{ar}</ul></div></section>
<section class="teal"><div class="w modes"><div><h2>{t['modes']}</h2><dl>
{ml}</dl><p>{t['together']}</p></div><img src="/img/match-{k}.jpg" alt="{t['shotalt']}" width="1280" height="720" loading="lazy"></div></section>
</main>
<footer><div class="w"><img src="/img/zalbie-games-logo.svg" alt="Zalbie Games" width="203" height="80"><div><p>{t['contact']}</p><a href="mailto:zalbiegames@gmail.com">zalbiegames@gmail.com</a></div><a href="{t['privurl']}">{t['priv']}</a></div></footer>
<script>
{{const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
if(!still&&'IntersectionObserver' in window){{const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting)e.target.play().catch(()=>{{}});else e.target.pause()}}),{{threshold:.3}});document.querySelectorAll('.moves video').forEach(v=>io.observe(v))}}}}
</script>
</body>
</html>
'''
here=os.path.dirname(os.path.abspath(__file__))
for k,f in(('en','index.html'),('id','id/index.html')):open(os.path.join(here,f),'w').write(page(k))
