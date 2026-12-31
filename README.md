# FAYDA

"Bugün hangi kredi kartını kullanayım?" sorusuna bankaların herkese açık akaryakıt ve market kampanyalarıyla cevap veren küçük bir uygulama.

## Android'e kur

1. Telefonda [FAYDA.apk](../../releases/latest/download/FAYDA.apk) dosyasını indir.
2. İnen dosyayı aç. Telefon "bilinmeyen uygulama" izni sorarsa tarayıcına izin ver.
3. **Yükle**'ye dokun.

Android 8 ve üstü gerekir.

## Bilmen gerekenler

- Kişisel bir projedir, hiçbir bankayla bağlantısı yoktur. Bilgiler hatalı ya da eski olabilir: ödemeden önce bankanın sayfasına bak.
- Kart numarası ya da şifre istemez. Kart seçimin ve kazanç kayıtların yalnız telefonunda durur.
- Radar, konumunun yaklaşık 1 km yuvarlanmış halini OpenStreetMap Overpass servisine gönderir. Yer verisi: © OpenStreetMap katkıda bulunanlar (ODbL).
- Kampanya listesi (`veri.json`) her açılışta bu depodan alınır.

## Yeni sürüm

`app/build.gradle` içindeki `versionCode` ve `versionName` değerlerini artır, `v1.0.1` gibi bir etiket gönder. APK'yı GitHub Actions üretir, sanal telefonda dener ve yayınlar.
