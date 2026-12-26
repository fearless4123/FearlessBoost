"""Turkish interface text. tests/test_interface.py fails when an entry is missing."""

from .i18n_tr_reviewed import REVIEWED

TURKISH = {
    **REVIEWED,
    # Navigation and shared words
    "Overview": "Genel bakış",
    "My PC": "Bilgisayarım",
    "Optimize": "Ayarlar ve öneriler",
    "Games": "Oyunlar",
    "Tools": "Araçlar",
    "Performance Lab": "Performans ölçümü",
    "AI Assistant": "Yapay zekâ asistanı",
    "History": "Geçmiş",
    "Settings": "Tercihler",
    "Cancel": "Vazgeç",
    "Unknown": "Bilinmiyor",
    "Time": "Zaman",
    "Type": "Tür",
    "Size": "Boyut",
    "Refresh": "Yenile",
    "Checking system…": "Sistem denetleniyor…",
    "Not available on this system": "Bu sistemde kullanılamıyor",
    "Administrator permission required": "Yönetici izni gerekiyor",
    "Restart as administrator": "Yönetici olarak yeniden aç",
    "FearlessBoost will close and ask Windows for administrator permission. Nothing is changed by this step.":
        "FearlessBoost kapanacak ve Windows'tan yönetici izni isteyecek. Bu adım hiçbir ayarı değiştirmez.",
    "Windows started the app as a different user. Sign in with an administrator account and try again. "
    "Nothing was changed.":
        "Windows uygulamayı farklı bir kullanıcıyla başlattı. Yönetici hesabıyla oturum açıp yeniden deneyin. "
        "Hiçbir şey değiştirilmedi.",
    "and {count} more": "ve {count} öğe daha",
    # Overview
    "A clear view of your system.": "Sisteminizin durumu tek ekranda.",
    "Processor": "İşlemci",
    "Graphics": "Ekran kartı",
    "Memory": "Bellek",
    "Storage": "Depolama",
    "Current load": "Anlık kullanım",
    "In use": "Kullanımda",
    "Used of {size}": "Kullanılan, toplam {size}",
    "{size} installed": "{size} takılı",
    "Load is not available for this graphics card.": "Bu ekran kartının kullanım bilgisi alınamıyor.",
    "System health": "Sistem durumu",
    "Temperature readings": "Sıcaklık ölçümleri",
    "Last updated {time}": "Son güncelleme {time}",
    "Current session": "Geçerli oturum",
    "No active game detected.": "Çalışan oyun algılanmadı.",
    "Live readings depend on available sensors.": "Anlık değerler, sistemin sunduğu sensörlere bağlıdır.",
    "Recommended actions": "Önerilen işlemler",
    "Review details": "Ayrıntıları incele",
    "{count} reviewed settings differ from the suggested value.":
        "{count} ayar, önerilen değerden farklı.",
    "No actions need your attention.": "İlgilenmeniz gereken bir işlem yok.",
    "Monitoring is paused in Settings.": "İzleme, Tercihler ekranında duraklatıldı.",
    # My PC
    "Hardware and Windows details.": "Donanım ve Windows bilgileri.",
    "Serial numbers and account names are not collected.": "Seri numaraları ve hesap adları toplanmaz.",
    "Logical processors": "Mantıksal işlemci",
    "Mainboard": "Anakart",
    "Firmware": "BIOS/UEFI",
    "Windows": "Windows",
    "Windows build": "Windows derlemesi",
    # Optimize and review
    "Reviewed settings. Nothing changes until you approve it.":
        "İncelenmiş ayarlar. Siz onaylamadan hiçbir şey değişmez.",
    "Power": "Güç",
    "Startup": "Başlangıç",
    "Can be changed": "Değiştirilebilir",
    "Already set": "Zaten ayarlı",
    "Already set. Nothing will change.": "Zaten ayarlı. Değişiklik yapılmayacak.",
    "{count} selected": "{count} seçili",
    "Review change": "Değişikliği incele",
    "Apply change": "Değişikliği uygula",
    "Nothing has been changed yet. Check each item before you approve.":
        "Henüz hiçbir şey değiştirilmedi. Onaylamadan önce her maddeyi kontrol edin.",
    "Expected effect": "Beklenen etki",
    "Low risk": "Düşük risk",
    "Medium risk": "Orta risk",
    "High risk": "Yüksek risk",
    "Can be restored from History.": "Geçmiş ekranından geri alınabilir.",
    "Cannot be restored automatically by FearlessBoost.": "FearlessBoost bunu otomatik olarak geri alamaz.",
    "Takes effect after a restart.": "Yeniden başlatınca etkili olur.",
    "Takes effect after the next sign-in.": "Bir sonraki oturum açışta etkili olur.",
    "Restart Windows to finish.": "Tamamlamak için Windows'u yeniden başlatın.",
    "Change applied and verified.": "Değişiklik uygulandı ve doğrulandı.",
    "Some items were skipped. Review the details.": "Bazı öğeler atlandı. Ayrıntıları inceleyin.",
    "The change could not be completed. No further action was taken.":
        "Değişiklik tamamlanamadı. Başka işlem yapılmadı.",
    "not set": "ayarlı değil",
    "There is nothing to apply.": "Uygulanacak bir değişiklik yok.",
    "The plan is not the one that was approved.": "Plan, onayladığınız planla aynı değil.",
    "This action is no longer in the reviewed catalogue.": "Bu işlem artık incelenmiş listede yok.",
    "Changed since the preview.": "Önizlemeden sonra değişmiş.",
    "A value changed since the preview.": "Bir değer önizlemeden sonra değişmiş.",
    "Windows did not keep the new value.": "Windows yeni değeri korumadı.",
    "The target is no longer available.": "Hedef artık bulunamıyor.",
    "Changed by something else since; left as it is.":
        "Bu değer sonradan başka bir şey tarafından değiştirilmiş; olduğu gibi bırakıldı.",
    "The previous value could not be verified.": "Önceki değerin geri geldiği doğrulanamadı.",
    # Base actions
    "Turn on Game Mode": "Oyun Modu'nu aç",
    "Lets Windows prioritise the active game and hold back update installs while you play.":
        "Windows, açık olan oyuna öncelik verir ve oynarken güncelleme kurulumlarını erteler.",
    "Fewer background interruptions. The effect on frame rate varies by system.":
        "Arka plandaki kesintiler azalır. Kare hızına etkisi sisteme göre değişir.",
    "A few games behave better without it. You can restore the previous setting.":
        "Birkaç oyun bu ayar kapalıyken daha iyi çalışır. Önceki ayara dönebilirsiniz.",
    "Use the High performance power plan": "Yüksek performans güç planını kullan",
    "Switches the active Windows power plan.": "Etkin Windows güç planını değiştirir.",
    "The processor leaves low-power states sooner.": "İşlemci düşük güç durumlarından daha çabuk çıkar.",
    "Higher power use, heat and fan noise. Shorter battery life on laptops.":
        "Güç tüketimi, ısı ve fan sesi artar. Dizüstülerde pil süresi kısalır.",
    # Games
    "Game Library": "Oyun kitaplığı",
    "Your installed games and saved profiles.": "Yüklü oyunlarınız ve kayıtlı profilleriniz.",
    "Scan library": "Kitaplığı tara",
    "Add game": "Oyun ekle",
    "Game": "Oyun",
    "Source": "Kaynak",
    "Profile": "Profil",
    "Profile available": "Profil var",
    "Not configured": "Ayarlanmadı",
    "Added manually": "Elle eklendi",
    "Launch": "Başlat",
    "Open folder": "Klasörü aç",
    "Edit profile": "Profili düzenle",
    "Review profile": "Profili incele",
    "Save profile": "Profili kaydet",
    "Programs": "Programlar",
    "Choose an .exe file.": "Bir .exe dosyası seçin.",
    "No games found. Scan your library or add a game manually.":
        "Oyun bulunamadı. Kitaplığı tarayın veya elle oyun ekleyin.",
    "Settings to review before you play. Saving a profile changes nothing in Windows.":
        "Oynamadan önce inceleyeceğiniz ayarlar. Profili kaydetmek Windows'ta hiçbir şeyi değiştirmez.",
    # Tools
    "Startup, processes, cleanup, storage and network.": "Başlangıç, işlemler, temizlik, depolama ve ağ.",
    "Startup Manager": "Başlangıç yöneticisi",
    "Review what opens with Windows.": "Windows ile birlikte açılanları inceleyin.",
    "Application": "Uygulama",
    "Publisher": "Yayıncı",
    "Startup state": "Başlangıç durumu",
    "Enabled": "Etkin",
    "Disabled": "Devre dışı",
    "Enable startup entry": "Başlangıçta açılsın",
    "Disable startup entry": "Başlangıçta açılmasın",
    "Changes whether this app opens when you sign in. The app itself is not changed.":
        "Oturum açtığınızda bu uygulamanın açılıp açılmayacağını belirler. Uygulamanın kendisi değişmez.",
    "Shorter sign-in and less background activity.": "Oturum daha hızlı açılır, arka plan etkinliği azalır.",
    "The app opens at sign-in.": "Uygulama oturum açılışında başlar.",
    "Features that rely on the app running in the background may not work until you open it.":
        "Uygulamanın arka planda çalışmasını gerektiren özellikler, siz uygulamayı açana kadar çalışmayabilir.",
    "Processes": "İşlemler",
    "Memory and processor use of running programs. FearlessBoost does not end processes.":
        "Çalışan programların bellek ve işlemci kullanımı. FearlessBoost işlemleri sonlandırmaz.",
    "Process": "İşlem",
    "Processor time": "İşlemci süresi",
    "Cleanup Studio": "Temizlik",
    "Only the folders below are checked. Files changed in the last 48 hours, files in use and links "
    "are skipped. Deleted files cannot be restored.":
        "Yalnızca aşağıdaki klasörler denetlenir. Son 48 saatte değişen dosyalar, kullanımdaki dosyalar ve "
        "bağlantılar atlanır. Silinen dosyalar geri getirilemez.",
    "Your temporary files": "Geçici dosyalarınız",
    "Files apps left in your temporary folder.": "Uygulamaların geçici klasörünüzde bıraktığı dosyalar.",
    "App crash dumps": "Uygulama çökme kayıtları",
    "Memory dumps written when an app crashed. Keep them if you are investigating a crash.":
        "Bir uygulama çöktüğünde yazılan bellek dökümleri. Çökmeyi araştırıyorsanız silmeyin.",
    "DirectX shader cache": "DirectX gölgelendirici önbelleği",
    "Rebuilt automatically. Games may stutter briefly the next time they start.":
        "Kendiliğinden yeniden oluşur. Oyunlar bir sonraki açılışta kısa süre takılabilir.",
    "Windows temporary files": "Windows geçici dosyaları",
    "Files in the shared Windows temporary folder.": "Ortak Windows geçici klasöründeki dosyalar.",
    "Not checked yet": "Henüz denetlenmedi",
    "Preview": "Önizle",
    "Delete files": "Dosyaları sil",
    "Estimated: {size} in {count} files. {skipped} skipped.":
        "Tahmini: {count} dosyada {size}. {skipped} öğe atlandı.",
    "Deleted: {size} in {count} files. {skipped} skipped.": "Silinen: {count} dosyada {size}. {skipped} öğe atlandı.",
    "{count} files ({size}) will be deleted permanently from:": "{count} dosya ({size}) şuradan kalıcı olarak silinecek:",
    "Storage Explorer": "Depolama gezgini",
    "Choose a folder to see what uses space. Nothing is deleted or moved.":
        "Neyin yer kapladığını görmek için bir klasör seçin. Hiçbir şey silinmez veya taşınmaz.",
    "Choose folder": "Klasör seç",
    "Folder or file": "Klasör veya dosya",
    "Folder": "Klasör",
    "Large file": "Büyük dosya",
    "Files directly in this folder": "Doğrudan bu klasördeki dosyalar",
    "Checking {path}…": "{path} denetleniyor…",
    "{path}: {count} items could not be read.": "{path}: {count} öğe okunamadı.",
    "Cancelled. Sizes are incomplete.": "İptal edildi. Boyutlar eksik.",
    "Network Check": "Ağ testi",
    "Sends 20 small test packets to the destination below. The result describes this connection right "
    "now. It cannot predict the ping of a specific game server.":
        "Aşağıdaki hedefe 20 küçük test paketi gönderir. Sonuç, bağlantının şu anki durumunu gösterir; belirli "
        "bir oyun sunucusunun pingini öngörmez.",
    "Destination": "Hedef",
    "Start test": "Testi başlat",
    "Testing {target}…": "{target} test ediliyor…",
    "The test could not be completed: {reason}": "Test tamamlanamadı: {reason}",
    "No reply. The destination may block test packets.": "Yanıt yok. Hedef, test paketlerini engelliyor olabilir.",
    "Average": "Ortalama",
    "Highest": "En yüksek",
    "Jitter": "Dalgalanma",
    "Loss": "Kayıp",
    # Performance Lab
    "Measure first. Compare with confidence.": "Önce ölçün, sonra karşılaştırın.",
    "FearlessBoost does not capture frames yet. Import a CSV file recorded with PresentMon.":
        "FearlessBoost henüz kare kaydı yapmıyor. PresentMon ile kaydettiğiniz bir CSV dosyasını içe aktarın.",
    "Import capture": "Kayıt içe aktar",
    "Save run": "Ölçümü kaydet",
    "Run": "Ölçüm",
    "Run date": "Ölçüm tarihi",
    "Test conditions": "Test koşulları",
    "For example: resolution, graphics preset, scene, driver version.":
        "Örneğin çözünürlük, grafik ayarı, sahne ve sürücü sürümü.",
    "Average FPS": "Ortalama FPS",
    "1% Low": "%1 düşük FPS",
    "Frametime": "Kare süresi",
    "Frametime, 99th percentile": "Kare süresi, 99. yüzdelik",
    "Comparison": "Karşılaştırma",
    "Export report": "Raporu dışa aktar",
    "Select two runs to compare them.": "Karşılaştırmak için iki ölçüm seçin.",
    "No benchmark runs yet.": "Henüz ölçüm yok.",
    "Results vary by scene and system conditions.": "Sonuçlar sahneye ve sistem koşullarına göre değişir.",
    "No frame time column was found. Use a PresentMon CSV capture.":
        "Kare süresi sütunu bulunamadı. PresentMon CSV kaydı kullanın.",
    "The capture is too short. At least 100 frames are needed.": "Kayıt çok kısa. En az 100 kare gerekiyor.",
    # AI Assistant
    "Technical insight, without the noise.": "Sade ve teknik açıklamalar.",
    "Not part of this edition": "Bu sürümde yok",
    "The assistant is planned for the AI Edition and is not available yet. No model is installed "
    "and nothing is sent anywhere.":
        "Asistan, AI Edition için planlanıyor ve henüz kullanılamıyor. Hiçbir model yüklü değil, hiçbir yere veri "
        "gönderilmiyor.",
    # History
    "Activity History": "İşlem geçmişi",
    "A precise record of approved actions.": "Onayladığınız işlemlerin kaydı.",
    "All activity": "Tüm işlemler",
    "Successful": "Başarılı",
    "Needs attention": "İlgilenilmesi gereken",
    "Action": "İşlem",
    "Result": "Sonuç",
    "Completed": "Tamamlandı",
    "Skipped": "Atlandı",
    "Failed": "Başarısız",
    "Reverted": "Geri alındı",
    "Interrupted": "Yarıda kaldı",
    "No recorded activity yet.": "Henüz kayıtlı işlem yok.",
    "Select an entry to see the previous and new values.": "Eski ve yeni değerleri görmek için bir kayıt seçin.",
    "Restore previous setting": "Önceki ayarı geri yükle",
    "Restore the previous values of this action?": "Bu işlemin önceki değerleri geri yüklensin mi?",
    "The previous setting was restored.": "Önceki ayar geri yüklendi.",
    # Settings
    "App preferences and privacy.": "Uygulama tercihleri ve gizlilik.",
    "Language": "Dil",
    "Same as Windows": "Windows ile aynı",
    "Monitoring": "İzleme",
    "Show live readings on the Overview page": "Genel bakış sayfasında anlık değerleri göster",
    "Refresh every": "Yenileme aralığı",
    "Privacy": "Gizlilik",
    "Settings, profiles and history stay on this computer. FearlessBoost has no telemetry. "
    "Network Check contacts only the destination you enter.":
        "Tercihler, profiller ve geçmiş bu bilgisayarda kalır. FearlessBoost telemetri göndermez. Ağ testi "
        "yalnızca yazdığınız hedefe bağlanır.",
    "Open data folder": "Veri klasörünü aç",
    "Administrator": "Yönetici",
    "Standard user": "Standart kullanıcı",
}
