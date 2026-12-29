"""Everything the MyDeck docs site says, in Vietnamese and English.

Facts here follow the apps' code (MyDeck repo): what is stored, where it goes,
what each permission is for, what the buttons are called. Change them together
with the apps. The home page is in home.py.
"""

import home

EMAIL = "tuandiep98usa@gmail.com"
OPERATOR = "Tuấn Điệp"
EFFECTIVE = {"vi": "29/12/2026", "en": "29 December 2026"}

UI = {
    "vi": {
        "skip": "Bỏ qua tới nội dung",
        "nav_label": "Trang",
        "footer_label": "Liên kết",
        "switch": "English",
        "tagline": "Bàn phím thứ hai của bạn.",
        "nav": {"home": "Trang chủ", "support": "Hỗ trợ", "privacy": "Quyền riêng tư"},
    },
    "en": {
        "skip": "Skip to content",
        "nav_label": "Pages",
        "footer_label": "Links",
        "switch": "Tiếng Việt",
        "tagline": "Your second keyboard.",
        "nav": {"home": "Home", "support": "Support", "privacy": "Privacy"},
    },
}


# --- Support ----------------------------------------------------------------

STEPS = {
    "vi": """
<ol class="steps">
<li>Cài MyDeck trên cả iPhone và Mac, rồi để hai máy cùng một mạng Wi-Fi. App Mac <a href="MAC_APP">tải tại đây</a>: mở file vừa tải rồi kéo MyDeck vào thư mục Ứng dụng.</li>
<li>Mở MyDeck trên Mac. Lần đầu, cửa sổ chào mừng hiện mã QR. Muốn mở lại mã, bấm biểu tượng MyDeck trên thanh menu, rồi bấm nút mã QR.</li>
<li>Mở MyDeck trên iPhone, cho phép truy cập mạng cục bộ, chạm <strong>Quét mã trên Mac</strong> và hướng camera vào mã.</li>
</ol>
<p>Lần sau iPhone tự kết nối. Không quét được thì chọn Mac của bạn trong danh sách trên iPhone, rồi nhập mã 6 số hiện trên Mac.</p>""",
    "en": """
<ol class="steps">
<li>Install MyDeck on both your iPhone and your Mac, and put them on the same Wi-Fi network. <a href="MAC_APP">Download the Mac app here</a>, open the download, then drag MyDeck to your Applications folder.</li>
<li>Open MyDeck on your Mac. The first time, a welcome window shows a QR code. To see the code again, click the MyDeck icon in the menu bar, then the QR code button.</li>
<li>Open MyDeck on your iPhone, allow local network access, tap <strong>Scan Code on Mac</strong> and point the camera at the code.</li>
</ol>
<p>After that your iPhone connects by itself. If you can't scan, choose your Mac in the list on the iPhone and enter the 6-digit code shown on the Mac.</p>""",
}
STEPS = {lang: text.replace("MAC_APP", home.MAC_APP) for lang, text in STEPS.items()}

FAQ = {
    "vi": [
        ("iphone", "App iPhone", [
            ("Tôi chưa có Mac bên cạnh, dùng thử được không?", """
<p>Được. Ở màn chọn Mac, chạm <strong>Xem deck mẫu</strong>. Bạn bấm, kéo và sửa thoải mái, không có gì được lưu. Để thoát, chạm tên profile rồi chọn <strong>Thoát deck mẫu</strong>.</p>"""),
            ("iPhone không tìm thấy Mac", """
<ul>
<li>MyDeck phải đang mở trên Mac: tìm biểu tượng lưới trên thanh menu.</li>
<li>Hai máy phải cùng một mạng Wi-Fi. Mạng khách và nhiều mạng ở công ty, khách sạn không cho các máy thấy nhau.</li>
<li>Trên iPhone: <strong>Cài đặt › Quyền riêng tư &amp; Bảo mật › Mạng cục bộ</strong>, bật MyDeck.</li>
<li>Trên Mac: <strong>Cài đặt hệ thống › Quyền riêng tư &amp; Bảo mật › Mạng cục bộ</strong>, bật MyDeck. Nếu đang dùng Tường lửa, cho phép MyDeck nhận kết nối.</li>
<li>Thử tắt VPN trên cả hai máy.</li>
</ul>"""),
            ("Màn quét báo MyDeck chưa được dùng camera", """
<p>Bật Camera cho MyDeck trong Cài đặt của iPhone. Hoặc bỏ qua bước quét: chọn Mac trong danh sách rồi nhập mã 6 số.</p>"""),
            ("iPhone báo “Không nhận ra Mac này”", """
<p>Mac đang dùng khoá khác với lúc ghép nối. Nếu bạn vừa cài lại MyDeck hoặc đổi Mac, chạm <strong>Ghép nối lại</strong>. Nếu không, đừng ghép nối: có thể một máy khác trong mạng đang giả làm Mac của bạn.</p>"""),
            ("Làm sao để sửa deck?", """
<p>Nhấn giữ nền deck, hoặc chạm tên profile rồi chọn <strong>Sửa deck</strong>. Kéo ô để đổi chỗ, chạm ô để đổi cỡ hoặc tên, chạm dấu trừ để gỡ, chạm dấu cộng để thêm. Nút hoàn tác trả lại bước vừa làm.</p>"""),
            ("Deck tự đổi màn, làm sao để giữ một màn?", """
<p>Chạm tên profile rồi chọn profile bạn muốn giữ. Chọn <strong>Tự động</strong> khi muốn deck đổi theo việc bạn làm trở lại.</p>"""),
            ("Đổi sang Mac khác thế nào?", """
<p>Chạm tên profile, chọn <strong>Đổi Mac</strong>, rồi quét mã trên Mac kia.</p>"""),
        ]),
        ("mac", "App Mac", [
            ("App đã mở mà không thấy cửa sổ nào", """
<p>MyDeck nằm trên thanh menu, cạnh đồng hồ, không có biểu tượng trong Dock. Bấm biểu tượng lưới để xem trạng thái và mở <strong>Cài đặt…</strong></p>"""),
            ("Hiện deck trên màn phụ", """
<p>Hợp nhất với màn phụ nhỏ hoặc dài đặt cạnh bàn phím. Màn phụ phải được macOS nhận là một màn hình riêng, không phải phản chiếu.</p>
<ol>
<li>Bấm biểu tượng MyDeck trên thanh menu và bật <strong>Deck trên màn hình</strong>.</li>
<li>Bấm nút ba chấm cạnh đó, chọn <strong>Phủ kín màn hình</strong>, rồi chọn màn phụ và cỡ nút.</li>
</ol>
<p>Chỉ có một màn hình thì dùng <strong>Cửa sổ nổi</strong>: kéo thanh nhỏ ở mép trên để dời, kéo cạnh để đổi cỡ. Đưa chuột vào thanh đó để thấy nút đóng. Nhấp chuột phải vào một nút là giữ nút đó.</p>
<p>Rút màn hình phụ thì deck ẩn đi, cắm lại thì deck hiện ở chỗ cũ.</p>"""),
            ("Bấm phím tắt trên deck nhưng Mac không làm gì", """
<p>MyDeck cần quyền Trợ năng (Accessibility) để gửi phím và xếp cửa sổ. Mở <strong>Cài đặt › Quyền</strong> trong MyDeck, bấm <strong>Cấp quyền…</strong> rồi bật MyDeck trong Cài đặt hệ thống. Nếu đã bật mà vẫn không chạy, tắt đi rồi bật lại.</p>"""),
            ("Bật mở khoá Mac bằng Face ID", """
<ol>
<li>Trên Mac, mở <strong>Cài đặt › Mở khoá</strong> trong MyDeck.</li>
<li>Nhập mật khẩu đăng nhập Mac và bấm <strong>Lưu</strong>. Mật khẩu nằm trong Keychain của Mac, không gửi sang iPhone.</li>
<li>Bật <strong>Cho phép iPhone mở khoá Mac</strong>.</li>
</ol>
<p>Khi Mac đang khoá, bấm mở khoá trên iPhone và xác nhận bằng Face ID.</p>"""),
            ("Mở khoá bằng iPhone không chạy", """
<ul>
<li>Sau khi khởi động lại, bạn phải tự nhập mật khẩu trên Mac một lần.</li>
<li>Mac ngủ hẳn thì mất kết nối với iPhone: đánh thức Mac trước.</li>
<li>Vừa đổi mật khẩu Mac: vào <strong>Cài đặt › Mở khoá</strong> và lưu mật khẩu mới. Sai 3 lần liên tiếp thì tính năng tự tắt.</li>
<li>Vừa đổi Face ID hoặc cài lại app iPhone: bấm <strong>Đặt lại khoá</strong> cạnh tên iPhone, rồi mở lại MyDeck trên iPhone.</li>
</ul>"""),
            ("Thanh độ sáng không đổi được màn hình ngoài", """
<p>MyDeck chỉnh độ sáng thật qua giao thức DDC/CI. Một số màn hình, cổng HDMI hoặc bộ chuyển không hỗ trợ; khi đó MyDeck chỉ làm tối hình ảnh bằng phần mềm. Kiểm tra mục DDC/CI trong menu của màn hình.</p>"""),
            ("Hiện mức dùng AI agent", """
<p>MyDeck Companion tự nhận Codex, Gemini CLI, Cursor, GitHub Copilot, OpenCode và nhiều agent khác có trên Mac. Mở <strong>Cài đặt › AI agent</strong> để xem những agent đã tìm thấy.</p>
<p>Muốn hiện giới hạn của gói Claude Code, bấm <strong>Kết nối</strong> ở đó; số liệu hiện ra sau câu trả lời tiếp theo. Agent nào không cho biết giới hạn thì thẻ hiện số token đã dùng hôm nay và trong 7 ngày.</p>"""),
            ("Đưa deck về như lúc mới cài", """
<p>Mở <strong>Cài đặt › Profiles</strong>, chọn <strong>Đặt lại…</strong> cho một profile, hoặc <strong>Đặt lại toàn bộ profile…</strong> Cách thứ hai xoá cả profile bạn tự tạo.</p>"""),
            ("Gỡ một iPhone, ví dụ khi bị mất máy", """
<p>Mở <strong>Cài đặt › Thiết bị</strong> và bấm <strong>Gỡ</strong> cạnh tên iPhone. Nó bị ngắt ngay và không kết nối lại được nếu chưa ghép nối lại.</p>"""),
            ("Gỡ MyDeck khỏi Mac", """
<ol>
<li>Nếu đã kết nối Claude Code: <strong>Cài đặt › AI agent</strong>, bấm <strong>Gỡ</strong>.</li>
<li>Nếu đã lưu mật khẩu: <strong>Cài đặt › Mở khoá</strong>, bấm <strong>Xoá</strong>.</li>
<li>Thoát MyDeck bằng nút nguồn trong menu, rồi kéo app vào Thùng rác.</li>
<li>Để xoá cả dữ liệu, xoá thư mục <code>.deck</code> trong thư mục nhà của bạn (trong Finder, chọn <strong>Đi › Đi tới thư mục…</strong> và nhập <code>~/.deck</code>).</li>
</ol>"""),
        ]),
    ],
    "en": [
        ("iphone", "iPhone app", [
            ("I don't have a Mac nearby. Can I try it?", """
<p>Yes. On the screen where you choose a Mac, tap <strong>Try a Sample Deck</strong>. Tap, drag and edit as you like: nothing is saved. To leave, tap the profile name and choose <strong>Leave Sample Deck</strong>.</p>"""),
            ("My iPhone can't find my Mac", """
<ul>
<li>MyDeck must be open on the Mac: look for the grid icon in the menu bar.</li>
<li>Both devices must be on the same Wi-Fi network. Guest networks, and many office and hotel networks, keep devices from seeing each other.</li>
<li>On iPhone: <strong>Settings › Privacy &amp; Security › Local Network</strong>, turn on MyDeck.</li>
<li>On Mac: <strong>System Settings › Privacy &amp; Security › Local Network</strong>, turn on MyDeck. If you use the Firewall, let MyDeck accept connections.</li>
<li>Try turning off any VPN on both devices.</li>
</ul>"""),
            ("The scanner says MyDeck can't use the camera", """
<p>Turn on Camera for MyDeck in your iPhone's Settings. Or skip scanning: choose your Mac in the list and enter the 6-digit code.</p>"""),
            ("My iPhone says “Unknown Mac”", """
<p>The Mac is using a different key than when you paired. If you just reinstalled MyDeck or changed Macs, tap <strong>Pair Again</strong>. If not, don't pair: another device on the network may be posing as your Mac.</p>"""),
            ("How do I edit my deck?", """
<p>Touch and hold the deck's background, or tap the profile name and choose <strong>Edit Deck</strong>. Drag a tile to move it, tap it to change its size or name, tap the minus sign to remove it, and tap the plus sign to add one. The undo button takes back the last step.</p>"""),
            ("The deck changes by itself. How do I keep one screen?", """
<p>Tap the profile name and choose the profile you want to keep. Choose <strong>Automatic</strong> when you want the deck to follow what you do again.</p>"""),
            ("How do I switch to another Mac?", """
<p>Tap the profile name, choose <strong>Switch Mac</strong>, then scan the code on the other Mac.</p>"""),
        ]),
        ("mac", "Mac app", [
            ("I opened the app but no window appears", """
<p>MyDeck lives in the menu bar, near the clock, and has no Dock icon. Click the grid icon to see its status and to open <strong>Settings…</strong></p>"""),
            ("Show the deck on a second display", """
<p>This suits a small or long display next to your keyboard. macOS has to see it as a separate display, not a mirror of the main one.</p>
<ol>
<li>Click the MyDeck icon in the menu bar and turn on <strong>Deck on Screen</strong>.</li>
<li>Click the button with three dots next to it, choose <strong>Fill Display</strong>, then choose the second display and the button size.</li>
</ol>
<p>With only one display, use <strong>Floating Window</strong>: drag the small bar at the top edge to move it, and drag an edge to resize it. Point at that bar to see the close button. Right-clicking a button holds it.</p>
<p>Unplug the second display and the deck goes away; plug it back in and the deck returns to its place.</p>"""),
            ("A shortcut on the deck does nothing on my Mac", """
<p>MyDeck needs the Accessibility permission to send keys and arrange windows. In MyDeck, open <strong>Settings › Permissions</strong>, click <strong>Allow…</strong> and turn on MyDeck in System Settings. If it is already on, turn it off and on again.</p>"""),
            ("Set up unlocking your Mac with Face ID", """
<ol>
<li>On your Mac, open <strong>Settings › Unlock</strong> in MyDeck.</li>
<li>Enter your Mac login password and click <strong>Save</strong>. It is kept in your Mac's Keychain and is not sent to your iPhone.</li>
<li>Turn on <strong>Let iPhone unlock this Mac</strong>.</li>
</ol>
<p>When the Mac is locked, tap unlock on your iPhone and confirm with Face ID.</p>"""),
            ("Unlocking from my iPhone doesn't work", """
<ul>
<li>After a restart, you have to type your password on the Mac once.</li>
<li>A Mac that is fully asleep loses its connection to the iPhone: wake the Mac first.</li>
<li>If you changed your Mac password, save the new one in <strong>Settings › Unlock</strong>. After three wrong attempts in a row, the feature turns itself off.</li>
<li>If you changed Face ID or reinstalled the iPhone app, click <strong>Reset Key</strong> next to the iPhone's name, then reopen MyDeck on the iPhone.</li>
</ul>"""),
            ("The brightness slider doesn't change my external display", """
<p>MyDeck sets the real brightness through DDC/CI. Some displays, HDMI ports and adapters don't support it; MyDeck then only dims the picture in software. Check for a DDC/CI option in your display's own menu.</p>"""),
            ("Show AI agent usage", """
<p>MyDeck Companion finds Codex, Gemini CLI, Cursor, GitHub Copilot, OpenCode and many other agents on your Mac by itself. Open <strong>Settings › AI agent</strong> to see which ones it found.</p>
<p>To show your Claude Code plan limits, click <strong>Connect</strong> there; the numbers appear after the next answer. For an agent that doesn't report limits, the card shows the tokens used today and over the last 7 days.</p>"""),
            ("Put the deck back to how it was", """
<p>Open <strong>Settings › Profiles</strong> and choose <strong>Reset…</strong> for one profile, or <strong>Reset All Profiles…</strong> The second also deletes the profiles you made.</p>"""),
            ("Remove an iPhone, for example a lost one", """
<p>Open <strong>Settings › Devices</strong> and click <strong>Remove</strong> next to its name. It is disconnected at once and can't connect again unless you pair it again.</p>"""),
            ("Remove MyDeck from my Mac", """
<ol>
<li>If you connected Claude Code: in <strong>Settings › AI agent</strong>, click <strong>Remove</strong>.</li>
<li>If you saved your password: in <strong>Settings › Unlock</strong>, click <strong>Delete</strong>.</li>
<li>Quit MyDeck with the power button in its menu, then drag the app to the Trash.</li>
<li>To delete its data too, delete the <code>.deck</code> folder in your home folder (in Finder, choose <strong>Go › Go to Folder…</strong> and enter <code>~/.deck</code>).</li>
</ol>"""),
        ]),
    ],
}

SUPPORT = {
    "vi": {
        "title": "Hỗ trợ: MyDeck",
        "description": "Cách kết nối iPhone với Mac, câu hỏi thường gặp và liên hệ hỗ trợ MyDeck.",
        "eyebrow": "Hỗ trợ", "h1": "Bạn cần giúp gì?",
        "lead": "Hướng dẫn cho cả app iPhone và app Mac. Không thấy câu trả lời thì gửi email cho tôi.",
        "toc": "Trong trang này", "start": "Kết nối iPhone với Mac", "contact": "Liên hệ",
        "contact_body": f"""<p>Email: <a href="mailto:{EMAIL}?subject=MyDeck%20h%E1%BB%97%20tr%E1%BB%A3">{EMAIL}</a></p>
<p>Để trả lời nhanh hơn, hãy ghi kiểu iPhone, kiểu Mac, phiên bản iOS và macOS, cùng việc bạn vừa làm trước khi gặp lỗi. Đừng gửi mật khẩu.</p>""",
    },
    "en": {
        "title": "Support: MyDeck",
        "description": "How to connect your iPhone to your Mac, common questions, and how to contact MyDeck support.",
        "eyebrow": "Support", "h1": "How can I help?",
        "lead": "Help for both the iPhone app and the Mac app. If your answer isn't here, send me an email.",
        "toc": "On this page", "start": "Connect your iPhone to your Mac", "contact": "Contact",
        "contact_body": f"""<p>Email: <a href="mailto:{EMAIL}?subject=MyDeck%20support">{EMAIL}</a></p>
<p>For a quicker answer, include your iPhone and Mac models, your iOS and macOS versions, and what you did just before the problem. Please don't send passwords.</p>""",
    },
}


def support(lang: str) -> dict:
    s = SUPPORT[lang]
    parts = [("connect", s["start"], STEPS[lang])]
    for anchor, title, questions in FAQ[lang]:
        parts.append((anchor, title, "".join(f"<details><summary>{q}</summary>{a}</details>" for q, a in questions)))
    parts.append(("contact", s["contact"], s["contact_body"]))
    return page(s, "", parts)


# --- Privacy ----------------------------------------------------------------

PRIVACY = {
    "vi": {
        "title": "Chính sách quyền riêng tư: MyDeck",
        "description": "MyDeck không thu thập dữ liệu của bạn. Dữ liệu nằm trên iPhone và Mac của bạn.",
        "eyebrow": "Quyền riêng tư", "h1": "Chính sách quyền riêng tư",
        "meta": f"Có hiệu lực từ {EFFECTIVE['vi']}",
        "lead": "Tôi không thu thập dữ liệu nào từ các app MyDeck. Không có tài khoản, không có máy chủ của MyDeck, không quảng cáo, không theo dõi, không công cụ phân tích.",
        "toc": "Trong trang này",
        "parts": [
            ("scope", "Phạm vi", f"""
<p>Chính sách này áp dụng cho MyDeck trên iPhone, MyDeck Companion trên Mac và trang web này. Người phát triển: {OPERATOR}, <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""),
            ("link", "Giữa iPhone và Mac", """
<p>Hai máy nói chuyện trực tiếp trong mạng của bạn, trên kết nối mã hoá (TLS 1.3). Lúc ghép nối, iPhone ghi nhớ khoá của Mac và từ chối máy nào có khoá khác.</p>
<p><strong>iPhone gửi sang Mac:</strong> một mã thiết bị, tên iPhone, cỡ màn hình, ngôn ngữ, khoá công khai để Mac kiểm tra yêu cầu mở khoá, iPhone có MyDeck Pro hay không, và những gì bạn chạm hoặc sửa trên deck.</p>
<p><strong>Mac gửi sang iPhone</strong> nội dung deck cần hiện, tuỳ các ô bạn dùng: app đang mở, bài hát hoặc video đang phát và hình của nó, tên và thư mục project, những đoạn chữ vừa copy, sự kiện lịch sắp tới, mức dùng máy, pin của phụ kiện và mức dùng AI agent. iPhone chỉ hiện những nội dung này, không lưu lại.</p>"""),
            ("iphone", "App iPhone lưu gì", """
<ul>
<li>Mã ghép nối và khoá của Mac, trong Keychain của iPhone này.</li>
<li>Khoá để xác nhận mở khoá Mac. Khoá này do Secure Enclave giữ, chỉ dùng được sau Face ID và không rời khỏi iPhone.</li>
<li>Mã thiết bị, Mac đã chọn và cài đặt tiết kiệm pin.</li>
<li>Bạn đã mua MyDeck Pro hay chưa, và kiểu hiện (đĩa than hoặc màn hình) bạn đổi bằng tay cho từng app hoặc trang web.</li>
</ul>
<p>Camera chỉ dùng để đọc mã QR; hình ảnh không được lưu hay gửi đi. Face ID do iOS xử lý, MyDeck chỉ biết kết quả đúng hay sai.</p>"""),
            ("mac", "App Mac lưu gì", """
<p>Dữ liệu nằm trong thư mục <code>~/.deck</code>, Keychain và phần cài đặt của app trên Mac:</p>
<ul>
<li><strong>Deck của bạn</strong> và danh sách iPhone đã ghép nối.</li>
<li><strong>Lịch sử copy:</strong> tối đa 200 đoạn chữ gần nhất, ghi lại khi MyDeck đang chạy và lưu dưới dạng tệp thường trên Mac. MyDeck bỏ qua nội dung mà app quản lý mật khẩu đánh dấu là bí mật. App nào không đánh dấu thì mật khẩu copy từ đó vẫn có thể bị lưu.</li>
<li><strong>Mật khẩu đăng nhập Mac,</strong> chỉ khi bạn bật mở khoá. Mật khẩu nằm trong Keychain, chỉ dùng để gõ vào màn hình khoá và không bao giờ gửi sang iPhone.</li>
<li><strong>Nhật ký mở khoá:</strong> 30 lần gần nhất, gồm giờ, tên iPhone và kết quả.</li>
<li><strong>Mức dùng AI agent:</strong> MyDeck đọc tệp phiên mà các AI agent tự lưu trên Mac, như Claude Code, Codex, Gemini CLI, Cursor, GitHub Copilot, OpenCode và những agent khác liệt kê trong <strong>Cài đặt › AI agent</strong>. Các tệp này có cả nội dung trò chuyện, nhưng MyDeck chỉ lấy số token, giới hạn, tên model, thư mục project và thời gian; nội dung trò chuyện không được lưu lại hay gửi đi. Với Claude Code và Codex, MyDeck đọc thêm thông tin tài khoản để phân biệt các tài khoản. Dữ liệu này không rời khỏi hai máy của bạn.</li>
<li><strong>Báo khi AI agent cần bạn,</strong> chỉ khi bạn bật: MyDeck thêm một hook vào cài đặt của Claude Code hoặc Codex, có giữ bản sao lưu. Hook ghi loại sự kiện, mã phiên, thư mục project và app đang chạy agent vào <code>~/.deck/alerts</code>, không ghi câu hỏi hay câu trả lời. Các tệp cũ hơn một ngày được xoá vào lần hook chạy sau.</li>
</ul>
<p>Lần đầu mở, MyDeck tìm các project Git trong những thư mục code thường gặp để tạo deck ban đầu.</p>"""),
            ("internet", "Khi nào MyDeck dùng Internet", """
<p>App iPhone chỉ dùng Internet để hiện giá, mua và khôi phục MyDeck Pro qua App Store của Apple. Nếu bạn quét mã QR bằng app Camera, trình duyệt mở một trang của trang web này để đưa bạn vào app; mã ghép nối nằm ở phần địa chỉ mà trình duyệt không gửi đi. App Mac chỉ kết nối trong các trường hợp sau, và không gửi gì cho tôi:</p>
<ul>
<li><strong>Biểu tượng trang web:</strong> khi trình duyệt đang phát nhạc hoặc video, MyDeck đọc tiêu đề và địa chỉ các tab ngay trên Mac để tìm trang đang phát, rồi tải biểu tượng từ chính trang đó. Như mọi lượt truy cập, trang đó thấy địa chỉ IP của bạn. Khi tải biểu tượng, MyDeck không gửi cho trang đó địa chỉ đầy đủ của tab hay danh sách tab.</li>
<li><strong>Video YouTube</strong> (từ phiên bản 1.1): khi một video YouTube đang phát trong trình duyệt và deck đang ở màn Movie hoặc Music, Mac tải trang công khai của chính video đó để biết đó là nhạc hay phim. Nếu bạn có hoặc đang thử MyDeck Pro, Mac tải thêm các ảnh xem trước của video để ánh sáng trên deck đổi theo cảnh. YouTube (Google) nhận mã của video và địa chỉ IP của bạn. MyDeck không gửi cookie, tài khoản YouTube hay thông tin nào khác về bạn, và không lưu các trang hay ảnh này vào ổ đĩa. Xem <a href="https://policies.google.com/privacy?hl=vi">chính sách của Google</a>.</li>
<li><strong>Git:</strong> khi bạn chạm nút pull, push hoặc fetch, Mac kết nối tới máy chủ Git của project đó.</li>
<li><strong>Ô bạn tự thêm:</strong> địa chỉ web, lệnh, phím tắt trong app Phím tắt và plugin kết nối tới nơi bạn đã chọn.</li>
</ul>
<p>Các dịch vụ đó xử lý dữ liệu theo chính sách riêng của họ.</p>"""),
            ("permissions", "Quyền truy cập", """
<p>Bạn có thể từ chối hoặc tắt từng quyền trong Cài đặt; phần còn lại của app vẫn chạy.</p>
<div class="table-wrap"><table>
<thead><tr><th>Máy</th><th>Quyền</th><th>Dùng để</th></tr></thead>
<tbody>
<tr><td>Cả hai</td><td>Mạng cục bộ</td><td>Tìm và kết nối iPhone với Mac. Không có quyền này thì không điều khiển được Mac.</td></tr>
<tr><td>iPhone</td><td>Camera</td><td>Quét mã QR lúc ghép nối</td></tr>
<tr><td>iPhone</td><td>Face ID</td><td>Xác nhận trước khi mở khoá Mac</td></tr>
<tr><td>Mac</td><td>Trợ năng (Accessibility)</td><td>Gửi phím tắt, xếp cửa sổ, gõ mật khẩu ở màn hình khoá, đọc tiêu đề cửa sổ để tự đổi profile</td></tr>
<tr><td>Mac</td><td>Tự động hoá</td><td>Điều khiển Terminal và app nhạc, tìm tab đang phát trong trình duyệt</td></tr>
<tr><td>Mac</td><td>Lịch</td><td>Hiện sự kiện sắp tới</td></tr>
<tr><td>Mac</td><td>Bluetooth</td><td>Đọc pin của AirPods, bàn phím, chuột</td></tr>
<tr><td>Mac</td><td>Ghi âm thanh hệ thống</td><td>Đo độ to của âm thanh đang phát để vẽ cột sóng. Âm thanh không được ghi lại.</td></tr>
<tr><td>Mac</td><td>Thông báo</td><td>Báo khi một iPhone vừa mở khoá Mac</td></tr>
</tbody></table></div>"""),
            ("others", "Apple, email và trang web này", """
<p>Apple xử lý việc tải app iPhone và việc mua MyDeck Pro theo chính sách của Apple. Tôi không nhận tên, thông tin thanh toán hay tài khoản Apple của bạn; App Store chỉ cho tôi số liệu bán hàng tổng hợp. Nếu bạn cho phép chia sẻ dữ liệu phân tích với nhà phát triển trong Cài đặt của máy, Apple có thể gửi cho tôi báo cáo lỗi và số liệu sử dụng không nêu danh tính.</p>
<p>Nếu bạn gửi email, tôi dùng địa chỉ và nội dung thư chỉ để trả lời và sửa lỗi. Bạn có thể yêu cầu xoá thư bất cứ lúc nào.</p>
<p>Trang web này không dùng cookie hay công cụ phân tích. GitHub Pages lưu trữ trang và có thể ghi lại địa chỉ IP của người truy cập theo chính sách của GitHub. App Mac cũng được tải từ GitHub; tôi chỉ thấy tổng số lượt tải.</p>"""),
            ("delete", "Xoá dữ liệu", """
<ul>
<li><strong>Một iPhone đã ghép nối:</strong> trên Mac, mở <strong>Cài đặt › Thiết bị</strong> và bấm <strong>Gỡ</strong>.</li>
<li><strong>Mật khẩu và nhật ký mở khoá:</strong> trên Mac, mở <strong>Cài đặt › Mở khoá</strong> và bấm <strong>Xoá</strong> ở từng mục.</li>
<li><strong>Lịch sử copy:</strong> thoát MyDeck rồi xoá tệp <code>~/.deck/clipboard.json</code>.</li>
<li><strong>Toàn bộ dữ liệu trên Mac:</strong> làm theo mục “Gỡ MyDeck khỏi Mac” ở trang Hỗ trợ.</li>
<li><strong>Trên iPhone:</strong> xoá app. iOS có thể giữ lại mã ghép nối trong Keychain; gỡ iPhone đó trên Mac thì mã này hết tác dụng.</li>
</ul>
<p>Tôi không giữ dữ liệu nào từ app, nên không có gì để xoá ở phía tôi.</p>"""),
            ("changes", "Thay đổi và liên hệ", f"""
<p>Khi app thay đổi cách dùng dữ liệu, trang này được cập nhật cùng ngày hiệu lực mới. Câu hỏi về quyền riêng tư: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""),
        ],
    },
    "en": {
        "title": "Privacy Policy: MyDeck",
        "description": "MyDeck does not collect your data. It stays on your iPhone and your Mac.",
        "eyebrow": "Privacy", "h1": "Privacy Policy",
        "meta": f"Effective {EFFECTIVE['en']}",
        "lead": "I don't collect any data from the MyDeck apps. There is no account, no MyDeck server, no advertising, no tracking and no analytics.",
        "toc": "On this page",
        "parts": [
            ("scope", "What this covers", f"""
<p>This policy covers MyDeck on iPhone, MyDeck Companion on Mac, and this website. Developer: {OPERATOR}, <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""),
            ("link", "Between your iPhone and your Mac", """
<p>The two devices talk directly on your own network, through an encrypted connection (TLS 1.3). When you pair, the iPhone remembers the Mac's key and refuses any device with a different one.</p>
<p><strong>The iPhone sends the Mac:</strong> a device identifier, the iPhone's name, its screen size and language, a public key the Mac uses to check unlock requests, whether the iPhone has MyDeck Pro, and what you tap or edit on the deck.</p>
<p><strong>The Mac sends the iPhone</strong> what the deck has to show, depending on the tiles you use: the app in front, the song or video playing and its picture, project names and folders, text you recently copied, upcoming calendar events, system usage, accessory batteries, and AI agent usage. The iPhone only displays this and does not store it.</p>"""),
            ("iphone", "What the iPhone app stores", """
<ul>
<li>The pairing token and the Mac's key, in this iPhone's Keychain.</li>
<li>The key that confirms unlocking your Mac. The Secure Enclave holds it, it works only after Face ID, and it never leaves the iPhone.</li>
<li>The device identifier, the Mac you chose, and the battery saving setting.</li>
<li>Whether you bought MyDeck Pro, and the look (record or screen) you picked by hand for an app or website.</li>
</ul>
<p>The camera is used only to read the QR code; images are not saved or sent. iOS handles Face ID, and MyDeck only learns whether it succeeded.</p>"""),
            ("mac", "What the Mac app stores", """
<p>Data is kept in the <code>~/.deck</code> folder, the Keychain and the app's settings on your Mac:</p>
<ul>
<li><strong>Your deck</strong> and the list of paired iPhones.</li>
<li><strong>Copy history:</strong> up to the last 200 pieces of text, recorded while MyDeck is running and kept as an ordinary file on your Mac. MyDeck skips anything a password manager marks as confidential. If an app doesn't mark it, a password copied from there can still be saved.</li>
<li><strong>Your Mac login password,</strong> only if you turn on unlocking. It is kept in the Keychain, used only to type it on the lock screen, and never sent to the iPhone.</li>
<li><strong>The unlock log:</strong> the last 30 attempts, with the time, the iPhone's name and the result.</li>
<li><strong>AI agent usage:</strong> MyDeck reads the session files that AI agents keep on your Mac, such as Claude Code, Codex, Gemini CLI, Cursor, GitHub Copilot, OpenCode and the others listed in <strong>Settings › AI agent</strong>. Those files also hold your conversations, but MyDeck takes only token counts, limits, the model's name, the project folder and times; it does not keep or send the conversations. For Claude Code and Codex it also reads account details, to tell accounts apart. This does not leave your two devices.</li>
<li><strong>Alerts when an AI agent needs you,</strong> only if you turn them on: MyDeck adds a hook to the settings of Claude Code or Codex and keeps a backup of them. The hook writes the kind of event, the session's identifier, the project folder and the app the agent runs in to <code>~/.deck/alerts</code>, never the question or the answer. Files older than a day are deleted the next time the hook runs.</li>
</ul>
<p>The first time it opens, MyDeck looks for Git projects in common code folders to build your first deck.</p>"""),
            ("internet", "When MyDeck uses the internet", """
<p>The iPhone app uses the internet only to show the price of MyDeck Pro, buy it and restore it, through Apple's App Store. If you scan the QR code with the Camera app, your browser opens a page of this website that takes you to the app; the pairing code is in the part of the address a browser does not send. The Mac app connects only in the cases below, and sends nothing to me:</p>
<ul>
<li><strong>Website icons:</strong> when a browser is playing music or video, MyDeck reads the titles and addresses of its tabs on your Mac to find the site that is playing, then downloads the icon from that site. As with any visit, the site sees your IP address. When it downloads an icon, MyDeck does not send the site the tab's full address or your list of tabs.</li>
<li><strong>YouTube videos</strong> (from version 1.1): when a YouTube video is playing in a browser and the deck is on the Movie or Music screen, your Mac downloads that video's public page to tell whether it is music or film. If you have MyDeck Pro or are trying it, your Mac also downloads the video's preview pictures, so the light on the deck follows the scenes. YouTube (Google) receives the video's identifier and your IP address. MyDeck sends no cookies, no YouTube account and nothing else about you, and does not save these pages or pictures to disk. See <a href="https://policies.google.com/privacy?hl=en">Google's policy</a>.</li>
<li><strong>Git:</strong> when you tap pull, push or fetch, your Mac connects to that project's Git server.</li>
<li><strong>Tiles you add:</strong> web addresses, commands, shortcuts from the Shortcuts app and plugins connect to wherever you chose.</li>
</ul>
<p>Those services handle data under their own policies.</p>"""),
            ("permissions", "Permissions", """
<p>You can refuse any of these or turn it off in Settings; the rest of the app keeps working.</p>
<div class="table-wrap"><table>
<thead><tr><th>Device</th><th>Permission</th><th>Used to</th></tr></thead>
<tbody>
<tr><td>Both</td><td>Local network</td><td>Find and connect your iPhone and Mac. Without it, the Mac can't be controlled.</td></tr>
<tr><td>iPhone</td><td>Camera</td><td>Scan the QR code when pairing</td></tr>
<tr><td>iPhone</td><td>Face ID</td><td>Confirm it is you before unlocking the Mac</td></tr>
<tr><td>Mac</td><td>Accessibility</td><td>Send keyboard shortcuts, arrange windows, type your password on the lock screen, and read window titles to change profiles automatically</td></tr>
<tr><td>Mac</td><td>Automation</td><td>Control Terminal and music apps, and find the tab that is playing in a browser</td></tr>
<tr><td>Mac</td><td>Calendar</td><td>Show upcoming events</td></tr>
<tr><td>Mac</td><td>Bluetooth</td><td>Read the battery of AirPods, keyboards and mice</td></tr>
<tr><td>Mac</td><td>System audio recording</td><td>Measure how loud the sound is to draw the moving bars. No audio is recorded.</td></tr>
<tr><td>Mac</td><td>Notifications</td><td>Tell you when an iPhone has unlocked the Mac</td></tr>
</tbody></table></div>"""),
            ("others", "Apple, email and this website", """
<p>Apple handles App Store downloads and purchases of MyDeck Pro under its own policy. I don't receive your name, payment details or Apple Account; the App Store gives me only combined sales figures. If you allow sharing analytics with developers in your device's Settings, Apple may send me crash reports and usage figures that don't identify you.</p>
<p>If you email me, I use your address and message only to answer you and fix problems. You can ask me to delete them at any time.</p>
<p>This website uses no cookies and no analytics. GitHub Pages hosts it and may log visitors' IP addresses under GitHub's policy. The Mac app is downloaded from GitHub too; I only see the total number of downloads.</p>"""),
            ("delete", "Deleting your data", """
<ul>
<li><strong>A paired iPhone:</strong> on the Mac, open <strong>Settings › Devices</strong> and click <strong>Remove</strong>.</li>
<li><strong>Your password and the unlock log:</strong> on the Mac, open <strong>Settings › Unlock</strong> and click <strong>Delete</strong> in each section.</li>
<li><strong>Copy history:</strong> quit MyDeck, then delete the file <code>~/.deck/clipboard.json</code>.</li>
<li><strong>Everything on the Mac:</strong> follow “Remove MyDeck from my Mac” on the Support page.</li>
<li><strong>On the iPhone:</strong> delete the app. iOS may keep the pairing token in the Keychain; removing that iPhone on the Mac makes the token useless.</li>
</ul>
<p>I hold no data from the apps, so there is nothing to delete on my side.</p>"""),
            ("changes", "Changes and contact", f"""
<p>If the apps change how they use data, this page is updated with a new effective date. Privacy questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""),
        ],
    },
}


def privacy(lang: str) -> dict:
    p = PRIVACY[lang]
    return page(p, f'<p class="meta">{p["meta"]}</p>', p["parts"])


# --- Shared -----------------------------------------------------------------


def page(s: dict, meta: str, parts: list[tuple[str, str, str]]) -> dict:
    """A text page: heading, lead, contents, sections."""
    links = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t, _ in parts)
    sections = "".join(f'<section id="{a}"><h2>{t}</h2>{b}</section>' for a, t, b in parts)
    html = (
        f'<main id="main"><p class="eyebrow">{s["eyebrow"]}</p><h1>{s["h1"]}</h1>{meta}<p class="lead">{s["lead"]}</p>'
        f'<nav class="toc" aria-label="{s["toc"]}"><p>{s["toc"]}</p><ol>{links}</ol></nav>{sections}</main>'
    )
    return {"title": s["title"], "description": s["description"], "body": lambda up: html}


PAGES = {"home": lambda lang: home.page(lang, UI[lang]["nav"]), "support": support, "privacy": privacy}

NOT_FOUND = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Page not found: MyDeck</title>
<link rel="stylesheet" href="/MyDeckDocs/assets/site.css"></head><body>
<main id="main"><p class="eyebrow">404</p><h1>Page not found</h1>
<p class="lead">This page does not exist. <span lang="vi">Trang bạn tìm không tồn tại.</span></p>
<p><a class="button" href="/MyDeckDocs/en/">Home</a> <a class="button quiet" href="/MyDeckDocs/" lang="vi">Trang chủ</a></p></main></body></html>
"""

# Two pages the apps lead to, each one page for both languages: whoever opens it is not known beforehand.
# Without scripts they stay in English.
def _single(style: str, main: str, script: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta name="referrer" content="no-referrer">
<title>MyDeck</title>
<link rel="icon" href="../assets/favicon.png" type="image/png">
<link rel="stylesheet" href="../assets/site.css">
<link rel="stylesheet" href="../assets/home.css">
<style>
.join {{ min-height: 100svh; display: grid; place-content: center; justify-items: center; text-align: center; padding: 32px 24px; gap: 14px; }}
.join img {{ border-radius: 24px; }}
.join h1 {{ font-size: clamp(30px, 8vw, 44px); line-height: 1.12; letter-spacing: -0.03em; margin: 12px 0 0; }}
.join p {{ color: var(--ink-2); max-width: 34ch; margin: 0; overflow-wrap: anywhere; }}
.join .button {{ margin: 14px 0; }}
.join small {{ color: var(--ink-2); font-size: 15px; max-width: 36ch; }}
[hidden] {{ display: none !important; }}
{style}</style>
</head>
<body class="dark">
<main class="join" id="main">
<img src="../assets/icon-192.png" alt="" width="104" height="104">
{main}
<small><a id="home" href="../en/">What is MyDeck?</a></small>
</main>
<script>
(() => {{
  const vi = (navigator.language || '').toLowerCase().startsWith('vi');
  const say = (id, text) => {{ document.getElementById(id).textContent = text; }};
  document.documentElement.lang = vi ? 'vi' : 'en';
  if (vi) {{ document.getElementById('home').href = '../'; say('home', 'MyDeck là gì?'); }}
{script}}})();
</script>
</body>
</html>
"""


# What the QR code on the Mac opens in a camera (DeckKit's PairingLink.page). The link is all in the
# fragment, which never leaves the phone.
PAIR = _single("", f"""<h1 id="title">MyDeck</h1>
<p id="text">Open MyDeck on your iPhone and tap Scan Code on Mac.</p>
<a class="button big" id="open" hidden></a>
<small id="note"></small>
<a class="button quiet" id="store" href="{home.APP_STORE}" hidden></a>""", """\
  const link = new URLSearchParams(location.hash.slice(1).replaceAll('+', '%2B'));
  const mac = link.get('n'), whole = link.get('v') === '1' && mac && link.get('k') && link.get('c');
  if (!whole) {
    say('title', vi ? 'Kết nối với Mac' : 'Connect to your Mac');
    say('text', vi ? 'Mở MyDeck trên Mac để hiện mã QR, rồi quét mã bằng iPhone.' : 'Open MyDeck on your Mac to show the QR code, then scan it with your iPhone.');
    return;
  }
  say('title', vi ? 'Kết nối iPhone với Mac' : 'Connect iPhone to Mac');
  say('text', mac);
  const open = document.getElementById('open'), store = document.getElementById('store'), released = RELEASED;
  open.href = 'mydeck://pair?' + location.hash.slice(1);
  open.textContent = vi ? 'Mở MyDeck' : 'Open MyDeck';
  open.hidden = false;
  store.textContent = vi ? 'Tải trên App Store' : 'Get it on the App Store';
  store.hidden = !released;
  say('note', vi ? `Chưa cài MyDeck trên iPhone này?${released ? '' : ' App sắp có trên App Store.'} Cài xong, quét lại mã trên Mac.` : `MyDeck not on this iPhone yet?${released ? '' : ' It is coming to the App Store.'} Once installed, scan the code on your Mac again.`);
""".replace("RELEASED", "true" if home.RELEASED else "false"))

# Where the iPhone app sends people for the Mac app (DeckKit's DeckConstants.macAppPage): read on the Mac,
# often typed there, so the address stays short.
GET_MAC = _single(""".join ol { color: var(--ink-2); text-align: left; margin: 0 0 6px; padding-left: 1.3em; max-width: 36ch; }
.join li { margin: 6px 0; }
.join .button svg { margin-left: -4px; }
""", f"""<h1 id="title">MyDeck for Mac</h1>
<p class="on-phone" id="phone">Open this page on your Mac to download.</p>
<a class="button big" href="{home.MAC_APP}">{home.DOWN}<span id="get">Download for Mac</span></a>
<ol>
<li id="s1">Open the download, then drag MyDeck to your Applications folder.</li>
<li id="s2">Open MyDeck. It shows a QR code.</li>
<li id="s3">On your iPhone, tap Scan Code on Mac and point the camera at the code.</li>
</ol>
<small id="need">Version {home.MAC_VERSION} · {home.MAC_SIZE} · macOS 26 or later</small>""", f"""\
  if (!vi) return;
  say('title', 'MyDeck cho Mac');
  say('phone', 'Mở trang này trên Mac để tải.');
  say('get', 'Tải cho Mac');
  say('s1', 'Mở file vừa tải, kéo MyDeck vào thư mục Ứng dụng.');
  say('s2', 'Mở MyDeck. Mã QR sẽ hiện ra.');
  say('s3', 'Trên iPhone, chạm Quét mã trên Mac rồi hướng camera vào mã.');
  say('need', 'Phiên bản {home.MAC_VERSION} · {home.MAC_SIZE} · macOS 26 trở lên');
""")
