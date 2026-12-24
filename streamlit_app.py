"""Biglietto di Natale interattivo. Avvio: streamlit run streamlit_app.py"""
from pathlib import Path
import base64
import html
import mimetypes
import streamlit as st
from streamlit.components.v1 import html as render_html

# ============================================================
# PERSONALIZZA QUI: messaggio, firma e musica
# ============================================================
TITOLO = "Hai appena ricevuto un regalino!"
DESTINATARIO = "A mamma e papà,"
MESSAGGIO = """Quest'anno è quasi volto al termine, e stanotte ci ritroviamo tutti insieme sotto l'albero di Natale. Quest'anno è stato davvero difficile per voi, e vorrei che oggi più di tutti gli altri giorni, poteste sentire una carezza, un abbraccio caldo e affettuoso che vi restituisca forza e che vi faccia sentire amati. Perché voi lo meritate, anche se a volte pensate che non sia così. Più che un regalo materiale
quest'anno, ho pensato che doveste vivere un'esperienza tranquilla insieme. E così ho pensato a qualcosa che ha reso molto felice me, e che ho trovato molto romantico. Vedete la candelina sopra la letterina? Ecco...
Io vorrei regalarvi un piccolo concerto al lume di candela, in cui violini, violoncelli e viole possano portarvi lontano, nel regno della fantasia, solo voi due. Un piccolo posto felice dove rifugiarvi per un'oretta, in mezzo a tanta frenesia.
Cercate "Candlelight" su Google, e aprite il sito di Fiver. Poi scegliete il concerto che vi piacerebbe di più vedere ed al resto penso tutto io. Ho anche preparato un piccolo pacchetto starter con tutto il necessario per quando andrete (ma è una sorpresa!!)
Tanti auguri di Buon Natale!!!! Anche se sono sempre in giro, nel mio cuore c'è sempre posto per voi, e questo non dovete mai metterlo in dubbio nè dimenticarlo..."""
FIRMA = "Con affetto, il vostro Andy"
MUSICA = "🎅 Happy Xmas (War Is Over) - John Lennon 1971.mp3"
VOLUME = 0.45  # Da 0.0 a 1.0
# ============================================================

st.set_page_config(page_title="Un piccolo regalo di Natale", page_icon="🎄", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""<style>
.stApp, [data-testid="stAppViewContainer"] {background:#080b0c;}
[data-testid="stHeader"], [data-testid="stToolbar"], #MainMenu, footer {visibility:hidden;}
.block-container {max-width:100% !important;padding:0 !important;}
[data-testid="stMainBlockContainer"] {padding:0 !important;}
iframe {display:block;border:0;}
</style>""", unsafe_allow_html=True)


def audio_source():
    path = Path(__file__).resolve().parent / MUSICA
    if not path.is_file():
        mp3_files = sorted(Path(__file__).resolve().parent.glob("*.mp3"))
        path = mp3_files[0] if mp3_files else path
    if not path.is_file():
        return ""
    mime = mimetypes.guess_type(path.name)[0] or "audio/mpeg"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def safe_text(value):
    return html.escape(str(value))


# HTML, CSS e JavaScript sono contenuti in questo unico file Python.
# Le animazioni avvengono nel browser senza rieseguire Streamlit.
PAGE = r'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
* {box-sizing:border-box;}
html,body {margin:0;width:100%;height:100%;background:#000;color:#f9f0d7;}
body {font-family:Georgia,'Times New Roman',serif;}
button {font:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent;}
button:focus-visible {outline:2px solid #e9c577;outline-offset:6px;}
#stage {height:100%;min-height:0;position:relative;overflow:hidden;isolation:isolate;background:#000;}
.scene {position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;}
#first {background:radial-gradient(ellipse at 50% 58%,#253b32 0%,#102722 32%,#0a1a1b 62%,#071012 100%);transition:opacity 1.7s ease,visibility 1.7s;}
#first.fade {opacity:0;visibility:hidden;pointer-events:none;}
#first:after {content:'';position:absolute;bottom:-75px;left:-10%;width:120%;height:155px;border-radius:50%;background:radial-gradient(ellipse,#adbdba25,transparent 70%);pointer-events:none;}
#snow {position:absolute;inset:0;overflow:hidden;pointer-events:none;}
.flake {position:absolute;top:-12px;border-radius:50%;background:#fff;animation:snowfall linear infinite;}
@keyframes snowfall {from {transform:translate(0,-20px);}to {transform:translate(55px,calc(100vh + 30px));}}
.intro {position:relative;z-index:2;margin:0 12px 0;}
.eyebrow {font:11px system-ui,sans-serif;letter-spacing:.35em;text-transform:uppercase;color:#cfb984;margin:0 0 11px;}
h1 {font-weight:normal;font-size:clamp(26px,5.5vw,47px);letter-spacing:.025em;margin:0;color:#f7ecd3;text-shadow:0 0 32px #e1b65844;}
.tree-wrap {position:relative;width:min(315px,77vw);height:min(370px,48vh);min-height:235px;display:flex;align-items:center;justify-content:center;margin:4px 0 -12px;}
.tree {height:100%;width:100%;overflow:visible;filter:drop-shadow(0 13px 15px #0007);}
.star {transform-origin:160px 32px;animation:starshine 3s ease-in-out infinite;}
@keyframes starshine {50% {filter:drop-shadow(0 0 13px #ffe4a0);transform:scale(1.07);}}
.bulb {animation:twinkle 2.8s ease-in-out infinite alternate;}
@keyframes twinkle {from {opacity:.55;}to {opacity:1;filter:drop-shadow(0 0 5px #ffe1a0);}}
#gift {position:relative;z-index:3;display:block;width:126px;height:103px;padding:0;background:transparent;border:none;transition:transform .25s ease;filter:drop-shadow(0 10px 12px #0008);}
#gift:not(:disabled):hover {transform:translateY(-5px) scale(1.055);}
#gift:disabled {cursor:default;}
.gift-box {position:absolute;top:37px;left:8px;width:110px;height:65px;border-radius:3px;background:linear-gradient(125deg,#b53e43,#75252e 76%);border:1px solid #e9ac7455;box-shadow:inset -12px 0 0 #0002;}
.gift-box:before,.lid:before {content:'';position:absolute;left:calc(50% - 10px);top:0;width:20px;height:100%;background:linear-gradient(90deg,#bc8a39,#f2d18a 50%,#b37b32);}
.lid {position:absolute;top:24px;left:2px;width:122px;height:23px;border-radius:3px;background:linear-gradient(135deg,#d05a58,#9b2b35);box-shadow:0 4px 5px #0005;border:1px solid #e9ac7477;transform-origin:12% 90%;transition:transform .85s cubic-bezier(.15,.7,.2,1),opacity .8s;}
.bow {position:absolute;left:51px;top:-13px;width:22px;height:18px;border-radius:45%;background:#e8bc65;}
.bow:before,.bow:after {content:'';position:absolute;top:-9px;width:29px;height:18px;border:6px solid #e8bc65;box-shadow:inset 0 0 4px #a57934;}
.bow:before {right:12px;border-radius:70% 70% 0 70%;transform:rotate(22deg);}
.bow:after {left:12px;border-radius:70% 70% 70% 0;transform:rotate(-22deg);}
#gift.open .lid {transform:translate(-23px,-65px) rotate(-32deg);opacity:0;}
.gift-light {position:absolute;left:13px;top:4px;width:100px;height:55px;opacity:0;background:radial-gradient(ellipse,#fff5c8cc,transparent 65%);filter:blur(7px);transition:opacity .55s;}
#gift.open .gift-light {opacity:1;}
.hint {position:relative;z-index:2;margin:13px 0 0;font:12px system-ui,sans-serif;letter-spacing:.12em;color:#d4c7a6;animation:hint 2.8s ease-in-out infinite;}
@keyframes hint {50% {opacity:.52;}}
#second {background:#000;opacity:0;visibility:hidden;justify-content:flex-start;overflow:auto;padding:28px 18px 52px;transition:opacity .8s ease,visibility .8s;}
#second.show {opacity:1;visibility:visible;}
#second-inner {margin:auto;display:flex;flex-direction:column;align-items:center;width:100%;}
.candle-area {position:relative;width:160px;height:145px;flex-shrink:0;opacity:0;transition:opacity 2s ease;}
#second.lit .candle-area {opacity:1;}
.halo {position:absolute;width:280px;height:240px;left:50%;top:-54px;transform:translateX(-50%);background:radial-gradient(ellipse,#ffb84c29 0%,#d9821b0f 32%,transparent 70%);animation:glow 2.7s ease-in-out infinite alternate;pointer-events:none;}
@keyframes glow {to {opacity:.65;}}
.candle {position:absolute;bottom:7px;left:58px;width:44px;height:73px;border-radius:8px 8px 5px 5px;background:linear-gradient(90deg,#b39b74,#fff0cf 32%,#d6bd91 80%,#a28a62);box-shadow:0 0 24px #e0ad4533;}
.candle:after {content:'';position:absolute;top:0;left:0;right:0;height:10px;border-radius:50%;background:#f9ddb0;box-shadow:inset 0 2px 6px #9f682766;}
.wick {position:absolute;bottom:79px;left:78px;width:3px;height:13px;background:#563526;z-index:1;}
.flame {position:absolute;left:66px;bottom:88px;width:28px;height:43px;border-radius:50% 50% 45% 45% / 65% 70% 30% 35%;background:radial-gradient(ellipse at 50% 76%,#fff 0%,#fff6b8 24%,#ffbc4c 55%,#dc5c16 88%);box-shadow:0 0 15px #ffb13b,0 0 35px #ff9a3155;transform-origin:50% 100%;animation:flicker .23s ease-in-out infinite alternate;z-index:2;}
@keyframes flicker {from {transform:rotate(-3deg) scale(.96,1.02);}to {transform:rotate(4deg) scale(1.04,.94);}}
.letter {position:relative;width:min(560px,100%);margin:14px auto 0;padding:27px clamp(20px,5vw,48px) 25px;color:#473728;text-align:left;background:radial-gradient(ellipse at 50% 45%,#fff5dc,#f1e2c4 78%,#e0cba6);border:1px solid #a48b56;box-shadow:0 0 45px #dca45319,0 14px 40px #0009;opacity:0;transform:translateY(17px) scale(.98);transition:opacity 1.65s ease,transform 1.65s ease;}
.letter:before {content:'';position:absolute;inset:8px;border:1px solid #b2986c6b;pointer-events:none;}
#second.reveal .letter {opacity:1;transform:translateY(0) scale(1);}
.letter .ornament {text-align:center;font-size:15px;letter-spacing:.6em;color:#a87f40;}
.letter h2 {font-size:clamp(25px,5vw,37px);font-weight:normal;text-align:center;color:#774439;margin:9px 0 20px;}
.letter .to {font-style:italic;font-size:clamp(15px,3vw,19px);margin:0 0 10px;}
.letter .message {white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.55;font-size:clamp(15px,3vw,18px);}
.letter .signature {text-align:right;font-size:clamp(15px,3vw,19px);font-style:italic;margin:19px 0 0;color:#774439;}
#replay {background:none;border:0;color:#b29c71;margin:20px 0 0;padding:8px;font:11px system-ui,sans-serif;letter-spacing:.1em;opacity:0;transition:opacity 1s;}
#second.reveal #replay {opacity:1;}
#audio-toggle {position:absolute;top:14px;right:16px;z-index:9;background:#0d1516a8;border:1px solid #b9a17055;color:#e5c992;border-radius:24px;padding:9px 13px;font:12px system-ui,sans-serif;}
[hidden] {display:none!important;}
@media (max-width:420px) {#audio-toggle {top:9px;right:9px;} .letter {padding:23px 21px;} #second {padding-top:22px;} }
@media (prefers-reduced-motion:reduce) {.flake,.star,.bulb,.hint,.flame,.halo {animation:none!important;}}
</style>
</head>
<body>
<main id="stage">
<section id="first" class="scene" aria-label="Il regalo di Natale">
<div id="snow" aria-hidden="true"></div>
<div class="intro"><p class="eyebrow">25 dicembre</p><h1>Un piccolo regalino per te!</h1></div>
<div class="tree-wrap" aria-hidden="true">
<svg class="tree" viewBox="0 0 320 380" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="pine" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#49735a"/><stop offset=".48" stop-color="#24533e"/><stop offset="1" stop-color="#102d28"/></linearGradient>
<linearGradient id="pine2" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#56836a"/><stop offset=".65" stop-color="#2c5844"/><stop offset="1" stop-color="#153a30"/></linearGradient>
<radialGradient id="red" cx="35%" cy="28%"><stop stop-color="#f3a18a"/><stop offset=".35" stop-color="#bf4546"/><stop offset="1" stop-color="#6c202c"/></radialGradient>
<radialGradient id="gold" cx="32%" cy="25%"><stop stop-color="#fff5b9"/><stop offset=".4" stop-color="#d8af5c"/><stop offset="1" stop-color="#90632f"/></radialGradient>
</defs>
<ellipse cx="160" cy="353" rx="115" ry="17" fill="#000" opacity=".21"/>
<rect x="147" y="300" width="26" height="50" rx="3" fill="#654731"/>
<path d="M160 155 Q106 257 30 314 Q83 326 130 315 Q160 335 190 315 Q246 326 290 314 Q214 254 160 155Z" fill="url(#pine)" stroke="#7ba186" stroke-opacity=".2"/>
<path d="M160 104 Q119 197 51 254 Q95 268 135 257 Q160 273 185 257 Q229 268 269 254 Q201 196 160 104Z" fill="url(#pine2)" stroke="#7ba186" stroke-opacity=".23"/>
<path d="M160 56 Q128 139 76 189 Q116 200 140 190 Q160 203 180 190 Q212 202 244 189 Q192 137 160 56Z" fill="url(#pine)" stroke="#7ba186" stroke-opacity=".25"/>
<path d="M160 32 Q144 89 108 129 Q139 136 160 129 Q182 136 212 129 Q176 89 160 32Z" fill="url(#pine2)"/>
<g fill="none" stroke="#e9c579" stroke-width="2.3" opacity=".82" stroke-linecap="round">
<path d="M127 111 Q155 133 193 111"/><path d="M107 163 Q161 200 215 160"/><path d="M80 232 Q160 281 241 229"/><path d="M55 293 Q160 345 265 291"/>
</g>
<g id="ornaments"></g><g id="lights"></g>
<path class="star" d="M160 6 L168 23 L187 25 L173 38 L176 57 L160 48 L144 57 L147 38 L133 25 L152 23Z" fill="#f4d38b" stroke="#fff0bf" stroke-width="1.3"/>
</svg>
</div>
<button id="gift" aria-label="Apri il regalo"><span class="gift-light"></span><span class="gift-box"></span><span class="lid"><span class="bow"></span></span></button>
<p class="hint">Tocca il pacchetto per aprirlo</p>
</section>
<section id="second" class="scene" aria-label="Il tuo messaggio" aria-hidden="true" inert>
<div id="second-inner">
<div class="candle-area" aria-hidden="true"><div class="halo"></div><div class="candle"></div><div class="wick"></div><div class="flame"></div></div>
<article class="letter" aria-hidden="true" id="letter" tabindex="-1"><div class="ornament">✧ ❦ ✧</div><h2>__TITOLO__</h2><p class="to">__DESTINATARIO__</p><div class="message">__MESSAGGIO__</div><p class="signature">__FIRMA__</p></article>
<button id="replay" hidden>↶ &nbsp; Rivedi il regalo</button>
</div>
</section>
<button id="audio-toggle" hidden aria-label="Attiva musica" aria-pressed="false">♫ &nbsp; Musica</button>
<audio id="music" loop preload="none" __AUDIO_ATTRIBUTE__></audio>
</main>
<script>
const first = document.getElementById('first');
const second = document.getElementById('second');
const gift = document.getElementById('gift');
const replay = document.getElementById('replay');
const letter = document.getElementById('letter');
const music = document.getElementById('music');
const audioToggle = document.getElementById('audio-toggle');
let audioOptOut = false;
let timers = [];
let opened = false;
const later = (fn, delay) => timers.push(setTimeout(fn,delay));
const ns = 'http://www.w3.org/2000/svg';
function circle(parent, x,y,r,fill,cls,delay) {
 const el = document.createElementNS(ns,'circle');
 for (const [k,v] of Object.entries({cx:x,cy:y,r,fill})) el.setAttribute(k,v);
 if (cls) {el.setAttribute('class',cls);el.style.animationDelay=delay+'s';}
 document.getElementById(parent).appendChild(el);
}
[[143,104,7,'red'],[180,125,7,'gold'],[113,170,8,'red'],[161,155,8,'gold'],[206,182,8,'red'],[94,237,8,'gold'],[145,220,9,'red'],[187,245,8,'gold'],[232,242,8,'red'],[77,303,8,'red'],[125,285,8,'gold'],[163,311,9,'red'],[205,284,8,'gold'],[251,304,8,'gold']].forEach(([x,y,r,c])=>circle('ornaments',x,y,r,`url(#${c})`));
[[132,119],[154,134],[185,117],[115,173],[141,183],[170,188],[198,175],[91,239],[119,251],[151,259],[179,259],[211,248],[235,236],[69,302],[99,316],[133,322],[161,324],[193,322],[224,314],[249,302]].forEach(([x,y],i)=>circle('lights',x,y,2.7,'#ffecb3','bulb',i*.19));
for(let i=0;i<42;i++){
 const flake=document.createElement('span');flake.className='flake';
 const size=1+Math.random()*3;
 Object.assign(flake.style,{left:Math.random()*100+'%',width:size+'px',height:size+'px',opacity:.18+Math.random()*.55,animationDuration:8+Math.random()*13+'s',animationDelay:-Math.random()*22+'s'});
 document.getElementById('snow').appendChild(flake);
}
const hasAudio=music.hasAttribute('src');
if(hasAudio){
 audioToggle.hidden=false;music.volume=__VOLUME__;
 const updateAudio=()=>{audioToggle.textContent=music.paused?'♫  Musica':'Ⅱ  Pausa';audioToggle.setAttribute('aria-pressed',String(!music.paused));audioToggle.setAttribute('aria-label',music.paused?'Attiva musica':'Metti in pausa la musica');};
 music.addEventListener('play',updateAudio);music.addEventListener('pause',updateAudio);
 audioToggle.addEventListener('click',()=>{
  if(music.paused){audioOptOut=false;music.play().catch(()=>{audioToggle.textContent='♫  Riprova';});}
  else{audioOptOut=true;music.pause();}
 });
}
function openGift(){
 if(opened)return;opened=true;
 // play() deve avvenire direttamente durante il clic, non dopo un timer.
 if(hasAudio&&!audioOptOut&&music.paused)music.play().catch(()=>{});
 gift.disabled=true;gift.classList.add('open');
 later(()=>{first.classList.add('fade');first.setAttribute('aria-hidden','true');first.inert=true;},750);
 later(()=>{second.classList.add('show');second.setAttribute('aria-hidden','false');second.inert=false;},2650);
 later(()=>second.classList.add('lit'),3100);
 later(()=>{second.classList.add('reveal');letter.setAttribute('aria-hidden','false');replay.hidden=false;},4900);
}
gift.addEventListener('click',openGift);
replay.addEventListener('click',()=>{
 timers.forEach(clearTimeout);timers=[];opened=false;
 second.classList.remove('show','lit','reveal');second.setAttribute('aria-hidden','true');second.inert=true;letter.setAttribute('aria-hidden','true');replay.hidden=true;second.scrollTop=0;
 gift.classList.remove('open');gift.disabled=false;first.classList.remove('fade');first.setAttribute('aria-hidden','false');first.inert=false;gift.focus({preventScroll:true});
});

// ==================================================
// FUOCHI D'ARTIFICIO
// ==================================================

(() => {
    const pulsante = document.createElement('button');
    pulsante.textContent = "✦ Accendi i fuochi d'artificio ✦";

    Object.assign(pulsante.style, {
        display: 'block',
        margin: '25px auto 5px',
        padding: '12px 20px',
        background: '#714733',
        color: '#fff1cf',
        border: '1px solid #aa844b',
        borderRadius: '5px',
        fontFamily: 'Georgia, serif',
        fontSize: '15px',
        cursor: 'pointer'
    });

    document.getElementById('letter').appendChild(pulsante);

    const canvas = document.createElement('canvas');

    Object.assign(canvas.style, {
        position: 'absolute',
        inset: '0',
        width: '100%',
        height: '100%',
        pointerEvents: 'none',
        zIndex: '8'
    });

    document.getElementById('stage').appendChild(canvas);

    const ctx = canvas.getContext('2d');

    function ridimensiona() {
        canvas.width = canvas.clientWidth;
        canvas.height = canvas.clientHeight;
    }

    ridimensiona();
    window.addEventListener('resize', ridimensiona);

    let particelle = [];
    let animazione = false;
    let timerFuochi = [];

    const colori = [
        '#FFD700',
        '#FF4444',
        '#66CCFF',
        '#FF66CC',
        '#66FF99',
        '#FFFFFF',
        '#BB88FF'
    ];

    function esplosione() {
        const x = canvas.width * (0.1 + Math.random() * 0.8);
        const y = canvas.height * (0.1 + Math.random() * 0.45);
        const colore = colori[Math.floor(Math.random() * colori.length)];

        for (let i = 0; i < 90; i++) {
            const angolo = Math.random() * Math.PI * 2;
            const velocita = 1 + Math.random() * 5;

            particelle.push({
                x: x,
                y: y,
                vx: Math.cos(angolo) * velocita,
                vy: Math.sin(angolo) * velocita,
                colore: colore,
                vita: 1,
                decadimento: 0.008 + Math.random() * 0.012
            });
        }

        if (particelle.length > 2400) {
            particelle = particelle.slice(-2400);
        }

        if (!animazione) {
            animazione = true;
            disegna();
        }
    }

    function disegna() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        particelle.forEach(p => {
            p.x += p.vx;
            p.y += p.vy;
            p.vy += 0.035;
            p.vx *= 0.985;
            p.vy *= 0.985;
            p.vita -= p.decadimento;

            ctx.globalAlpha = Math.max(0, p.vita);
            ctx.fillStyle = p.colore;
            ctx.shadowColor = p.colore;
            ctx.shadowBlur = 7;

            ctx.beginPath();
            ctx.arc(p.x, p.y, 1.8, 0, Math.PI * 2);
            ctx.fill();
        });

        particelle = particelle.filter(p => p.vita > 0);

        ctx.globalAlpha = 1;
        ctx.shadowBlur = 0;

        if (particelle.length > 0) {
            requestAnimationFrame(disegna);
        } else {
            animazione = false;
            ctx.clearRect(0, 0, canvas.width, canvas.height);
        }
    }

    pulsante.addEventListener('click', () => {
        const numero = 5 + Math.floor(Math.random() * 4);

        for (let i = 0; i < numero; i++) {
            const timer = setTimeout(() => {
                timerFuochi = timerFuochi.filter(t => t !== timer);
                esplosione();
            }, i * 350);

            timerFuochi.push(timer);
        }
    });

    document.getElementById('replay').addEventListener('click', () => {
        timerFuochi.forEach(clearTimeout);
        timerFuochi = [];
        particelle = [];
        ctx.clearRect(0, 0, canvas.width, canvas.height);
    });
})();

</script>
</body></html>'''

source = audio_source()
# Si sostituiscono i segnaposto senza interpretare il testo come codice HTML.
import re
values = {
    "TITOLO": safe_text(TITOLO), "DESTINATARIO": safe_text(DESTINATARIO),
    "MESSAGGIO": safe_text(MESSAGGIO), "FIRMA": safe_text(FIRMA),
    "AUDIO_ATTRIBUTE": f'src="{html.escape(source, quote=True)}"' if source else "",
    "VOLUME": str(max(0.0, min(1.0, float(VOLUME)))),
}
page = re.sub(r"__(TITOLO|DESTINATARIO|MESSAGGIO|FIRMA|AUDIO_ATTRIBUTE|VOLUME)__", lambda m: values[m.group(1)], PAGE)

# components.html riceve direttamente il contenuto HTML, mentre st.iframe
# è riservato a URL o file esterni.
render_html(page, height=740, scrolling=False)
