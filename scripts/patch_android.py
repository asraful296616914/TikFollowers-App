import json
import os
import pathlib
import re

js = pathlib.Path('scripts/strip.js').read_text(encoding='utf-8')
literal = json.dumps(js)

base = pathlib.Path('android/app/src/main/java')
main = next(base.rglob('MainActivity.java'))
pkg = re.search(r'package\s+([\w.]+);', main.read_text(encoding='utf-8')).group(1)

src = '''package %s;

import android.os.Bundle;
import android.provider.Settings;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebView;
import com.getcapacitor.BridgeActivity;
import com.getcapacitor.BridgeWebViewClient;
import java.io.ByteArrayInputStream;

public class MainActivity extends BridgeActivity {
    private static final String STRIP_JS = %s;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getBridge().setWebViewClient(new BridgeWebViewClient(getBridge()) {
            private void inject(WebView view, String url) {
                if (url != null && url.contains("tikfollowers.com")) {
                    view.evaluateJavascript(STRIP_JS, null);
                }
            }

            private void pinDevice(final WebView view, String url) {
                if (url == null || !(url.contains("localhost") || url.contains("github.io"))) return;
                String aid = Settings.Secure.getString(getContentResolver(), Settings.Secure.ANDROID_ID);
                if (aid == null || aid.length() < 6) return;
                final String id = "a-" + aid.replaceAll("[^A-Za-z0-9]", "");
                String ver = "";
                try {
                    ver = getPackageManager().getPackageInfo(getPackageName(), 0).versionName;
                } catch (Exception e) {
                    ver = "";
                }
                if (ver == null) ver = "";
                String js = "(function(){try{localStorage.setItem('tf_ver','" + ver + "');"
                        + "if(localStorage.getItem('tf_device')!=='" + id + "'){localStorage.setItem('tf_device','" + id
                        + "');return 'reload';}}catch(e){}return 'ok';})()";
                view.evaluateJavascript(js, value -> {
                    if (value != null && value.contains("reload")) {
                        view.reload();
                    }
                });
            }

            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                String host = request.getUrl().getHost();
                if (host != null && (host.contains("googlesyndication") || host.contains("doubleclick")
                        || host.contains("googleadservices") || host.contains("adservice.google")
                        || host.contains("googletagservices") || host.contains("fundingchoices"))) {
                    return new WebResourceResponse("text/plain", "utf-8", new ByteArrayInputStream(new byte[0]));
                }
                return super.shouldInterceptRequest(view, request);
            }

            @Override
            public void onPageCommitVisible(WebView view, String url) {
                super.onPageCommitVisible(view, url);
                inject(view, url);
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                super.onPageFinished(view, url);
                inject(view, url);
                pinDevice(view, url);
            }
        });
    }
}
''' % (pkg, literal)

main.write_text(src, encoding='utf-8')
print('Patched', main)

# AdMob: application id in the manifest (can be overridden with the ADMOB_APP_ID env var)
app_id = os.environ.get('ADMOB_APP_ID') or 'ca-app-pub-4310984494372488~2435246471'
manifest = pathlib.Path('android/app/src/main/AndroidManifest.xml')
m = manifest.read_text(encoding='utf-8')
if 'com.google.android.gms.ads.APPLICATION_ID' not in m:
    meta = '<meta-data android:name="com.google.android.gms.ads.APPLICATION_ID" android:value="' + app_id + '"/>'
    m = m.replace('</application>', '    ' + meta + '\n    </application>')
    manifest.write_text(m, encoding='utf-8')
    print('Manifest patched with AdMob app id')

# Google Mobile Ads SDK needs minSdk 23
variables = pathlib.Path('android/variables.gradle')
v = variables.read_text(encoding='utf-8')
v = re.sub(r'minSdkVersion\s*=\s*\d+', 'minSdkVersion = 23', v)
variables.write_text(v, encoding='utf-8')
print('minSdkVersion set to 23')
