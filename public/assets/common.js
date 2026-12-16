(function () {
  // Affiliate: chỉ hiện khi có link thật
  document.addEventListener('DOMContentLoaded', function () {
    var box = document.getElementById('aff');
    var items = (window.AFFILIATE || []).filter(function (x) { return x.link && x.link !== '#'; });
    if (box && items.length) {
      box.querySelector('.aff').innerHTML = items.map(function (x) {
        return '<a href="' + x.link + '" target="_blank" rel="sponsored nofollow noopener"><b>' + x.ten + '</b><span>' + x.mo_ta + '</span><em>Xem trên sàn →</em></a>';
      }).join('');
      box.hidden = false;
    }
  });

  // Quảng cáo: tải AdSense trễ để không ảnh hưởng tốc độ trang
  if (!window.ADS_ON) return;
  document.documentElement.classList.add('ads-on');
  var loaded = false;
  function loadAds() {
    if (loaded) return; loaded = true;
    var s = document.createElement('script');
    s.async = true; s.crossOrigin = 'anonymous';
    s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + window.ADSENSE_CLIENT;
    document.head.appendChild(s);
    document.querySelectorAll('.ad-slot').forEach(function (el) {
      el.innerHTML = '<ins class="adsbygoogle" style="display:block;width:100%" data-ad-client="' + window.ADSENSE_CLIENT +
        '" data-ad-slot="' + (el.dataset.slot || '') + '" data-ad-format="auto" data-full-width-responsive="true"></ins>';
      (window.adsbygoogle = window.adsbygoogle || []).push({});
    });
  }
  ['scroll', 'pointerdown', 'keydown'].forEach(function (ev) { window.addEventListener(ev, loadAds, { once: true, passive: true }); });
  setTimeout(loadAds, 4000);
})();
