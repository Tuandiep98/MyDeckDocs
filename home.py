"""The home page: the film, the decks, the tiles. Words in both languages, and their layout.

Pictures are the app's own screens (assets/vi, assets/en); assets/<lang>/film.mp4 is the film.
"""

# The Mac app is not in the Mac App Store: a release in this repo holds it, always under this name.
MAC_APP = "https://github.com/Tuandiep98/MyDeckDocs/releases/latest/download/MyDeck-Mac.zip"

MAC_VERSION, MAC_SIZE = "1.1", "7 MB"

# The iPhone app's page in the App Store. Set RELEASED once people can open it: every page then links to it.
APP_STORE = "https://apps.apple.com/app/id6851833734"
RELEASED = True

DOWN = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M12 3.5v11m0 0 4.6-4.6M12 14.5 7.4 9.9M4.5 19.5h15" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M7 4.6v14.800a1 1 0 0 0 1.5.86l12.200-7.400a1 1 0 0 0 0-1.72L8.500 3.740A1 1 0 0 0 7 4.6Z" fill="currentColor"/></svg>'

WORDS = {
    "vi": {
        "title": "MyDeck: Biến iPhone thành bàn điều khiển cho Mac",
        "description": "MyDeck biến iPhone thành bàn điều khiển cho Mac: project, cửa sổ, nhạc phim và phím tắt trong một chạm.",
        "h1": "Bàn phím thứ hai của bạn",
        "lead": "MyDeck biến iPhone thành bàn điều khiển cho Mac. Project, cửa sổ, nhạc phim và phím tắt chỉ còn một chạm.",
        "watch": "Xem phim",
        "status": f"Phiên bản {MAC_VERSION} · {MAC_SIZE} · macOS 26 trở lên", "soon": f'<a href="{APP_STORE}">Tải app iPhone trên App Store</a>' if RELEASED else "App iPhone sắp có trên App Store.", "on_phone": "Mở trang này trên Mac để tải.",
        "film": "Phim 30 giây: iPhone quét mã trên Mac để kết nối, rồi deck đổi theo việc đang làm trên Mac.",
        "sound_on": "Bật tiếng", "sound_off": "Tắt tiếng", "pause": "Tạm dừng", "play": "Phát",
        "decks_h": "Mở app nào, deck đổi theo", "decks_p": "Không cần tự đổi màn. MyDeck nhìn app đang mở trên Mac rồi đưa đúng deck lên iPhone.",
        "decks_label": "Chọn deck",
        "decks": [
            ("code", "Code", "Mở project, sắp cửa sổ, xem CPU, RAM và mức dùng AI.", "Deck Code trên iPhone: sáu project, hàng phím tắt, CPU, RAM, ổ đĩa, mức dùng AI, pin và đoạn vừa copy."),
            ("movie", "Movie", "Tua phim, chỉnh âm lượng và độ sáng, hẹn giờ tắt.", "Deck Movie trên iPhone: bìa phim, nút phát, thanh âm lượng và độ sáng."),
            ("night", "Night Code", "Tông ấm cho mắt khi bạn code sau 22 giờ, kèm đồng hồ nhắc nghỉ.", "Deck Night Code trên iPhone, giống deck Code nhưng tông màu cam ấm."),
            ("neutral", "Neutral", "App, phím tắt, nhạc và lịch cho mọi lúc còn lại.", "Deck Neutral trên iPhone: các app, phím tắt, bài đang phát và lịch."),
        ],
        "display_h": "Cho màn phụ nhỏ một việc để làm", "display_p": "Đặt một màn hình nhỏ cạnh bàn phím, MyDeck phủ kín nó bằng deck. Liếc sang là thấy nhạc đang phát, lịch, pin, CPU hay mức dùng AI, tuỳ việc bạn đang làm.",
        "display_label": "Chọn cỡ màn phụ",
        "display": [
            ("small", "Màn nhỏ", "Nhỉnh hơn iPhone một chút, đủ chỗ cho cả deck.", "Một màn hình nhỏ cạnh MacBook, hiện deck Neutral: app, bài đang phát, pin và lịch."),
            ("long", "Màn dài", "Một thanh ngang ngay dưới màn hình chính, các ô trải rộng theo chiều dài.", "Một màn hình dài và thấp đặt dưới màn hình chính, hiện deck Code: project, CPU, RAM, mức dùng AI và pin."),
        ],
        "display_more": "Không cần iPhone. Muốn bấm thì dùng chuột, app đang dùng vẫn ở trước. Không có màn phụ, deck thu thành cửa sổ nổi trong một góc.",
        "tiles_h": "Từng ô, chăm chút", "tiles_p": "Mỗi ô làm một việc và cho thấy ngay việc đó đang ra sao.",
        "tiles": {
            "player": ("Đang phát", "Bìa, tua và điều khiển nhạc phim đang mở trên Mac."),
            "agent": ("Mức dùng AI", "Đã dùng bao nhiêu, bao giờ được làm mới."),
            "clips": ("Vừa copy", "Chạm để lấy lại một đoạn bạn copy lúc nãy."),
            "battery": ("Pin", "Mac, chuột và bàn phím trên một ô."),
            "calendar": ("Lịch", "Cuộc hẹn kế tiếp, còn bao lâu nữa."),
            "terminal": ("Project", "Mở, đưa ra trước hoặc thu gọn bằng một chạm."),
            "sliders": ("Âm lượng và độ sáng", "Kéo để chỉnh. Nhấn giữ để chỉnh từng thiết bị."),
            "meters": ("CPU, RAM, ổ đĩa", "Liếc một cái là biết Mac đang bận tới đâu."),
        },
        "unlock": ("Nhìn iPhone, mở Mac", "Chạm iPhone, Face ID xác nhận, Mac tự mở khoá. Mật khẩu nằm lại trong Keychain của Mac.", "iPhone hiện Mac đang khoá, với nút Face ID và bài đang phát."),
        "edit": ("Sắp xếp theo ý bạn", "Nhấn giữ nền, rồi kéo, thêm hoặc gỡ ô như trên Màn hình chính. Lỡ tay thì hoàn tác.", "Deck Code ở chế độ sửa, mỗi ô có dấu trừ để gỡ."),
        "connect_h": "Quét một lần là xong",
        "connect": ["Mở MyDeck trên Mac. Mã QR hiện ngay lần đầu.", "Mở MyDeck trên iPhone, chạm <strong>Quét mã trên Mac</strong>.", "Hướng camera vào mã. Lần sau iPhone tự kết nối."],
        "connect_p": "Hai máy nói chuyện thẳng với nhau qua Wi-Fi của bạn, trên kết nối mã hoá. Không cần tài khoản, không qua máy chủ nào.",
        "connect_alt": "MacBook hiện mã QR của MyDeck, iPhone bên cạnh đang quét mã đó.",
        "shots_h": "MyDeck, từng màn một", "shots_label": "Ảnh màn hình, cuộn ngang để xem thêm",
        "shots": {"code": "Biến iPhone thành bàn điều khiển Mac", "lock": "Mở khoá Mac bằng Face ID", "movie": "Ngả lưng, cứ để iPhone lo", "night": "Code khuya, mắt vẫn dịu", "neutral": "Mọi app trong một chạm", "edit": "Sắp xếp theo ý bạn"},
        "apps": [("MyDeck", "trên iPhone", "Deck để bạn chạm. Chưa có Mac bên cạnh vẫn thử được deck mẫu.", "iOS 26 trở lên"), ("MyDeck Companion", "trên Mac", "Nằm trên thanh menu, làm những gì bạn chạm trên iPhone. Cũng hiện được deck trên một màn phụ.", "macOS 26 trở lên")],
        "apps_h": "Hai app, một bàn điều khiển",
        "get": ("Tải trên App Store" if RELEASED else "Sắp có trên App Store", "Tải cho Mac"), "get_note": "Mở file vừa tải, kéo MyDeck vào thư mục Ứng dụng.",
    },
    "en": {
        "title": "MyDeck: Turn your iPhone into a control deck for your Mac",
        "description": "MyDeck turns your iPhone into a control deck for your Mac: projects, windows, media and shortcuts, one tap away.",
        "h1": "Your second keyboard",
        "lead": "MyDeck turns your iPhone into a control deck for your Mac. Projects, windows, media and shortcuts are one tap away.",
        "watch": "Watch the film",
        "status": f"Version {MAC_VERSION} · {MAC_SIZE} · macOS 26 or later", "soon": f'<a href="{APP_STORE}">Get the iPhone app on the App Store</a>' if RELEASED else "The iPhone app is coming to the App Store.", "on_phone": "Open this page on your Mac to download.",
        "film": "A 30-second film: the iPhone scans a code on the Mac to connect, then the deck follows what you do on the Mac.",
        "sound_on": "Sound on", "sound_off": "Sound off", "pause": "Pause", "play": "Play",
        "decks_h": "Your deck follows your apps", "decks_p": "No screens to switch. MyDeck sees which app is open on your Mac and brings up the right deck on your iPhone.",
        "decks_label": "Choose a deck",
        "decks": [
            ("code", "Code", "Open projects, arrange windows, watch CPU, RAM and AI usage.", "The Code deck on iPhone: six projects, a row of shortcuts, CPU, RAM, disk, AI usage, batteries and recent clips."),
            ("movie", "Movie", "Seek, set volume and brightness, start a sleep timer.", "The Movie deck on iPhone: the film’s cover, playback buttons, volume and brightness sliders."),
            ("night", "Night Code", "Warm tones for coding after 10 PM, with a timer that reminds you to rest.", "The Night Code deck on iPhone: like the Code deck, in warm orange tones."),
            ("neutral", "Neutral", "Apps, shortcuts, music and your calendar for everything else.", "The Neutral deck on iPhone: apps, shortcuts, the current song and the calendar."),
        ],
        "display_h": "Give that little display a job", "display_p": "Put a small display next to your keyboard and MyDeck fills it with your deck. Glance over for the song, your calendar, batteries, CPU or AI usage, depending on what you are doing.",
        "display_label": "Choose a display size",
        "display": [
            ("small", "Small display", "A little bigger than an iPhone, with room for the whole deck.", "A small display next to a MacBook, showing the Neutral deck: apps, the current song, batteries and the calendar."),
            ("long", "Long display", "A low strip right under your main display, with the tiles spread along it.", "A long, low display under the main display, showing the Code deck: projects, CPU, RAM, AI usage and batteries."),
        ],
        "display_more": "No iPhone needed. Click it with your mouse and the app you are using stays in front. No second display? The deck fits in a floating window in a corner.",
        "tiles_h": "Every tile, made with care", "tiles_p": "Each one does a single job, and shows you how that job is going.",
        "tiles": {
            "player": ("Now playing", "Cover, seeking and controls for whatever plays on your Mac."),
            "agent": ("AI usage", "How much is used, and when it resets."),
            "clips": ("Just copied", "Tap to get back something you copied earlier."),
            "battery": ("Batteries", "Mac, mouse and keyboard in one tile."),
            "calendar": ("Calendar", "What is next, and how long you have."),
            "terminal": ("Projects", "Open, bring forward or minimize with one tap."),
            "sliders": ("Volume and brightness", "Drag to adjust. Hold to adjust each device."),
            "meters": ("CPU, RAM, disk", "One glance tells you how busy your Mac is."),
        },
        "unlock": ("Look at iPhone, unlock your Mac", "Tap your iPhone, Face ID confirms it’s you, and your Mac unlocks. The password stays in your Mac’s Keychain.", "The iPhone shows that the Mac is locked, with a Face ID button and the current song."),
        "edit": ("Make it yours", "Hold the background, then drag, add or remove tiles, just like your Home Screen. Slipped? Undo.", "The Code deck being edited, with a minus badge on every tile."),
        "connect_h": "Scan once, and you’re in",
        "connect": ["Open MyDeck on your Mac. The first time, it shows a QR code.", "Open MyDeck on your iPhone and tap <strong>Scan Code on Mac</strong>.", "Point the camera at the code. After that, your iPhone connects by itself."],
        "connect_p": "The two talk directly over your own Wi-Fi, through an encrypted connection. No account, no server in between.",
        "connect_alt": "A MacBook showing MyDeck’s QR code, and an iPhone next to it scanning the code.",
        "shots_h": "MyDeck, screen by screen", "shots_label": "Screenshots, scroll sideways for more",
        "shots": {"code": "Turn your iPhone into a Mac control deck", "lock": "Unlock your Mac with Face ID", "movie": "Sit back and take control", "night": "Easy on the eyes after dark", "neutral": "Every app, one tap away", "edit": "Make it yours"},
        "apps": [("MyDeck", "on iPhone", "The deck you tap. No Mac nearby? Try the sample deck.", "iOS 26 or later"), ("MyDeck Companion", "on Mac", "Lives in the menu bar and does what you tap on the iPhone. It can show the deck on a second display too.", "macOS 26 or later")],
        "apps_h": "Two apps, one control deck",
        "get": ("Get it on the App Store" if RELEASED else "Coming to the App Store", "Download for Mac"), "get_note": "Open the download, then drag MyDeck to your Applications folder.",
    },
}

# Each tile's size in its picture, so the page does not move while pictures load.
SIZE = {"player": (760, 1021), "agent": (696, 356), "battery": (696, 287), "clips": (696, 471), "calendar": (696, 378), "terminal": (483, 359),
        "volume": (512, 124), "brightness": (510, 124), "cpu": (483, 114), "ram": (483, 114), "ssd": (483, 114)}

# The film starts muted, as browsers want; it stays still for anyone who asked for less motion.
SCRIPT = """<script>
(() => {
  const film = document.getElementById('film'), play = document.getElementById('film-play'), sound = document.getElementById('film-sound');
  const label = (b, on) => { b.textContent = on ? b.dataset.on : b.dataset.off; };
  const show = () => { label(play, !film.paused); label(sound, !film.muted); };
  film.controls = false; document.getElementById('film-bar').hidden = false;
  let stopped = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const start = () => film.play().catch(() => {});
  play.onclick = () => { stopped = !film.paused; stopped ? film.pause() : start(); };
  sound.onclick = () => { film.muted = !film.muted; };
  document.getElementById('watch').onclick = (e) => {
    e.preventDefault(); film.currentTime = 0; film.muted = false; stopped = false; start();
    film.scrollIntoView({ block: 'center' });
  };
  for (const e of ['play', 'pause', 'volumechange']) film.addEventListener(e, show);
  // Only while it can be seen, unless it is playing aloud.
  new IntersectionObserver(([x]) => { x.isIntersecting ? stopped || start() : film.muted && film.pause(); }, { threshold: 0.25 }).observe(film);
  show();
})();
</script>"""


def page(lang: str, nav: dict) -> dict:
    w = WORDS[lang]
    prefix = "" if lang == "vi" else "en/"

    def body(up) -> str:
        a = up(f"assets/{lang}/")

        def tile(name: str) -> str:
            width, height = SIZE[name]
            return f'<img src="{a}tile-{name}.webp" alt="" width="{width}" height="{height}" loading="lazy" class="tile">'

        def figure(name: str, pictures: list[str]) -> str:
            title, text = w["tiles"][name]
            return f'<figure class="f-{name}"><div class="pic">{"".join(tile(p) for p in pictures)}</div><figcaption><strong>{title}</strong>{text}</figcaption></figure>'

        def upright(name: str) -> str:
            title, text, alt = w[name]
            return (f'<section class="half {name}"><h2>{title}</h2><p>{text}</p><div class="fit up"><div class="phone">'
                    f'<img src="{a}phone-{"lock" if name == "unlock" else name}.webp" alt="{alt}" width="720" height="1563" loading="lazy"></div></div></section>')

        radios = "".join(f'<input type="radio" name="deck" id="d-{k}"{" checked" if n == 0 else ""}><label for="d-{k}">{name}</label>'
                         for n, (k, name, _, _) in enumerate(w["decks"]))
        screens = "".join(f'<img class="s-{k}" src="{a}deck-{k}.webp" alt="{alt}" width="1520" height="700" loading="lazy">' for k, _, _, alt in w["decks"])
        notes = "".join(f'<p class="s-{k}">{text}</p>' for k, _, text, _ in w["decks"])
        ways = "".join(f'<input type="radio" name="way" id="w-{k}"{" checked" if n == 0 else ""}><label for="w-{k}">{name}</label>'
                       for n, (k, name, _, _) in enumerate(w["display"]))
        scenes = "".join(f'<img class="s-{k}" src="{a}display-{k}.webp" alt="{alt}" width="2000" height="1033" loading="lazy">' for k, _, _, alt in w["display"])
        about = "".join(f'<p class="s-{k}">{text}</p>' for k, _, text, _ in w["display"])
        shots = "".join(f'<li><img src="{a}shot-{k}.webp" alt="{alt}" width="{1080 if k in ("code", "movie") else 540}" height="1173" loading="lazy"></li>'
                        for k, alt in w["shots"].items())
        gets = (f'<p class="get"><a class="button big" href="{APP_STORE}">{w["get"][0]}</a></p>' if RELEASED else f'<p class="get"><span class="soon">{w["get"][0]}</span></p>',
                f'<p class="get"><a class="button big" href="{MAC_APP}">{DOWN}{w["get"][1]}</a></p><p class="after"><strong class="on-phone">{w["on_phone"]}</strong>{w["get_note"]}</p>')
        apps = "".join(f'<section class="app"><h3>{name} <span>{where}</span></h3><p>{text}</p><p class="need">{need}</p>{get}</section>' for (name, where, text, need), get in zip(w["apps"], gets))
        steps = "".join(f"<li>{s}</li>" for s in w["connect"])
        return f"""<main id="main" class="home">
<section class="hero">
  <h1>{w['h1']}</h1>
  <p class="lead">{w['lead']}</p>
  <p class="cta"><a class="button big" href="{MAC_APP}">{DOWN}{w['get'][1]}</a><a class="button big quiet" id="watch" href="{a}film.mp4">{PLAY}{w['watch']}</a></p>
  <p class="status"><strong class="on-phone">{w['on_phone']}</strong>{w['status']}<br>{w['soon']}</p>
  <div class="film">
    <video id="film" src="{a}film.mp4" poster="{a}film.webp" width="1920" height="1080" muted loop playsinline controls preload="metadata" aria-label="{w['film']}"></video>
    <div id="film-bar" hidden><button id="film-play" type="button" data-on="{w['pause']}" data-off="{w['play']}"></button><button id="film-sound" type="button" data-on="{w['sound_off']}" data-off="{w['sound_on']}"></button></div>
  </div>
</section>

<section class="decks">
  <h2>{w['decks_h']}</h2>
  <p class="sub">{w['decks_p']}</p>
  <fieldset><legend class="hide">{w['decks_label']}</legend>{radios}</fieldset>
  <div class="fit flat"><div class="phone">{screens}</div></div>
  <div class="notes">{notes}</div>
</section>

<section class="decks display" id="display">
  <h2>{w['display_h']}</h2>
  <p class="sub">{w['display_p']}</p>
  <fieldset><legend class="hide">{w['display_label']}</legend>{ways}</fieldset>
  <div class="scene">{scenes}</div>
  <div class="notes">{about}</div>
  <p class="sub more">{w['display_more']}</p>
</section>

<section class="tiles">
  <h2>{w['tiles_h']}</h2>
  <p class="sub">{w['tiles_p']}</p>
  <div class="bento">{figure('player', ['player'])}<div>{figure('agent', ['agent'])}{figure('calendar', ['calendar'])}</div><div>{figure('clips', ['clips'])}{figure('battery', ['battery'])}</div>{figure('terminal', ['terminal'])}{figure('sliders', ['volume', 'brightness'])}{figure('meters', ['cpu', 'ram', 'ssd'])}</div>
</section>

<div class="halves">{upright('unlock')}{upright('edit')}</div>

<section class="connect" id="connect">
  <div><h2>{w['connect_h']}</h2><ol class="steps">{steps}</ol><p>{w['connect_p']}</p></div>
  <img src="{a}mac-scan.webp" alt="{w['connect_alt']}" width="1500" height="901" loading="lazy">
</section>

<section class="shots">
  <h2>{w['shots_h']}</h2>
  <ul tabindex="0" role="region" aria-label="{w['shots_label']}">{shots}</ul>
</section>

<section class="last" id="apps">
  <h2>{w['apps_h']}</h2>
  <div class="pair">{apps}</div>
  <p class="cta"><a class="button quiet" href="{up(prefix + 'support/')}">{nav['support']}</a><a class="button quiet" href="{up(prefix + 'privacy/')}">{nav['privacy']}</a></p>
</section>
</main>
{SCRIPT}"""

    return {"title": w["title"], "description": w["description"], "body": body, "class": "dark", "css": "home.css", "image": f"assets/{lang}/film.webp"}
