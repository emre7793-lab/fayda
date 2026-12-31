package com.fayda.kart;

import android.Manifest;
import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.GeolocationPermissions;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.io.ByteArrayInputStream;
import java.io.IOException;

/** Uygulamanın içindeki FAYDA.html dosyasını gösterir. Sayfa https://fayda.local adresinden verilir ki konum ve kayıt çalışsın. */
public class Ana extends Activity {
    private static final String KONAK = "fayda.local", KOK = "https://fayda.local/";
    private WebView web;
    private GeolocationPermissions.Callback bekleyen;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        web = new WebView(this);
        web.setBackgroundColor(getColor(R.color.zemin));
        setContentView(web);
        WebSettings a = web.getSettings();
        a.setJavaScriptEnabled(true);
        a.setDomStorageEnabled(true);
        a.setGeolocationEnabled(true);
        a.setAllowFileAccess(false);
        a.setAllowContentAccess(false);
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                Uri u = r.getUrl();
                if (!KONAK.equals(u.getHost())) return null;
                try {
                    if ("/".equals(u.getPath())) return new WebResourceResponse("text/html", "utf-8", getAssets().open("FAYDA.html"));
                } catch (IOException e) { /* aşağıda 404 */ }
                return new WebResourceResponse("text/plain", "utf-8", 404, "Yok", null, new ByteArrayInputStream(new byte[0]));
            }
            /** Banka sayfaları telefonun tarayıcısında açılır, uygulamanın içinde değil. */
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                Uri u = r.getUrl();
                if (KONAK.equals(u.getHost())) return false;
                if ("https".equals(u.getScheme())) try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (RuntimeException e) { /* tarayıcı yok */ }
                return true;
            }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override public void onGeolocationPermissionsShowPrompt(String kaynak, GeolocationPermissions.Callback c) {
                if (!KONAK.equals(Uri.parse(kaynak).getHost())) { c.invoke(kaynak, false, false); return; }
                if (izinVar()) { c.invoke(KOK, true, false); return; }
                bekleyen = c;
                requestPermissions(new String[]{Manifest.permission.ACCESS_COARSE_LOCATION, Manifest.permission.ACCESS_FINE_LOCATION}, 1);
            }
        });
        web.loadUrl(KOK);
    }

    private boolean izinVar() {
        return checkSelfPermission(Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED;
    }

    @Override public void onRequestPermissionsResult(int kod, String[] izinler, int[] sonuc) {
        super.onRequestPermissionsResult(kod, izinler, sonuc);
        if (bekleyen != null) { bekleyen.invoke(KOK, izinVar(), false); bekleyen = null; }
    }

    /** Geri tuşu önce Bugün ekranına döner, oradaysa uygulamadan çıkar. */
    @Override public void onBackPressed() {
        web.evaluateJavascript("(()=>{if(typeof D==='undefined'||D.s==='bugun')return true;document.querySelector('nav [data-s=bugun]').click();return false})()",
            c -> { if (!"false".equals(c)) finish(); });
    }

    @Override protected void onPause() { super.onPause(); web.onPause(); }
    @Override protected void onResume() { super.onResume(); web.onResume(); }
    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }
}
