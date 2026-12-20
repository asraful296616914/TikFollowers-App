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
import android.webkit.WebView;
import com.getcapacitor.BridgeActivity;
import com.getcapacitor.BridgeWebViewClient;

public class MainActivity extends BridgeActivity {
    private static final String STRIP_JS = %s;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getBridge().setWebViewClient(new BridgeWebViewClient(getBridge()) {
            @Override
            public void onPageFinished(WebView view, String url) {
                super.onPageFinished(view, url);
                if (url != null && url.contains("tikfollowers.com")) {
                    view.evaluateJavascript(STRIP_JS, null);
                }
            }
        });
    }
}
''' % (pkg, literal)

main.write_text(src, encoding='utf-8')
print('Patched', main)
