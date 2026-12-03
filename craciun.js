/*!
 * Decor de sărbători pentru DML — fulgi care cad, brăduț mic, instalație cu beculețe.
 * Se activează singur între 1 decembrie și 7 ianuarie (ora locală a vizitatorului).
 * Previzualizare oricând: adaugă ?craciun=1 la adresă.
 * Nu blochează click-urile, nu folosește biblioteci externe.
 * Pentru cine a cerut în setările dispozitivului mai puțină animație („reduced motion”),
 * nu pornește deloc animația.
 */
(function () {
  // OPRIT la cererea proprietarului (03.12.2026): nicio animatie, niciun brad, nici cu ?craciun=1.
  // Pentru repornire: pune true.
  var ACTIV = false;
  if (!ACTIV) return;
  var CONFIG = {
    startLuna: 12, startZi: 1,   // 1 decembrie
    stopLuna: 1,   stopZi: 7,    // 7 ianuarie (inclusiv)
    numarFulgi: 45,              // pe mobil se folosește jumătate
    culoriBecuri: ['#ff4d4d', '#ffd23f', '#3ddc84', '#4da6ff', '#ff7ae0']
  };

  function esteSezonul() {
    if (/[?&]craciun=1/.test(location.search)) return true;
    var d = new Date(), l = d.getMonth() + 1, z = d.getDate();
    if (l === CONFIG.startLuna && z >= CONFIG.startZi) return true;
    if (l === CONFIG.stopLuna && z <= CONFIG.stopZi) return true;
    return false;
  }
  if (!esteSezonul()) return;

  var faraAnimatie = window.matchMedia &&
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var mobil = window.innerWidth < 640;

  var css = '' +
    '.dml-xmas{position:fixed;pointer-events:none;z-index:2147483000}' +
    /* instalația de sus */
    '.dml-lights{top:0;left:0;right:0;height:34px;overflow:hidden}' +
    '.dml-lights svg{position:absolute;top:0;left:0;width:100%;height:34px}' +
    '.dml-bulb{position:absolute;top:0;width:9px;height:14px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;' +
      'transform-origin:50% 0}' +
    '.dml-bulb::before{content:"";position:absolute;top:-4px;left:2px;width:5px;height:5px;background:#3a3a3a;border-radius:1px}' +
    '@keyframes dml-blink{0%,100%{opacity:1;filter:brightness(1.15)}50%{opacity:.35;filter:brightness(.7)}}' +
    /* fulgii */
    '.dml-snow{inset:0;overflow:hidden}' +
    '.dml-flake{position:absolute;top:-12px;color:#fff;user-select:none;line-height:1;' +
      'text-shadow:0 0 3px rgba(120,160,220,.9),0 0 1px rgba(0,0,0,.35);will-change:transform}' +
    '@keyframes dml-fall{to{transform:translate3d(var(--dx),110vh,0) rotate(360deg)}}' +
    /* brăduțul */
    '.dml-tree{right:14px;bottom:14px;width:64px;height:84px;filter:drop-shadow(0 2px 4px rgba(0,0,0,.25))}' +
    '.dml-tree .orn{animation:dml-blink 1.6s ease-in-out infinite}' +
    '.dml-tree .star{transform-origin:32px 9px;animation:dml-twinkle 2.4s ease-in-out infinite}' +
    '@keyframes dml-twinkle{0%,100%{transform:scale(1)}50%{transform:scale(1.18)}}' +
    '@media (max-width:640px){.dml-tree{width:46px;height:60px;right:8px;bottom:8px}}' +
    '@media (prefers-reduced-motion:reduce){.dml-bulb,.dml-tree .orn,.dml-tree .star{animation:none!important}}';

  function init() {
    var style = document.createElement('style');
    style.id = 'dml-xmas-style';
    style.textContent = css;
    document.head.appendChild(style);

    /* ---------- Instalația ---------- */
    var lights = document.createElement('div');
    lights.className = 'dml-xmas dml-lights';
    lights.setAttribute('aria-hidden', 'true');
    // fereastra poate raporta lățime 0 dacă pagina se încarcă în fundal: folosim un minim sigur
    var w = Math.max(window.innerWidth || 0, document.documentElement.clientWidth || 0,
                     (window.screen && screen.width) || 0, 1200);
    var pas = mobil ? 34 : 42;
    var n = Math.ceil(w / pas) + 1;
    // firul în formă de ghirlandă
    var path = 'M0 4';
    for (var i = 0; i < n; i++) {
      var x0 = i * pas, x1 = x0 + pas;
      path += ' Q' + (x0 + pas / 2) + ' 16 ' + x1 + ' 4';
    }
    lights.innerHTML = '<svg viewBox="0 0 ' + (n * pas) + ' 34" style="width:' + (n * pas) + 'px">' +
      '<path d="' + path + '" fill="none" stroke="#2f3b2f" stroke-width="1.6"/></svg>';
    for (var j = 0; j < n; j++) {
      var b = document.createElement('span');
      b.className = 'dml-bulb';
      var c = CONFIG.culoriBecuri[j % CONFIG.culoriBecuri.length];
      b.style.left = (j * pas + pas / 2 - 4.5) + 'px';
      b.style.top = '12px';
      b.style.background = c;
      b.style.boxShadow = '0 0 8px 2px ' + c;
      b.style.transform = 'rotate(' + (j % 2 ? 8 : -8) + 'deg)';
      if (!faraAnimatie) {
        b.style.animation = 'dml-blink ' + (1.2 + (j % 3) * 0.4) + 's ease-in-out ' +
          ((j % 5) * 0.25) + 's infinite';
      }
      lights.appendChild(b);
    }
    document.body.appendChild(lights);

    /* ---------- Brăduțul ---------- */
    var tree = document.createElement('div');
    tree.className = 'dml-xmas dml-tree';
    tree.setAttribute('aria-hidden', 'true');
    tree.innerHTML =
      '<svg viewBox="0 0 64 84" width="100%" height="100%">' +
        '<rect x="27" y="68" width="10" height="12" rx="2" fill="#7a4b2a"/>' +
        '<polygon points="32,14 50,40 14,40" fill="#1f8a4c"/>' +
        '<polygon points="32,26 56,56 8,56" fill="#1a7a43"/>' +
        '<polygon points="32,38 62,72 2,72" fill="#156b3a"/>' +
        '<path d="M18 46 Q32 52 46 44 M12 62 Q32 70 52 60" stroke="#ffd23f" stroke-width="1.4" fill="none" opacity=".9"/>' +
        '<circle class="orn" cx="24" cy="36" r="2.6" fill="#ff4d4d"/>' +
        '<circle class="orn" cx="40" cy="48" r="2.6" fill="#4da6ff" style="animation-delay:.4s"/>' +
        '<circle class="orn" cx="20" cy="58" r="2.6" fill="#ffd23f" style="animation-delay:.8s"/>' +
        '<circle class="orn" cx="44" cy="64" r="2.6" fill="#ff7ae0" style="animation-delay:1.2s"/>' +
        '<circle class="orn" cx="32" cy="54" r="2.6" fill="#3ddc84" style="animation-delay:.2s"/>' +
        '<polygon class="star" points="32,2 34.6,7.6 40.7,8.3 36.1,12.3 37.4,18.3 32,15.2 26.6,18.3 27.9,12.3 23.3,8.3 29.4,7.6" fill="#ffd23f"/>' +
      '</svg>';
    document.body.appendChild(tree);

    /* ---------- Fulgii ---------- */
    if (faraAnimatie) return;
    var snow = document.createElement('div');
    snow.className = 'dml-xmas dml-snow';
    snow.setAttribute('aria-hidden', 'true');
    var simboluri = ['❄', '❅', '❆', '•'];
    var total = mobil ? Math.round(CONFIG.numarFulgi / 2) : CONFIG.numarFulgi;
    for (var k = 0; k < total; k++) {
      var f = document.createElement('span');
      f.className = 'dml-flake';
      f.textContent = simboluri[k % simboluri.length];
      var size = 8 + Math.random() * 14;
      var dur = 8 + Math.random() * 10;
      f.style.left = (Math.random() * 100) + 'vw';
      f.style.fontSize = size + 'px';
      f.style.opacity = (0.5 + Math.random() * 0.5).toFixed(2);
      f.style.setProperty('--dx', ((Math.random() - 0.5) * 120) + 'px');
      f.style.animation = 'dml-fall ' + dur + 's linear ' + (-Math.random() * dur) + 's infinite';
      snow.appendChild(f);
    }
    document.body.appendChild(snow);

    // oprește animația când fila nu e vizibilă (economisește baterie)
    document.addEventListener('visibilitychange', function () {
      snow.style.display = document.hidden ? 'none' : '';
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
