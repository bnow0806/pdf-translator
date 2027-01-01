package io.github.bnow0806.readie;

import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.widget.Toast;

/** Readie 웹앱을 Chrome 의 앱용 화면(Custom Tab)으로 연다. Claude 로그인은 Chrome 에 해 둔 것을 쓴다 */
public class MainActivity extends Activity {
    static final String URL = "@READIE_URL@";   // build.sh 가 자기 웹앱 주소로 바꿔 넣는다

    @Override protected void onCreate(Bundle saved) {
        super.onCreate(saved);
        Bundle x = new Bundle();
        x.putBinder("android.support.customtabs.extra.SESSION", null);   // 이 값이 있어야 앱용 화면으로 열린다
        Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse(URL)).putExtras(x)
            .putExtra("android.support.customtabs.extra.TOOLBAR_COLOR", 0xFFFFFFFF)
            .putExtra("android.support.customtabs.extra.ENABLE_URLBAR_HIDING", true)
            .putExtra("android.support.customtabs.extra.TITLE_VISIBILITY", 1)
            .setPackage("com.android.chrome");   // Claude 앱이 주소를 가로채지 않게 Chrome 을 지정한다
        try { startActivity(i); }
        catch (ActivityNotFoundException e) { Toast.makeText(this, "Chrome을 설치하거나 켠 뒤 다시 열어 주세요.", Toast.LENGTH_LONG).show(); }
        finish();
    }
}
