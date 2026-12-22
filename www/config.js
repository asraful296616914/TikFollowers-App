// Supabase project settings. The anon key is a public key (safe to keep in the app).
// ads: AdMob rewarded video unit (real). Set testing:true to go back to Google test ads.
window.TF_CFG = {
  url: 'https://sfsgaurqwykfyrhrljfu.supabase.co',
  key: 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InNmc2dhdXJxd3lrZnlyaHJsamZ1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTY5MTU1OTAsImV4cCI6MjExMjQ5MTU5MH0.ZLryHU2vXozK0-GHpTDvr0VsZj-zTtLC5tZSwF9JZNg',
  ads: { testing: false, rewarded: 'ca-app-pub-4310984494372488/2762549530' }
};

// Tells the user when a newer APK has been released (native changes need a new APK;
// screen/logic changes in this folder update by themselves).
(function () {
  var REPO = 'asraful296616914/TikFollowers-App';
  function ver(s) {
    var m = String(s || '').match(/(\d+)\.(\d+)\.(\d+)/);
    return m ? [+m[1], +m[2], +m[3]] : null;
  }
  function newer(a, b) {
    for (var i = 0; i < 3; i++) { if (a[i] !== b[i]) return a[i] > b[i]; }
    return false;
  }
  setTimeout(function () {
    var cur = null;
    try { cur = ver(localStorage.getItem('tf_ver')); } catch (e) {}
    if (!cur) return;
    fetch('https://api.github.com/repos/' + REPO + '/releases/latest')
      .then(function (r) { return r.json(); })
      .then(function (r) {
        var latest = ver(r && r.tag_name);
        if (!latest || !newer(latest, cur)) return;
        var wrap = document.createElement('div');
        wrap.style.cssText = 'position:fixed;left:0;right:0;top:0;bottom:0;background:rgba(0,0,0,.5);z-index:99999;display:flex;align-items:center;justify-content:center;padding:20px';
        var box = document.createElement('div');
        box.style.cssText = 'background:#fff;border-radius:16px;padding:18px;max-width:420px;width:100%;font-family:system-ui,sans-serif';
        var h = document.createElement('h2');
        h.textContent = 'New version available';
        h.style.cssText = 'margin:0 0 8px;font-size:18px';
        var p = document.createElement('p');
        p.textContent = 'A new version of TikFollowers is ready. Tap Update now, download the file and install it over the old app.';
        p.style.cssText = 'margin:0 0 12px;color:#556;font-size:14px';
        var a = document.createElement('a');
        a.href = 'https://github.com/' + REPO + '/releases/latest/download/TikFollowers.apk';
        a.textContent = 'Update now';
        a.style.cssText = 'display:block;text-align:center;background:#111;color:#fff;padding:12px;border-radius:12px;text-decoration:none;font-weight:600;margin-bottom:8px';
        var b = document.createElement('button');
        b.textContent = 'Later';
        b.style.cssText = 'display:block;width:100%;padding:10px;border:0;border-radius:12px;background:#e9eaf2;font-size:14px;font-weight:600';
        b.onclick = function () { wrap.remove(); };
        box.appendChild(h); box.appendChild(p); box.appendChild(a); box.appendChild(b);
        wrap.appendChild(box);
        document.body.appendChild(wrap);
      })
      .catch(function () {});
  }, 3500);
})();
