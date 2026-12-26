"""Turkish text of the reviewed settings and guides. Merged into i18n_tr.TURKISH."""

_NO_FPS = "No measurable effect on games is expected."
_NO_FPS_TR = "Oyunlarda ölçülebilir bir etki beklenmez."
_WEAKER = "This lowers the protection of the computer. "
_WEAKER_TR = "Bilgisayarın korumasını azaltır. "

REVIEWED = {
    # Screen
    "Reviewed settings": "İncelenmiş ayarlar",
    "Guides": "Kılavuzlar",
    "Separate consent": "Ayrı onay gerekenler",
    "Select recommended": "Önerilenleri seç",
    "Select all": "Tümünü seç",
    "Clear": "Temizle",
    "Recommended": "Önerilen",
    "Optional": "İsteğe bağlı",
    "Apps": "Uygulamalar",
    "Appearance": "Görünüm",
    "Network": "Ağ",
    "Security": "Güvenlik",
    "Installed": "Yüklü",
    "Not installed": "Yüklü değil",
    "Applying the approved changes…": "Onayladığınız değişiklikler uygulanıyor…",
    "Do not turn off the computer.": "Bilgisayarı kapatmayın.",
    "Create a restore point first": "Önce geri yükleme noktası oluştur",
    "I have read the risk above and want this change anyway.":
        "Yukarıdaki riski okudum ve bu değişikliği yine de istiyorum.",
    "These changes lower protection or remove a lot. FearlessBoost does not recommend them. Each one is reviewed and "
    "approved on its own.":
        "Bu değişiklikler korumayı azaltır veya çok şey kaldırır. FearlessBoost bunları önermez. Her biri tek başına "
        "incelenir ve onaylanır.",
    "Two of the selected settings contradict each other.": "Seçilen ayarlardan ikisi birbiriyle çelişiyor.",
    "This change needs its own consent.": "Bu değişiklik ayrı onay gerektirir.",
    "No restore point could be created, so nothing was changed.":
        "Geri yükleme noktası oluşturulamadı, bu yüzden hiçbir şey değiştirilmedi.",

    # Shared sentences
    _NO_FPS: _NO_FPS_TR,
    "Personal preference.": "Kişisel tercihtir.",
    "Fewer interruptions and less background activity.": "Daha az kesinti ve arka plan etkinliği.",
    "Less data is shared. " + _NO_FPS: "Daha az veri paylaşılır. " + _NO_FPS_TR,
    "Less data is stored. " + _NO_FPS: "Daha az veri saklanır. " + _NO_FPS_TR,
    "Higher power use.": "Güç tüketimi artar.",

    # Power
    "Use a separate gaming power plan": "Oyun için ayrı bir güç planı kullan",
    "Creates a copy of Windows' Ultimate Performance plan, turns off USB suspend and PCIe power saving while plugged "
    "in, and activates it. An active Bitsum Highest Performance plan is left as it is.":
        "Windows'un Nihai Performans planının bir kopyasını oluşturur, prize takılıyken USB askıya almayı ve PCIe güç "
        "tasarrufunu kapatır ve planı etkinleştirir. Bitsum Highest Performance etkinse ona dokunmaz.",
    "Shorter wake-up delays for the processor and devices.": "İşlemci ve aygıtlar daha kısa sürede uyanır.",
    "Higher power use, heat and fan noise. Not recommended on battery.":
        "Güç tüketimi, ısı ve fan sesi artar. Pille kullanımda önerilmez.",
    "Turn off USB device power saving and wake-up": "USB aygıtlarının güç tasarrufunu ve uyandırmasını kapat",
    "Stops Windows from suspending USB and input devices. Only values that already exist are changed.":
        "Windows'un USB ve giriş aygıtlarını askıya almasını önler. Yalnızca zaten var olan değerler değişir.",
    "Avoids wake-up delays of mice, keyboards and audio devices.":
        "Fare, klavye ve ses aygıtlarındaki uyanma gecikmesini önler.",
    "Higher power use. Mouse and keyboard may no longer wake the computer.":
        "Güç tüketimi artar. Fare ve klavye bilgisayarı uyandırmayabilir.",

    # Windows
    "Stop Store apps from running in the background": "Mağaza uygulamalarının arka planda çalışmasını durdur",
    "Blocks background work of Store apps by policy.":
        "Mağaza uygulamalarının arka plan çalışmasını ilkeyle engeller.",
    "Store apps such as mail or chat show notifications only while they are open.":
        "Posta ve sohbet gibi mağaza uygulamaları yalnızca açıkken bildirim gösterir.",
    "Turn off Widgets": "Pencere öğelerini kapat",
    "Disables the Widgets board and its background process by policy.":
        "Pencere öğeleri panosunu ve arka plan işlemini ilkeyle kapatır.",
    "News and weather on the taskbar are no longer available.": "Görev çubuğundaki haber ve hava durumu kalkar.",
    "Turn off Windows Copilot": "Windows Copilot'ı kapat",
    "Disables the built-in Copilot panel by policy. The separate Copilot app is under Apps.":
        "Yerleşik Copilot panelini ilkeyle kapatır. Ayrı Copilot uygulaması Uygulamalar bölümündedir.",
    "The Copilot panel no longer opens. Newer Windows versions may ignore this policy.":
        "Copilot paneli açılmaz. Yeni Windows sürümleri bu ilkeyi dikkate almayabilir.",
    "Stop Edge from running in the background": "Edge'in arka planda çalışmasını durdur",
    "Turns off Startup boost and background mode of Microsoft Edge by policy.":
        "Microsoft Edge'in Başlangıç artırma ve arka plan modunu ilkeyle kapatır.",
    "Edge uses no memory while it is closed.": "Edge kapalıyken bellek kullanmaz.",
    "Edge opens a little slower and shows that it is managed by an organization.":
        "Edge biraz daha yavaş açılır ve bir kuruluş tarafından yönetildiğini gösterir.",
    "Turn off Enhance pointer precision": "İşaretçi duyarlılığını artır seçeneğini kapat",
    "Turns off mouse acceleration, so the same hand movement always moves the pointer the same distance.":
        "Fare ivmesini kapatır; aynı el hareketi işaretçiyi hep aynı mesafede oynatır.",
    "Consistent aim in games that do not use raw input.": "Ham giriş kullanmayan oyunlarda tutarlı nişan.",
    "The pointer feels different at first.": "İşaretçi ilk başta farklı hissettirir.",
    "Reduce animations and transparency": "Animasyonları ve saydamlığı azalt",
    "Turns off window and taskbar animations and the transparency effect.":
        "Pencere ve görev çubuğu animasyonlarını ve saydamlık efektini kapatır.",
    "Windows feels quicker. " + _NO_FPS: "Windows daha hızlı hissettirir. " + _NO_FPS_TR,
    "Use the classic context menu": "Klasik sağ tık menüsünü kullan",
    "Shows the full right-click menu directly on Windows 11.":
        "Windows 11'de tam sağ tık menüsünü doğrudan gösterir.",
    "One click less. " + _NO_FPS: "Bir tıklama eksilir. " + _NO_FPS_TR,
    "Show file name extensions": "Dosya adı uzantılarını göster",
    "Shows endings such as .exe and .txt in Explorer.": "Gezgin'de .exe ve .txt gibi uzantıları gösterir.",
    "Makes disguised files easier to spot. " + _NO_FPS: "Kılık değiştirmiş dosyalar kolay fark edilir. " + _NO_FPS_TR,
    "Stop automatic Store app updates": "Mağaza uygulamalarının otomatik güncellenmesini durdur",
    "Store apps update only when you do it yourself.":
        "Mağaza uygulamaları yalnızca siz güncellediğinizde güncellenir.",
    "No app downloads while you play.": "Oyun sırasında uygulama indirilmez.",
    "Apps, including security fixes for them, stay old until you update them.":
        "Siz güncelleyene kadar uygulamalar ve güvenlik düzeltmeleri eski kalır.",
    "Turn off web results in Start": "Başlat'taki web sonuçlarını kapat",
    "Start searches only apps, settings and files on this computer.":
        "Başlat yalnızca bu bilgisayardaki uygulama, ayar ve dosyaları arar.",
    "Web suggestions no longer appear in Start.": "Başlat'ta web önerileri görünmez.",

    # Appearance
    "Use a dark theme with black accents": "Siyah vurgulu koyu tema kullan",
    "Turns on dark mode and sets a near-black accent colour.":
        "Koyu modu açar ve vurgu rengini siyaha yakın bir tona ayarlar.",
    "Use a plain black desktop background": "Düz siyah masaüstü arka planı kullan",
    "Removes the wallpaper and sets the background colour to black.":
        "Duvar kâğıdını kaldırır ve arka plan rengini siyah yapar.",
    "Use a plain sign-in screen": "Sade oturum açma ekranı kullan",
    "Shows a solid colour instead of the picture and blur on the sign-in screen.":
        "Oturum açma ekranında resim ve bulanıklık yerine düz renk gösterir.",

    # Network
    "Turn off network adapter power saving": "Ağ bağdaştırıcısının güç tasarrufunu kapat",
    "Turns off energy-efficient Ethernet, similar driver options and wake-up on physical adapters. Only options the "
    "driver already offers are changed.":
        "Fiziksel bağdaştırıcılarda enerji verimli Ethernet'i, benzer sürücü seçeneklerini ve uyandırmayı kapatır. "
        "Yalnızca sürücünün zaten sunduğu seçenekler değişir.",
    "Avoids wake-up delays and rare link drops. It does not shorten the route to a game server.":
        "Uyanma gecikmesini ve seyrek bağlantı kopmalarını önler. Oyun sunucusuna giden yolu kısaltmaz.",
    "Slightly higher power use. Wake-on-LAN stops working.":
        "Güç tüketimi biraz artar. Ağ üzerinden uyandırma (Wake-on-LAN) çalışmaz.",
    "Do not share updates with other computers": "Güncellemeleri diğer bilgisayarlarla paylaşma",
    "Updates still arrive from Microsoft. Only exchanging them with other computers is turned off.":
        "Güncellemeler Microsoft'tan gelmeye devam eder. Yalnızca diğer bilgisayarlarla alışveriş kapanır.",
    "No upload traffic for updates while you play.": "Oyun sırasında güncelleme yüklemesi yapılmaz.",
    "Several computers at home each download updates themselves.":
        "Evdeki her bilgisayar güncellemeleri kendisi indirir.",
    "Prefer IPv4 over IPv6": "IPv6 yerine IPv4'ü tercih et",
    "Uses Microsoft's supported setting. IPv6 stays available.":
        "Microsoft'un desteklediği ayarı kullanır. IPv6 kullanılabilir kalır.",
    "Helps only if your IPv6 route is slower than IPv4.": "Yalnızca IPv6 yolunuz IPv4'ten yavaşsa işe yarar.",
    "Can be slower if your IPv6 route is the better one.": "IPv6 yolunuz daha iyiyse bağlantı yavaşlayabilir.",
    "Send TCP acknowledgements at once": "TCP onaylarını beklemeden gönder",
    "Turns off delayed acknowledgement and Nagle's algorithm on active adapters.":
        "Etkin bağdaştırıcılarda gecikmeli onayı ve Nagle algoritmasını kapatır.",
    "Can lower delay in games that use TCP. Most shooters use UDP and are not affected.":
        "TCP kullanan oyunlarda gecikmeyi azaltabilir. Nişancı oyunlarının çoğu UDP kullanır ve etkilenmez.",
    "More small packets. Downloads may be slightly slower.":
        "Küçük paket sayısı artar. İndirmeler biraz yavaşlayabilir.",

    # Privacy
    "Turn off suggestions and ads in Windows": "Windows'taki önerileri ve reklamları kapat",
    "Stops tips, suggested apps, automatic installation of promoted apps and setup reminders.":
        "İpuçlarını, uygulama önerilerini, tanıtılan uygulamaların kendiliğinden kurulmasını ve kurulum "
        "hatırlatmalarını durdurur.",
    "Windows no longer shows tips.": "Windows artık ipucu göstermez.",
    "Turn off advertising ID and tailored experiences": "Reklam kimliğini ve kişiselleştirilmiş deneyimleri kapat",
    "Stops apps and Windows from using activity data for personalised ads and offers.":
        "Uygulamaların ve Windows'un etkinlik verilerini kişisel reklam ve teklifler için kullanmasını durdurur.",
    "Ads and tips become generic.": "Reklamlar ve ipuçları genel hale gelir.",
    "Send only required diagnostic data": "Yalnızca gerekli tanılama verilerini gönder",
    "Limits Windows diagnostic data to the required level by policy.":
        "Windows tanılama verilerini ilkeyle gerekli düzeyle sınırlar.",
    "Windows Settings shows that this is managed by an organization. Insider builds need optional data.":
        "Windows Ayarları bunun bir kuruluş tarafından yönetildiğini gösterir. Insider sürümleri isteğe bağlı veri ister.",
    "Turn off Recall snapshots": "Recall anlık görüntülerini kapat",
    "Blocks saving of screen snapshots by policy on Copilot+ PCs.":
        "Copilot+ bilgisayarlarda ekran görüntülerinin kaydedilmesini ilkeyle engeller.",
    "Recall can no longer search earlier activity.": "Recall önceki etkinliklerde arama yapamaz.",

    # Security
    "Turn on Memory Integrity": "Bellek Bütünlüğü'nü aç",
    "Turns on hypervisor-protected code integrity (HVCI). This is a security setting.":
        "Hiper yönetici korumalı kod bütünlüğünü (HVCI) açar. Bu bir güvenlik ayarıdır.",
    "Stronger protection against harmful drivers. Some anti-cheat systems require it.":
        "Zararlı sürücülere karşı daha güçlü koruma. Bazı hile önleme sistemleri bunu ister.",
    "It can lower game performance. Old drivers may stop working.":
        "Oyun performansını düşürebilir. Eski sürücüler çalışmayabilir.",
    "Turn off Remote Assistance": "Uzaktan Yardım'ı kapat",
    "Others can no longer be invited to control this computer with this old feature.":
        "Bu eski özellikle başkaları bilgisayarı yönetmeye davet edilemez.",
    "One entry point less. " + _NO_FPS: "Bir giriş noktası eksilir. " + _NO_FPS_TR,
    "Remote Assistance invitations stop working. Quick Assist is separate.":
        "Uzaktan Yardım davetleri çalışmaz. Hızlı Yardım ayrı bir uygulamadır.",

    # Graphics
    "Use message-signaled interrupts for graphics cards": "Ekran kartlarında ileti tabanlı kesme (MSI) kullan",
    "Sets MSI mode for display adapters. Current drivers usually choose this themselves.":
        "Ekran kartlarında MSI modunu ayarlar. Güncel sürücüler bunu genellikle kendisi seçer.",
    "Can lower interrupt delay on older drivers.": "Eski sürücülerde kesme gecikmesini azaltabilir.",
    "If a driver does not support it, the screen may stay black until you undo it in safe mode.":
        "Sürücü desteklemiyorsa, güvenli modda geri alana kadar ekran siyah kalabilir.",
    "Keep NVIDIA cards at full clock speed": "NVIDIA kartını tam saat hızında tut",
    "Turns off dynamic performance states. NVIDIA does not document this value.":
        "Dinamik performans durumlarını kapatır. NVIDIA bu değeri belgelemez.",
    "Can remove clock changes in light games. No controlled FPS measurement was found.":
        "Hafif oyunlardaki saat hızı değişimlerini önleyebilir. Kontrollü bir FPS ölçümü bulunamadı.",
    "Much higher idle power use, heat and fan noise.": "Boştayken güç tüketimi, ısı ve fan sesi çok artar.",
    "Install Visual C++ runtimes": "Visual C++ çalışma kitaplıklarını yükle",
    "Installs the missing 2005 to 2022 runtimes from Microsoft through winget.":
        "Eksik olan 2005-2022 kitaplıklarını winget ile Microsoft'tan yükler.",
    "Older games start without missing DLL errors. " + _NO_FPS:
        "Eski oyunlar eksik DLL hatası vermeden açılır. " + _NO_FPS_TR,
    "Downloads files and accepts the Microsoft licence terms. The oldest versions no longer get updates.":
        "Dosya indirir ve Microsoft lisans koşullarını kabul eder. En eski sürümler artık güncellenmiyor.",

    # Games
    "Let timer requests apply system-wide": "Zamanlayıcı isteklerini sistem geneline uygula",
    "Restores the older behaviour in which one program's timer resolution applies to all. Tools such as ISLC need "
    "this on Windows 11 to affect a game.":
        "Bir programın zamanlayıcı çözünürlüğünün herkese uygulandığı eski davranışı geri getirir. ISLC gibi araçların "
        "Windows 11'de oyunu etkilemesi için gerekir.",
    "Steadier frame pacing in some games. Many games already set their own timer.":
        "Bazı oyunlarda daha düzenli kare aralığı. Birçok oyun zamanlayıcısını zaten kendisi ayarlar.",
    "Reserve less processor time for background work": "Arka plan işleri için daha az işlemci süresi ayır",
    "Sets SystemResponsiveness to 10%, the lowest value Windows honours. The default is 20%.":
        "SystemResponsiveness değerini Windows'un uyduğu en düşük değer olan %10'a ayarlar. Varsayılan %20'dir.",
    "Can help games that use the multimedia scheduler. The effect is usually small.":
        "Çoklu ortam zamanlayıcısını kullanan oyunlara yardımcı olabilir. Etkisi genellikle küçüktür.",
    "Background work may take longer under full load.": "Tam yükte arka plan işleri uzayabilir.",
    "Start Counter-Strike 2 with high priority": "Counter-Strike 2'yi yüksek öncelikle başlat",
    "Windows starts cs2.exe with high processor priority. No other program is needed.":
        "Windows cs2.exe'yi yüksek işlemci önceliğiyle başlatır. Başka program gerekmez.",
    "Can help when background programs load the processor.":
        "Arka plan programları işlemciyi yoruyorsa yardımcı olabilir.",
    "May cause stutter on processors with few cores. Do not combine it with a Process Lasso rule.":
        "Az çekirdekli işlemcilerde takılmaya yol açabilir. Process Lasso kuralıyla birlikte kullanmayın.",
    "Turn off Game Bar recording": "Game Bar kaydını kapat",
    "Turns off background recording and the controller shortcut of Xbox Game Bar.":
        "Xbox Game Bar'ın arka plan kaydını ve oyun kolu kısayolunu kapatır.",
    "Less work for the graphics card if recording was on.": "Kayıt açıksa ekran kartının yükü azalır.",
    "Clips and screenshots with Game Bar stop working.": "Game Bar ile klip ve ekran görüntüsü alınamaz.",
    "Keep the full mouse rate for background windows": "Arka plan pencerelerinde tam fare hızını koru",
    "Windows 11 limits raw mouse input for programs in the background. This turns the limit off.":
        "Windows 11 arka plandaki programların ham fare girişini sınırlar. Bu ayar sınırı kaldırır.",
    "Useful for overlays and streaming tools that read the mouse.":
        "Fareyi okuyan ekran katmanları ve yayın araçları için yararlıdır.",
    "A very fast mouse can load the processor more.": "Çok hızlı bir fare işlemciyi daha fazla yorabilir.",
    "Turn off the Sticky Keys shortcuts": "Yapışkan Tuşlar kısayollarını kapat",
    "Pressing Shift five times no longer opens a prompt. The features stay available in Windows Settings.":
        "Shift tuşuna beş kez basmak artık pencere açmaz. Özellikler Windows Ayarları'nda kalır.",
    "No prompt in the middle of a game.": "Oyunun ortasında pencere açılmaz.",
    "Accessibility features must be turned on in Windows Settings.":
        "Erişilebilirlik özelliklerini Windows Ayarları'ndan açmanız gerekir.",

    # Apps
    "Remove app": "Uygulamayı kaldır",
    "Removes the app for the current user only.": "Uygulamayı yalnızca bu kullanıcı için kaldırır.",
    "Frees space and removes its background activity.": "Yer açar ve arka plan etkinliğini kaldırır.",
    "You can install it again from Microsoft Store. App data on this computer is deleted.":
        "Microsoft Store'dan yeniden yükleyebilirsiniz. Bu bilgisayardaki uygulama verileri silinir.",
    "Ryzen X3D processors with two chiplets need Game Bar to choose the right cores. Keep it on those.":
        "Çift yongalı Ryzen X3D işlemciler doğru çekirdekleri seçmek için Game Bar'a ihtiyaç duyar. Onlarda kaldırmayın.",
    "Stop Game Bar link prompts": "Game Bar bağlantı uyarılarını durdur",
    "Prevents the app search window that some games open after Game Bar is removed.":
        "Game Bar kaldırıldıktan sonra bazı oyunların açtığı uygulama arama penceresini önler.",
    "No prompt when a game starts.": "Oyun açılırken pencere çıkmaz.",
    "Select this only if you removed Game Bar.": "Bunu yalnızca Game Bar'ı kaldırdıysanız seçin.",

    # Separate consent
    "Turn off Memory Integrity": "Bellek Bütünlüğü'nü kapat",
    "Turns off hypervisor-protected code integrity (HVCI).":
        "Hiper yönetici korumalı kod bütünlüğünü (HVCI) kapatır.",
    "Microsoft names this as an option for more game performance. The gain varies by processor and game.":
        "Microsoft bunu oyun performansını artırma seçeneği olarak anar. Kazanç işlemciye ve oyuna göre değişir.",
    _WEAKER + "Harmful drivers are blocked less well, and some anti-cheat systems refuse to start.":
        _WEAKER_TR + "Zararlı sürücüler daha zor engellenir ve bazı hile önleme sistemleri başlamaz.",
    "Turn off system-wide exploit mitigations": "Sistem genelindeki açık azaltma önlemlerini kapat",
    "Turns off kernel options such as Control Flow Guard for all programs.":
        "Control Flow Guard gibi çekirdek seçeneklerini tüm programlar için kapatır.",
    "Older processors may gain a little speed. No reliable measurement was found.":
        "Eski işlemciler biraz hızlanabilir. Güvenilir bir ölçüm bulunamadı.",
    _WEAKER + "Attacks on browsers and games become easier. Some anti-cheat systems refuse to start.":
        _WEAKER_TR + "Tarayıcılara ve oyunlara saldırmak kolaylaşır. Bazı hile önleme sistemleri başlamaz.",
    "Turn off LSA protection": "LSA korumasını kapat",
    "Removes the extra protection of the process that holds passwords.":
        "Parolaları tutan işlemin ek korumasını kaldırır.",
    _WEAKER + "Malware can read sign-in data more easily. A firmware lock may keep it on.":
        _WEAKER_TR + "Kötü amaçlı yazılımlar oturum bilgilerini daha kolay okur. Bellenim kilidi korumayı açık tutabilir.",
    "Turn off the vulnerable driver blocklist": "Güvenlik açığı olan sürücü engel listesini kapat",
    "Lets Windows load drivers that Microsoft blocks as exploitable.":
        "Microsoft'un kötüye kullanılabilir diye engellediği sürücülerin yüklenmesine izin verir.",
    "Only useful for an old tool that needs a blocked driver. " + _NO_FPS:
        "Yalnızca engellenen bir sürücüye ihtiyaç duyan eski bir araç için yararlıdır. " + _NO_FPS_TR,
    _WEAKER + "Attackers use exactly these drivers.": _WEAKER_TR + "Saldırganlar tam olarak bu sürücüleri kullanır.",
    "Turn off SmartScreen": "SmartScreen'i kapat",
    "Turns off the check of downloaded programs and of web pages in Edge.":
        "İndirilen programların ve Edge'deki web sayfalarının denetimini kapatır.",
    "No warning when unknown programs start. " + _NO_FPS:
        "Bilinmeyen programlar açılırken uyarı çıkmaz. " + _NO_FPS_TR,
    _WEAKER + "Harmful downloads start without a warning.":
        _WEAKER_TR + "Zararlı indirmeler uyarı vermeden çalışır.",
    "Turn off Defender cloud protection": "Defender bulut korumasını kapat",
    "Stops cloud checks and the sending of sample files. Real-time protection stays on.":
        "Bulut denetimini ve örnek dosya gönderimini durdurur. Gerçek zamanlı koruma açık kalır.",
    "No file samples leave the computer. " + _NO_FPS: "Bilgisayardan örnek dosya gönderilmez. " + _NO_FPS_TR,
    _WEAKER + "New threats are found later. Tamper Protection may refuse this change.":
        _WEAKER_TR + "Yeni tehditler daha geç bulunur. Kurcalama Koruması bu değişikliği reddedebilir.",
    "Allow potentially unwanted apps": "İstenmeyebilecek uygulamalara izin ver",
    "Defender no longer blocks adware and similar programs. Real-time protection stays on.":
        "Defender reklam yazılımlarını ve benzerlerini engellemez. Gerçek zamanlı koruma açık kalır.",
    "Avoids false alarms for some tools. " + _NO_FPS: "Bazı araçlardaki yanlış alarmları önler. " + _NO_FPS_TR,
    _WEAKER + "Adware can be installed without a warning. Tamper Protection may refuse this change.":
        _WEAKER_TR + "Reklam yazılımları uyarı vermeden kurulabilir. Kurcalama Koruması bu değişikliği reddedebilir.",
    "Turn off scheduled Defender scans": "Zamanlanmış Defender taramalarını kapat",
    "Turns off Defender's scheduled scan and maintenance tasks. Real-time protection stays on.":
        "Defender'ın zamanlanmış tarama ve bakım görevlerini kapatır. Gerçek zamanlı koruma açık kalır.",
    "No scan starts while you play.": "Oyun sırasında tarama başlamaz.",
    _WEAKER + "Files that are never opened are no longer scanned. Start scans yourself.":
        _WEAKER_TR + "Hiç açılmayan dosyalar taranmaz. Taramaları kendiniz başlatın.",
    "Turn off Defender notices that need no action": "Defender'ın işlem gerektirmeyen bildirimlerini kapat",
    "Hides summaries and recommendations by policy. Critical alerts stay on.":
        "Özetleri ve önerileri ilkeyle gizler. Kritik uyarılar açık kalır.",
    _WEAKER + "You may miss useful recommendations.": _WEAKER_TR + "Yararlı önerileri kaçırabilirsiniz.",
    "Use only IPv4 on all adapters": "Tüm bağdaştırıcılarda yalnızca IPv4 kullan",
    "Turns off IPv6, file and printer sharing, QoS and discovery on every adapter.":
        "Her bağdaştırıcıda IPv6'yı, dosya ve yazıcı paylaşımını, QoS'u ve bulmayı kapatır.",
    "No lower ping was shown. It can work around a faulty IPv6 connection.":
        "Pingi düşürdüğü gösterilmedi. Bozuk bir IPv6 bağlantısını aşmaya yarayabilir.",
    "Microsoft advises against this. Shared folders and printers stop working. Prefer IPv4 is the safer choice.":
        "Microsoft bunu önermez. Paylaşılan klasörler ve yazıcılar çalışmaz. IPv4'ü tercih etmek daha güvenlidir.",
    "Remove all preinstalled Store apps on the list": "Listedeki tüm hazır mağaza uygulamalarını kaldır",
    "Removes every app under Apps and also Media Player, Camera, Clock, Sound Recorder and similar apps for this "
    "user. Microsoft Store, Snipping Tool, Notepad, Calculator, Photos and Paint stay.":
        "Uygulamalar bölümündekilerin tümünü, ayrıca Medya Oynatıcı, Kamera, Saat, Ses Kaydedici ve benzerlerini bu "
        "kullanıcı için kaldırır. Microsoft Store, Ekran Alıntısı Aracı, Not Defteri, Hesap Makinesi, Fotoğraflar ve "
        "Paint kalır.",
    "Frees space and removes background activity.": "Yer açar ve arka plan etkinliğini kaldırır.",
    "App data is deleted. You must install each app again from Microsoft Store.":
        "Uygulama verileri silinir. Her uygulamayı Microsoft Store'dan yeniden yüklemeniz gerekir.",
    "Uninstall Microsoft Edge": "Microsoft Edge'i kaldır",
    "Frees space. " + _NO_FPS: "Yer açar. " + _NO_FPS_TR,
    "Links from Windows may stop working, and Windows Update can bring Edge back. Outside the European Economic Area "
    "Windows usually refuses.":
        "Windows'taki bağlantılar açılmayabilir ve Windows Update, Edge'i geri getirebilir. Avrupa Ekonomik Alanı "
        "dışında Windows genellikle izin vermez.",

    # Guides
    "Steps for other programs and for settings that Windows does not let an app change safely. FearlessBoost does not "
    "install or control these programs.":
        "Başka programlar ve bir uygulamanın güvenle değiştiremeyeceği Windows ayarları için adımlar. FearlessBoost bu "
        "programları kurmaz ve yönetmez.",
    "ISLC (Intelligent Standby List Cleaner)": "ISLC (bekleme listesi temizleyici)",
    "Empties the standby memory list when free memory runs low. Useful only if games stutter while memory is almost "
    "full.":
        "Boş bellek azaldığında bekleme listesini boşaltır. Yalnızca bellek neredeyse doluyken oyunlar takılıyorsa "
        "yararlıdır.",
    "Download ISLC from its author, Wagnardsoft.": "ISLC'yi geliştiricisi Wagnardsoft'tan indirin.",
    "Set 'The list size is at least' to {limit} MB.": "'The list size is at least' değerini {limit} MB yapın.",
    "Set 'Free memory is lower than' to {limit} MB.": "'Free memory is lower than' değerini {limit} MB yapın.",
    "Turn on 'Enable custom timer resolution' and enter 0.5000 as the wanted resolution. On some computers a value "
    "near 0.5060 is steadier, so measure both.":
        "'Enable custom timer resolution' seçeneğini açın ve istenen çözünürlüğe 0.5000 yazın. Bazı bilgisayarlarda "
        "0.5060'a yakın bir değer daha kararlıdır, ikisini de ölçün.",
    "Turn on 'Start ISLC minimized and auto-Start monitoring' and 'Launch ISLC on user logon'.":
        "'Start ISLC minimized and auto-Start monitoring' ve 'Launch ISLC on user logon' seçeneklerini açın.",
    "Press Start.": "Start düğmesine basın.",
    "On Windows 11 the timer value reaches games only after 'Let timer requests apply system-wide' is on. The memory "
    "limits are community values; the author's default of 1024 MB empties the list less often.":
        "Windows 11'de zamanlayıcı değeri oyunlara ancak 'Zamanlayıcı isteklerini sistem geneline uygula' açıkken "
        "ulaşır. Bellek sınırları topluluk değerleridir; geliştiricinin 1024 MB varsayılanı listeyi daha seyrek boşaltır.",
    "Open the ISLC page": "ISLC sayfasını aç",
    "Process Lasso for Counter-Strike 2": "Counter-Strike 2 için Process Lasso",
    "Options > Power: choose Bitsum Highest Performance as the active power profile.":
        "Options > Power: etkin güç profili olarak Bitsum Highest Performance seçin.",
    "CPU Priority: Always > High.": "CPU Priority: Always > High.",
    "Windows Dynamic Thread Priority Boosts: on.": "Windows Dynamic Thread Priority Boosts: açık.",
    "CPU Affinity: Always > everything except CPU 0.": "CPU Affinity: Always > CPU 0 dışındakilerin tümü.",
    "I/O Priority: Always > High.": "I/O Priority: Always > High.",
    "GPU Priority: Always > Normal.": "GPU Priority: Always > Normal.",
    "Memory Priority: Always > Normal.": "Memory Priority: Always > Normal.",
    "Efficiency Mode: Always > Off.": "Efficiency Mode: Always > Off.",
    "Performance profile (boost): Always > On.": "Performans profili (boost): Always > On.",
    "Power Profile: Always > Bitsum Highest Performance.": "Power Profile: Always > Bitsum Highest Performance.",
    "Open the Process Lasso page": "Process Lasso sayfasını aç",
    "Graphics settings in Windows": "Windows grafik ayarları",
    "Windows sets these values together with the graphics driver.":
        "Windows bu değerleri ekran kartı sürücüsüyle birlikte ayarlar.",
    "Turn on 'Optimizations for windowed games' for DirectX 10 and 11 games.":
        "DirectX 10 ve 11 oyunları için 'Pencereli oyunlar için iyileştirmeler' seçeneğini açın.",
    "Test 'Hardware-accelerated GPU scheduling' on and off. Frame generation needs it on.":
        "'Donanım hızlandırmalı GPU zamanlaması' seçeneğini açık ve kapalı deneyin. Kare üretimi açık olmasını ister.",
    "Turn on variable refresh rate if your monitor supports it.":
        "Monitörünüz destekliyorsa değişken yenileme hızını açın.",
    "Open graphics settings": "Grafik ayarlarını aç",
    "DirectX 9 files for older games": "Eski oyunlar için DirectX 9 dosyaları",
    "Needed only if an older game reports a missing d3dx9 or xinput file.":
        "Yalnızca eski bir oyun d3dx9 veya xinput dosyasının eksik olduğunu bildirirse gerekir.",
    "Download the DirectX End-User Runtime Web Installer from Microsoft.":
        "Microsoft'tan DirectX End-User Runtime Web Installer'ı indirin.",
    "Clear the Bing Bar option if it is offered, then finish the setup.":
        "Bing Bar seçeneği çıkarsa işaretini kaldırın ve kurulumu tamamlayın.",
    "Open the Microsoft download page": "Microsoft indirme sayfasını aç",
    "Monitor refresh rate": "Monitör yenileme hızı",
    "Windows sometimes keeps a new monitor at 60 Hz.": "Windows bazen yeni bir monitörü 60 Hz'de bırakır.",
    "Open advanced display settings.": "Gelişmiş ekran ayarlarını açın.",
    "Choose the highest refresh rate of your monitor.": "Monitörünüzün en yüksek yenileme hızını seçin.",
    "Open advanced display settings": "Gelişmiş ekran ayarlarını aç",
    "Lower delay under load": "Yük altında gecikmeyi azaltma",
    "Delay that rises while someone downloads comes from full queues in the router. No Windows setting fixes this.":
        "Biri indirme yaparken artan gecikme, modemdeki dolan kuyruklardan gelir. Bunu hiçbir Windows ayarı düzeltmez.",
    "Use a cable for the test. Wi-Fi adds its own delay.": "Testi kabloyla yapın. Wi-Fi kendi gecikmesini ekler.",
    "Measure latency with Network Check, then again during a large download.":
        "Gecikmeyi Ağ testi ile ölçün, sonra büyük bir indirme sırasında yeniden ölçün.",
    "If it rises a lot, turn on SQM (fq_codel or CAKE) in the router and set about 90% of your measured speed.":
        "Çok artıyorsa modemde SQM'yi (fq_codel veya CAKE) açın ve ölçtüğünüz hızın yaklaşık %90'ını girin.",
    "Measure again. For games, test the address of the game server, not a speed test server.":
        "Yeniden ölçün. Oyun için hız testi sunucusunu değil, oyun sunucusunun adresini test edin.",
    "Changing the DNS server does not lower the ping in a game.": "DNS sunucusunu değiştirmek oyundaki pingi düşürmez.",
    "Open the OpenWrt SQM guide": "OpenWrt SQM kılavuzunu aç",
    "Notepad, Store and account picture": "Not Defteri, Store ve hesap resmi",
    "These settings are stored in private app files, so change them in the app itself.":
        "Bu ayarlar uygulamaların özel dosyalarında tutulur, bu yüzden uygulamanın içinden değiştirin.",
    "Notepad > Settings: turn off session restore, spell check, autocorrect and Copilot as you like.":
        "Not Defteri > Ayarlar: oturum geri yükleme, yazım denetimi, otomatik düzeltme ve Copilot'ı isteğinize göre "
        "kapatın.",
    "Microsoft Store > profile picture > Settings: turn off video autoplay and personalised experiences.":
        "Microsoft Store > profil resmi > Ayarlar: video otomatik oynatmayı ve kişiselleştirilmiş deneyimleri kapatın.",
    "Windows Settings > Accounts > Your info: choose a plain black picture.":
        "Windows Ayarları > Hesaplar > Bilgileriniz: düz siyah bir resim seçin.",
    "Windows Settings > Personalisation > Lock screen: choose Picture and a plain black image.":
        "Windows Ayarları > Kişiselleştirme > Kilit ekranı: Resim'i ve düz siyah bir görüntü seçin.",
    "Open lock screen settings": "Kilit ekranı ayarlarını aç",

    # Process Lasso, WebView2 and further protections
    'Install Process Lasso': "Process Lasso'yu yükle",
    "Installs Bitsum's Process Lasso through winget. It keeps per-game rules for priority, processor cores and power plan.":
        "Bitsum'un Process Lasso programını winget ile yükler. Oyun başına öncelik, işlemci çekirdeği ve güç planı kuralları tutar.",
    'Keeps game rules in force and holds back busy background programs.':
        'Oyun kurallarını sürekli uygular ve yoğun arka plan programlarını geri planda tutar.',
    "Another company's program that starts with Windows. You accept its licence terms.":
        'Windows ile açılan başka bir şirketin programıdır. Lisans koşullarını kabul etmiş olursunuz.',
    'Set Process Lasso rules for Counter-Strike 2': 'Counter-Strike 2 için Process Lasso kurallarını ayarla',
    'Sets high processor and I/O priority, leaves out processor 0, turns off efficiency mode and uses the Bitsum Highest Performance plan. Rules for other programs stay as they are. Process Lasso must be installed.':
        "Yüksek işlemci ve G/Ç önceliği verir, işlemci 0'ı dışarıda bırakır, verimlilik modunu kapatır ve Bitsum Highest Performance planını kullanır. Diğer programların kuralları değişmez. Process Lasso yüklü olmalıdır.",
    'Can give steadier frame times when background programs are busy. The effect varies by system.':
        'Arka plan programları yoğunken kare sürelerini düzenleyebilir. Etkisi sisteme göre değişir.',
    'Exit Process Lasso from its tray icon first. If you see stutter or crashes, undo this.':
        "Önce Process Lasso'dan görev çubuğu simgesiyle çıkın. Takılma veya çökme görürseniz geri alın.",
    'Process Lasso is open. Exit it from its tray icon and try again.':
        'Process Lasso açık. Görev çubuğu simgesinden çıkıp yeniden deneyin.',
    'Uninstall Microsoft Edge WebView2': "Microsoft Edge WebView2'yi kaldır",
    'Removes the component that many apps use to show web content.':
        'Birçok uygulamanın web içeriği göstermek için kullandığı bileşeni kaldırır.',
    'Apps such as Teams, Outlook, Widgets and some game launchers may stop opening. To bring it back, install the WebView2 Runtime from Microsoft again.':
        "Teams, Outlook, Pencere öğeleri ve bazı oyun başlatıcıları açılmayabilir. Geri getirmek için WebView2 Runtime'ı Microsoft'tan yeniden yükleyin.",
    "Runs Edge's own uninstaller. WebView2 is a separate choice.":
        "Edge'in kendi kaldırıcısını çalıştırır. WebView2 ayrı bir seçimdir.",
    'Turn off Defender real-time protection': 'Defender gerçek zamanlı korumasını kapat',
    'Defender no longer checks files when they are opened.': 'Defender açılan dosyaları denetlemez.',
    'Can shorten loading times when many files are read. Windows may turn it on again by itself.':
        'Çok dosya okunurken yükleme süresini kısaltabilir. Windows korumayı kendiliğinden yeniden açabilir.',
    _WEAKER + 'Viruses run without being checked. Tamper Protection refuses this change until you turn it off in Windows Security yourself.':
        _WEAKER_TR + "Virüsler denetlenmeden çalışır. Kurcalama Koruması'nı Windows Güvenliği'nden kendiniz kapatmadıkça bu değişiklik reddedilir.",
    'Turn off Windows Firewall': "Windows Güvenlik Duvarı'nı kapat",
    'Turns off the firewall for domain, private and public networks.':
        'Etki alanı, özel ve ortak ağlar için güvenlik duvarını kapatır.',
    'Only useful to find out whether the firewall blocks a game. ' + _NO_FPS:
        'Yalnızca güvenlik duvarının bir oyunu engelleyip engellemediğini anlamak için yararlıdır. ' + _NO_FPS_TR,
    _WEAKER + 'Other devices on the network can reach open services. Turn it on again after the test.':
        _WEAKER_TR + 'Ağdaki diğer aygıtlar açık hizmetlere erişebilir. Denemeden sonra yeniden açın.',
    'Install Windows updates only by hand': 'Windows güncellemelerini yalnızca elle yükle',
    'Turns off automatic updates by policy. You can still check for updates in Windows Settings.':
        "Otomatik güncellemeleri ilkeyle kapatır. Windows Ayarları'ndan güncellemeleri yine denetleyebilirsiniz.",
    'No update download or restart while you play.': 'Oyun sırasında güncelleme indirilmez ve yeniden başlatma olmaz.',
    _WEAKER + 'Security holes stay open until you install updates yourself.':
        _WEAKER_TR + 'Güncellemeleri kendiniz yükleyene kadar güvenlik açıkları açık kalır.',
    'Turn off User Account Control': "Kullanıcı Hesabı Denetimi'ni kapat",
    'Programs get administrator rights without asking.': 'Programlar sormadan yönetici izni alır.',
    'No permission prompts. ' + _NO_FPS: 'İzin penceresi çıkmaz. ' + _NO_FPS_TR,
    _WEAKER + 'Malware gets full access at once. Some Store apps may not start.':
        _WEAKER_TR + 'Kötü amaçlı yazılımlar doğrudan tam erişim kazanır. Bazı mağaza uygulamaları açılmayabilir.',
    'Turn off Spectre and Meltdown protection': 'Spectre ve Meltdown korumasını kapat',
    "Turns off Windows' protection against data leaks through the processor.":
        "Windows'un işlemci üzerinden veri sızmasına karşı korumasını kapatır.",
    'Older processors may gain speed. Newer ones gain little or nothing.':
        'Eski işlemciler hızlanabilir. Yenilerde kazanç çok azdır veya yoktur.',
    _WEAKER + 'Programs and web pages may read data of other programs.':
        _WEAKER_TR + 'Programlar ve web sayfaları başka programların verilerini okuyabilir.',
    'Turn off Data Execution Prevention': "Veri Yürütme Engellemesi'ni (DEP) kapat",
    'Changes the Windows boot option nx to AlwaysOff.': "Windows önyükleme seçeneği nx'i AlwaysOff yapar.",
    'Only useful for very old programs that crash with it. ' + _NO_FPS:
        'Yalnızca bu koruma yüzünden çöken çok eski programlar için yararlıdır. ' + _NO_FPS_TR,
    _WEAKER + 'Many anti-cheat systems refuse to start. With BitLocker, Windows may ask for the recovery key at the next start.':
        _WEAKER_TR + 'Birçok hile önleme sistemi başlamaz. BitLocker açıksa Windows sonraki açılışta kurtarma anahtarı isteyebilir.',
    'FearlessBoost can install Process Lasso and set these rules: see Games under Reviewed settings. To set them by hand, start the game, right-click cs2.exe and choose:':
        "FearlessBoost, Process Lasso'yu yükleyip bu kuralları ayarlayabilir: İncelenmiş ayarlar'da Oyunlar bölümüne bakın. Elle ayarlamak için oyunu açın, cs2.exe'ye sağ tıklayın ve seçin:",
    'Keep all processors for the game if yours has fewer than 8 logical processors.':
        "Bilgisayarınızda 8'den az mantıksal işlemci varsa hepsini oyuna bırakın.",
    'Tamper Protection': 'Kurcalama Koruması',
    'Windows protects Defender settings from other programs. FearlessBoost does not bypass this. Only you can turn it off.':
        'Windows, Defender ayarlarını diğer programlardan korur. FearlessBoost bunu aşmaz. Yalnızca siz kapatabilirsiniz.',
    'Open Windows Security > Virus & threat protection > Manage settings.':
        'Windows Güvenliği > Virüs ve tehdit koruması > Ayarları yönet yolunu açın.',
    'Turn off Tamper Protection, then make the Defender change under Separate consent.':
        "Kurcalama Koruması'nı kapatın, sonra Defender değişikliğini Ayrı onay gerekenler bölümünden yapın.",
    'Turn Tamper Protection on again afterwards.': "Ardından Kurcalama Koruması'nı yeniden açın.",
    'While it is off, malware can change Defender settings too.':
        'Kapalıyken kötü amaçlı yazılımlar da Defender ayarlarını değiştirebilir.',
    'Open Windows Security': "Windows Güvenliği'ni aç",
}
