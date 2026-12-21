(function () {
  if (!document.getElementById('tf-style')) {
    var s = document.createElement('style');
    s.id = 'tf-style';
    s.textContent = [
      'header.t3-header,.t3-backdrop,#mobile-menu,footer,.skip,aside.ad,.ad,ins.adsbygoogle,iframe[id^=aswift],iframe[id^=google_ads],.google-auto-placed,#google-anchor-ad,[id^=gpt]{display:none!important}',
      'html.tf-tool main>*:not(#SearchServiceInteractionArea){display:none!important}',
      'html.tf-tool #get-service>*:not(#service-form){display:none!important}',
      'html.tf-tool .t3-tool-side,html.tf-tool #startServicesEl,html.tf-tool .t3-tool-promises,html.tf-tool [data-tool-note]{display:none!important}',
      'html.tf-tool .flow-more,html.tf-tool .flow-offers-title,html.tf-tool .flow-offers{display:none!important}',
      'html.tf-tool #SearchServiceInteractionArea{padding-top:16px!important;margin-top:0!important}'
    ].join('\n');
    (document.head || document.documentElement).appendChild(s);
  }
  var n = 0;
  (function chk() {
    if (document.getElementById('SearchServiceInteractionArea')) {
      document.documentElement.classList.add('tf-tool');
      return;
    }
    if (n++ < 40) setTimeout(chk, 150);
  })();
})();
