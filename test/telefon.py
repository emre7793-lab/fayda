"""Sanal telefonda gerçek kullanım: kur, aç, güncel listeyi al, kart ve kazanç, konumla radar, kapat-aç. Hata olursa durur."""
import json, os, re, subprocess, time
import xml.etree.ElementTree as ET
P = "com.fayda.kart"; os.makedirs("ekran", exist_ok=True)
def adb(*a, bin=False): return subprocess.run(["adb", *a], capture_output=True, check=False, **({} if bin else {"encoding": "utf8", "errors": "replace"})).stdout
def sh(*a): return adb("shell", *a)
def resim(ad): open(f"ekran/{ad}.png", "wb").write(adb("exec-out", "screencap", "-p", bin=True))
def ekran():
    sh("uiautomator", "dump", "/sdcard/u.xml"); x = sh("cat", "/sdcard/u.xml"); c = []
    try: dugumler = ET.fromstring(x[x.index("<?xml"):x.rindex(">")+1]).iter("node")
    except (ValueError, ET.ParseError): return c   # ekran o an okunamadı, yeniden denenir
    for n in dugumler:
        t = n.get("text") or n.get("content-desc") or ""; b = list(map(int, re.findall(r"\d+", n.get("bounds", ""))))
        if t and len(b) == 4: c.append((t, (b[0]+b[2])//2, (b[1]+b[3])//2))
    return c
def bekle(desen, sn=40):
    son = time.time() + sn; e = []
    while time.time() < son:
        e = ekran()
        for t, x, y in e:
            if re.search(desen, t): print("tamam", desen, "->", t[:90], flush=True); return x, y
        time.sleep(1)
    resim("hata"); print("EKRANDA:", [t for t, *_ in e]); raise SystemExit("Bulunamadı: " + desen)
def dokun(desen, sn=40): x, y = bekle(desen, sn); sh("input", "tap", str(x), str(y)); time.sleep(1.5)
def ac(): sh("monkey", "-p", P, "-c", "android.intent.category.LAUNCHER", "1")
print(adb("install", "-r", "cikti/FAYDA.apk")); adb("logcat", "-c")
subprocess.run(["adb", "emu", "geo", "fix", "29.277", "40.655"]); ac()
bekle("Akaryakıt", 90); time.sleep(6); resim("1-bugun")
dokun("^Market$"); bekle("^Kartlarımı karşılaştır"); resim("2-market")
dokun("^Kampanyalar$")
z = json.load(open("veri.json", encoding="utf8"))["zaman"]; bekle("Son yenileme.*" + z[11:16]); resim("3-guncel-liste")
dokun("^Kartlarım$"); bekle("Garanti BBVA"); resim("4-kartlarim")
sh("input", "keyevent", "BACK"); bekle("^Kartlarımı karşılaştır")
dokun("^Radar$"); dokun("^Yakınımı tara$"); dokun("(?i)while using the app"); resim("5-izin-sonrasi")
for _ in range(6): subprocess.run(["adb", "emu", "geo", "fix", "29.277", "40.655"], capture_output=True); time.sleep(1)
bekle(r"Bulunduğun yer.*|Harita şu an cevap vermiyor", 60); time.sleep(1); resim("6-radar")
print("RADAR:", [t for t, *_ in ekran()][:25])
sh("am", "force-stop", P); ac(); bekle("Akaryakıt", 60); time.sleep(3); resim("7-yeniden")
sh("svc", "wifi", "disable"); sh("svc", "data", "disable"); sh("am", "force-stop", P); ac(); bekle("Akaryakıt", 60)
dokun("^Kampanyalar$"); bekle("Son yenileme.*" + z[11:16]); resim("8-internetsiz")
log = adb("logcat", "-d"); open("ekran/log.txt", "w").write(log)
if not sh("pidof", P).strip(): raise SystemExit("Uygulama kapanmış")
kotu = [l for l in log.splitlines() if re.search(r"AndroidRuntime: Process: com\.fayda\.kart|ANR in com\.fayda\.kart|Fatal signal.*fayda", l) or re.search(r"chromium.*(Uncaught|Refused to|Content Security)", l)]
if kotu: raise SystemExit("\n".join(kotu[:10]))
print("HEPSİ TAMAM")
