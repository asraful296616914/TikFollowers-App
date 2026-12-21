import json
import pathlib
import re

js = pathlib.Path('scripts/strip.js').read_text(encoding='utf-8')
literal = json.dumps(js)

base = pathlib.Path('android/app/src/main/java')
main = next(base.rglob('MainActivity.java'))
pkg = re.search(r'package\s+([\w.]+);', main.read_text(encoding='utf-8')).group(1)

src = '''package %s;

import android.os.Bundle;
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

            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                String host = request.getUrl().getHost();
                if (host != null && (host.contains("googlesyndication") || host.contains("doubleclick")
                        || host.contains("googleadservices") || host.contains("adservice.google")
                        || host.contains("googletagservices"))) {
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
            }
        });
    }
}
''' % (pkg, literal)

main.write_text(src, encoding='utf-8')
print('Patched', main)
