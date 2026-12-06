# -*- coding: utf-8 -*-
"""
Bybit Multi-Sub Copy Tool
Nghe lenh tu 1 kenh Telegram -> mo Long + TP/SL tren nhieu sub account Bybit cung luc.
Chay: bam start.bat (Windows). Giao dien: http://127.0.0.1:8787
"""
VERSION = "1.45.0"

# Change log: ban moi nhat o tren cung. Bot gui phan nay sau moi lan /update.
CHANGELOG = [
    ("1.45.0", ["Lệnh mới /rename tên-cũ tên-mới (vd /rename Acc1 sub1): đổi tên 1 acc ở mọi nơi trong bot — /keys, /status, /per (cả số liệu và Position History đã có), Order Template / Trailing đang chạy, TP/SL đã ghi cho Position History, Realized, báo cáo đóng lệnh. Bot hỏi xác nhận bằng nút (hết hạn sau 10 phút). API key, position và lệnh trên sàn giữ nguyên",
                "Đổi tên acc trên giao diện web (cùng API key) cũng đổi tên ở mọi nơi như /rename"]),
    ("1.44.1", ["Khi tool tự cập nhật từ GitHub trên server (không qua lệnh /update), bot cũng báo \"⬆️ Đã cập nhật vX → vY\" kèm change log như sau /update. Trước đây tool chỉ âm thầm khởi động lại bản mới nên không biết đã lên bản mới chưa"]),
    ("1.44.0", ["Lệnh mới /resetper: bắt đầu tính lại /per từ đầu (vd khi sang tháng mới). Sau khi reset, 1 day / This week / This Month / Position History chỉ tính các lệnh đóng sau mốc reset, và biểu đồ balance vẽ lại từ mốc đó",
                "Bot hỏi xác nhận trước khi reset (nút hết hạn sau 10 phút). Không xoá gì: lịch sử lệnh vẫn trên sàn, balance_log.csv được sao lưu thành balance_log-ngày-giờ.csv, và /resetper → ↩️ quay về mốc cũ bất cứ lúc nào",
                "Sau khi reset, chân bảng /per ghi thêm balance TB mỗi acc lúc reset → bây giờ (lời / lỗ tính bằng USDT và %)"]),
    ("1.43.0", ["Lệnh mới /buyb, /sellb, /closeb (b = both): gõ ở BabyBB hoặc BBB đều chạy cùng lúc ở CẢ 2 bot (Bybit và Binance). Cú pháp y như /buy, /sell, /close: /buyb btc 500 5 1, /sellb eth 1000 10 2, /closeb, /closeb btc. /buy, /sell, /close vẫn chỉ chạy ở bot nơi gõ",
                "Mỗi bot báo kết quả trong chat của chính nó; bot nơi gõ lệnh báo thêm kết quả bên bot kia (hoặc lý do bot kia không chạy). Lệnh /buyb, /sellb thiếu hoặc sai thì không chạy ở bot nào",
                "Coin có tên khác nhau giữa 2 sàn (vd Bybit SHIB1000 / Binance 1000SHIB) được tự đổi đúng tên. Bot demo chỉ nối với bot demo, bot thật chỉ nối với bot thật",
                "Chỉ bật khi 2 bot chạy trên cùng 1 server và được cài PAIR_LISTEN / PAIR_PEER / PAIR_SECRET; chạy trên Windows bằng BabyBB.bat không đổi gì"]),
    ("1.42.0", ["Tool chạy được trên server Linux 24/7 (AWS) như một dịch vụ: tự chạy lại khi lỗi hoặc khi server khởi động lại, và báo qua bot mỗi lần khởi động lại ngoài ý muốn. Chạy trên Windows bằng BabyBB.bat vẫn y như cũ",
                "Trên server, mọi cài đặt làm được ngay trong Telegram, không cần mở giao diện web: /keys xem acc, /addkey thêm hoặc thay API key (tin chứa key bị xoá ngay; key Read-Only hoặc thiếu quyền vào lệnh bị từ chối kèm lý do), /delkey xoá acc, /env đổi Mainnet / Demo / Testnet, /channel đổi kênh nghe lệnh, /mode, /unit, /custom",
                "Trên server, /update lấy bản mới thẳng từ GitHub bằng git (đúng nhánh đang chạy, không bao giờ lùi về bản cũ hơn), chạy thử trước khi thay; bản mới lỗi khi khởi động thì tự quay về bản cũ và không tự cập nhật lại đúng bản lỗi đó",
                "Khi tool được yêu cầu khởi động lại (cập nhật, bảo trì server), tool chờ lệnh đang vào / đang đóng chạy xong rồi mới dừng",
                "Server tự phát hiện tool bị treo (không phản hồi 90 giây) và khởi động lại",
                "Sửa lỗi: sau khi tool tự đóng lệnh, đôi khi bot gửi thêm 1 tin báo đóng trùng với tiêu đề chỉ có dấu ? (Bybit chưa kịp ghi lý do đóng, hay gặp ở Demo). Giờ tool chờ Bybit tới 20 giây để nhận ra đó là lệnh do chính tool đóng và không báo trùng, Realized không bị cộng 2 lần. Nếu hết 20 giây Bybit vẫn chưa trả lý do, tiêu đề ghi rõ ❔ Chưa rõ lý do",
                "config.json được ghi an toàn hơn (ghi xong hẳn xuống đĩa rồi mới thay file cũ, chỉ chủ máy đọc được); balance_log.csv tự dọn dòng cũ hơn 45 ngày; /debug có thêm dòng thông tin server"]),
    ("1.41.0", ["Rà soát toàn bộ phần đọc cú pháp để tool không hiểu sai ý. Nguyên tắc: tool KHÔNG ĐOÁN — lệnh chỉ có 1 cách hiểu thì mới vào, còn lại bot hỏi lại đúng phần chưa rõ",
                "Số luôn là số, không bao giờ là coin. Bybit đang có 1 coin tên toàn số là 4 (4USDT): muốn vào coin này gõ #4, vd /buy #4 1000 5 3. Trước đây /buy 4 1000 5 3 và /buyall 4 5 3 vào thẳng coin 4",
                "Lệnh thiếu số: số từ 5 trở xuống không thể là size (Bybit tối thiểu 5 USDT), số trên 100 là size. Số ở giữa có thể là size hoặc TP nên bot hỏi lại cả size TP SL thay vì tự chọn (vd /buy btc 50 5, /buy btc 100 3)",
                "Số kiểu 1.000 / 1,000 (không rõ 1000 hay 1): bot hỏi lại thay vì vào 1 USDT. Long có SL từ 100% trở lên, Short có TP từ 100% trở lên: hỏi lại. Có dấu + / −, tên coin dính dấu tiếng Việt, coin không đứng ngay sau lệnh, thừa số: báo rõ lý do",
                "Đang điền dở mà gõ ko / no / huỷ / thôi / cancel → huỷ lệnh, không coi là tên coin (KO là mã cổ phiếu Coca-Cola trên Bybit). Thêm nút ✖️ Huỷ cạnh nút ✏️ Điền",
                "/close btc → chỉ đóng BTC. /close kèm số hoặc chữ khác → không đóng gì và báo lại (trước đây /close btc vẫn đóng TOÀN BỘ position)",
                "Tên coin gõ được cả btcusdt, btcusdt.p; shib → SHIB1000. Không thấy coin → gợi ý tên gần giống (tool không tự chọn). Close Custom Size, Custom TP-SL, Trailing: chỉ nhận số rõ ràng; Trailing hỏi lại khi size trông giống giá kích hoạt hoặc giá kích hoạt quá xa giá hiện tại"]),
    ("1.40.0", ["Gõ thiếu /buy, /sell, /buyall, /sellall: bot nói rõ thiếu gì (coin, size, TP/SL) và hiện nút ✏️ Điền …. Gõ phần còn thiếu vào ô chat (hoặc bấm nút rồi gõ) là vào lệnh ngay, không phải gõ lại cả lệnh. Vd /buy btc 3 2 → thiếu size; /buy 100 3 2 → thiếu coin",
                "Lệnh đang điền dở hết hạn sau 2 phút; gõ lệnh khác thì tự huỷ. Sai kiểu khác (thừa số, ký tự lạ) vẫn báo cú pháp như cũ"]),
    ("1.39.10", ["Sửa lỗi báo nhầm: lệnh nhỏ trên coin có bước số lượng lớn (vd BTC bước 0.001 BTC ≈ vài chục USDT) bị ghi \"giảm size vì thiếu ký quỹ\" và 💡 \"size đặt quá lớn\" dù thực ra chỉ là làm tròn xuống theo bước của sàn. Lệnh vào vẫn đúng như trước, chỉ dòng ghi chú sai",
                 "Khi size bị làm tròn xuống hơn 3% vì bước số lượng của coin, dòng 💡 giải thích rõ và gợi ý size để được thêm 1 bước"]),
    ("1.39.9", ["Rà soát toàn bộ đường vào lệnh. Bybit lỗi tạm thời (quá tải, quá tốc độ, đang xử lý, HTTP 5xx) → tool tự gửi lại đúng lệnh đó, cùng mã lệnh nên không bao giờ vào trùng",
                "Bybit chỉ báo \"đã nhận lệnh\": tool hỏi lại xem lệnh khớp thật chưa; khớp thiếu (sổ lệnh mỏng, giá chạy quá biên độ) thì tự gửi bù tối đa 2 lần và báo số thực tế. Không gửi bù nếu position đã đủ hoặc vừa bị đóng",
                "Thiếu ký quỹ: nhận thêm các mã lỗi của Bybit, giảm size tới 8 lượt (trước 4). Lỗi lạ: gửi lại 1 lần rồi giảm dần size. API key / quyền / coin bị khoá: báo lỗi ngay",
                "Không hỏi được giá mới → dùng giá trong máy (tới 2 phút) thay vì bỏ lệnh. Hỏi số dư lỗi → hỏi lại. TP/SL bị từ chối → vào lệnh trước, đặt TP/SL sau, kể cả khi đang đổi đòn bẩy",
                "/buy, /sell, /buyall, /sellall, /close chạy ngay khi tới, không phải chờ tin trước đó (vd /status) xử lý xong",
                "Mất mạng đúng lúc gửi lệnh: tool hỏi lại Bybit theo mã lệnh trước khi làm gì tiếp, không đặt lệnh mới khi chưa chắc lệnh cũ đã vào hay chưa (tránh vào gấp đôi) và nhắn lại kết quả thật khi hỏi được",
                "Tự nhận ra acc ở hedge mode / one-way (cả hai chiều). WebSocket không trả lời ping → lệnh đi đường thường ngay, không chờ 2,5 giây. Lỗi bất ngờ khi vào lệnh luôn được báo về Telegram",
                "Đóng lệnh: gửi 1 lệnh như trước (Bybit tự chia lệnh đóng quá lớn); chỉ khi Bybit từ chối vì quá lớn tool mới tự chia"]),
    ("1.39.8", ["Size lớn hơn khối lượng tối đa cho 1 lệnh market của coin: tool tự chia thành nhiều lệnh bằng nhau, gửi cùng lúc (trước đây âm thầm cắt size xuống mức tối đa). Bybit vẫn báo 1 lệnh quá lớn thì tự chia nhỏ hơn nữa",
                "Size quá lớn so với số dư / đòn bẩy / giới hạn của Bybit: tool tự hạ xuống size lớn nhất vào được và ghi rõ ở dòng 💡 cuối tin kết quả. Các lỗi \"vượt giới hạn\" khác của Bybit cũng được thử lại với size nhỏ dần thay vì báo lỗi",
                "Nếu chỉ vào được một phần thì báo ✅ kèm size thực tế, không báo ❌ cho cả lệnh"]),
    ("1.39.7", ["Vào lệnh không còn bị Bybit từ chối vì \"risk tier\" (giới hạn rủi ro): tool lấy sẵn bảng bậc rủi ro của từng coin, tính trước mức đòn bẩy mà Bybit cho mở đủ size; nếu vẫn bị từ chối thì tự hạ đòn bẩy rồi gửi lại, số dư không đủ ở mức đó thì vào size lớn nhất có thể",
                "Khi thiếu ký quỹ, tool không còn nâng đòn bẩy vượt quá mức mà bậc rủi ro cho phép với size đang đặt (trước đây nâng thẳng lên max của coin nên bị từ chối)"]),
    ("1.39.6", ["/per: các mốc ở cột bên trái của biểu đồ balance giờ là số tròn (ví dụ 200 · 250 · 300 · 350 · 400) thay vì số lẻ"]),
    ("1.39.5", ["/setting → ⏱ 1 giờ đầu sau khi mở lệnh: thêm lựa chọn 1s/lần (khi chọn, tool cũng lấy số liệu Bybit mỗi giây). Lưu ý 1s sát mức Telegram cho phép nên dễ bị giới hạn hơn 3s",
                "Khi Telegram giới hạn tốc độ sửa tin và tool phải sửa chậm lại, dòng Last Update ghi rõ lý do và giờ hết hạn, ví dụ: 15s/lần (Telegram giới hạn tới 09:10)"]),
    ("1.39.4", ["Thêm 1 lớp dự phòng khi gửi lệnh: nếu WebSocket không dùng được và địa chỉ chính của Bybit (api.bybit.com) cũng lỗi mạng 2 lần, tool gửi lệnh qua địa chỉ chính thức thứ hai của Bybit (api.bytick.com). Mọi lần gửi lại dùng cùng một mã lệnh nên không bao giờ vào trùng",
                "Đóng lệnh (Close Order, /close) giờ cũng có đủ các lớp gửi lại này — trước đây đường thường chỉ thử 1 lần"]),
    ("1.39.3", ["Làm nóng thêm riêng đường lệnh vào của từng kết nối WebSocket (bằng 1 lệnh thử chắc chắn bị sàn từ chối: nhỏ hơn mức tối thiểu, chỉ-giảm, giá 1 USDT) để lệnh đầu tiên sau khi khởi động / kết nối lại cũng nhanh như các lệnh sau",
                "/debug ghi thời gian các lần làm nóng lệnh vào và số lần WebSocket phải kết nối lại"]),
    ("1.39.2", ["Lệnh đầu tiên qua WebSocket không còn chậm ~450ms: ngay khi kết nối, tool tự \"làm nóng\" đường lệnh của từng acc bằng 1 yêu cầu huỷ một lệnh không tồn tại (vô hại), lặp lại 45 giây/lần; /debug ghi thời gian các lần làm nóng",
                "Edit TP / Edit SL nhanh hơn: không hỏi lại position trước khi đặt, và đi trên đường kết nối mở sẵn (cùng với Custom TP-SL, Trailing, Template)"]),
    ("1.39.1", ["Lệnh đầu tiên của 1 coin không còn chậm ~450ms: ở /lev auto và Cross Margin, tool không đổi đòn bẩy cùng lúc với lệnh nữa (việc đổi đòn bẩy làm Bybit xử lý lệnh chậm hẳn). Đòn bẩy trên sàn đã đủ thì giữ nguyên; chỉ đổi khi Bybit báo thiếu ký quỹ, hoặc khi bạn đặt /lev cố định",
                "Tool nhớ đòn bẩy của từng coin qua các lần khởi động lại"]),
    ("1.39.0", ["Tuỳ chọn mới trong /setting: ⚡ Gửi lệnh qua WebSocket (mặc định Tắt) — lệnh vào / đóng đi trên 1 kết nối cố định tới Bybit cho từng acc, để tốc độ đều hơn; trục trặc thì tự gửi lại bằng đường thường với cùng mã lệnh (không vào trùng)",
                "/debug có dòng ⚡ WebSocket lệnh: số acc đã kết nối và độ trễ đo 10 giây/lần (đo cả khi tuỳ chọn đang Tắt, để so với đường thường)"]),
    ("1.38.7", ["/debug ghi chính xác: lệnh nào phải mở kết nối mới tới Bybit, thời gian từng lệnh, và Bybit trả về thông tin giữ kết nối thế nào — để tìm đúng nguyên nhân có acc vào lệnh chậm hơn",
                "Giữ kết nối cố định 8 giây/lần (bỏ phần tự dày lên 3 giây vì không có tác dụng)"]),
    ("1.38.6", ["Sửa nguyên nhân có acc vào lệnh chậm gấp 2–3 lần (vd 257ms thay vì 93ms): Bybit tự đóng kết nối để không khoảng 20 giây nên lệnh phải mở lại kết nối. Giờ kết nối cho lệnh được giữ 8 giây/lần trên 2 đường so le (tự dày hơn nếu Bybit vẫn đóng)",
                "/debug ghi số kết nối phải mở lại ở lần đo gần nhất"]),
    ("1.38.5", ["Tool đo liên tục 2 địa chỉ chính thức của Bybit (api.bybit.com và api.bytick.com) và tự gửi lệnh qua địa chỉ nào nhanh hơn từ mạng nhà bạn; địa chỉ đó lỗi thì tự quay về mặc định. Xem trong /debug"]),
    ("1.38.4", ["/debug có thêm 2 dòng ⚡: tốc độ mạng từ máy tới Bybit (đo 20 giây/lần) và thời gian Bybit trả lời từng lệnh của lần vào lệnh gần nhất — để biết lệnh chậm do mạng hay do sàn",
                "Acc đang ở hedge mode: tool nhớ và gửi đúng ngay từ lần đầu (không mất 1 lượt gửi thử)"]),
    ("1.38.3", ["Đóng lệnh nhanh hơn: gửi lệnh đóng ngay theo số liệu position tool đang nhớ (cập nhật 3 giây/lần), không hỏi lại Bybit trước — còn 1 lượt gửi thay vì 2; Bybit từ chối thì tool tự hỏi lại và gửi lại",
                "Tin báo đóng lệnh có số ms (lúc Bybit nhận xong lệnh đóng cuối cùng); bấm 10–70% có 1 dòng báo kết quả"]),
    ("1.38.2", ["Vào lệnh nhanh và đều hơn: lệnh và đổi đòn bẩy đi trên đường kết nối riêng tới Bybit luôn mở sẵn (không còn lúc chậm vì phải mở kết nối mới); không hỏi lại giá trước khi vào lệnh nếu giá mới cập nhật trong 8 giây",
                "Số ms trong tin báo = lúc Bybit nhận xong lệnh cuối cùng",
                "/lev max: tool kiểm tra chế độ ký quỹ của các acc và báo nếu acc nào Isolated"]),
    ("1.38.1", ["Mua thêm vào position đang có mà phải nâng đòn bẩy: tính size có trừ sẵn phí và dự phòng, đổi đòn bẩy trước rồi mới gửi lệnh — lệnh qua ngay lần đầu, nhanh hơn (trước đây bị Bybit từ chối rồi mới tính lại)",
                "Tin báo vào lệnh gọn hơn: chỉ còn 1 câu giảm size; không đổi được đòn bẩy thì ghi ngắn và không hiện sai mức đòn bẩy"]),
    ("1.38.0", ["Bỏ nút 🏆 WSOT trong /per (sự kiện WSOT 2026 đã kết thúc)",
                "Biểu đồ tài khoản trong /per tính lại từ đầu: bắt đầu từ 10 phút trước lệnh BLESS gần nhất, bỏ toàn bộ dữ liệu cũ"]),
    ("1.37.4", ["Bảo mật: log không còn in token bot Telegram / API key khi mạng lỗi (trước đây lỗi ConnectionTimeout in cả link có token)"]),
    ("1.37.3", ["Sửa lỗi dòng Realized trên /status còn giữ PnL của position cũ cùng coin (đã đóng) khi mở lại coin đó ngay sau — position mới tính Realized từ 0"]),
    ("1.37.2", ["Bỏ phần thêm của 1.37.1 (khoảng cách tới TP, báo \"Không kịp\") cho tool gọn — Trailing gỡ TP giữ như 1.37.0"]),
    ("1.37.0", ["Trailing Stop: nếu position đang có TP trên sàn, bot hỏi trước — 🧵 Gỡ TP, để trailing chạy (gỡ TP rồi đặt trailing, SL giữ nguyên) hoặc Giữ TP (chạm TP trước thì vẫn đóng ở TP)"]),
    ("1.36.4", ["/per khi Telegram đang giới hạn bot: gửi bảng chữ, không kèm biểu đồ (ảnh bị chặn lâu hơn tin chữ) — không còn mất cả tin trả lời"]),
    ("1.36.3", ["/status tự cập nhật 3s/lần trong 1 giờ sau khi mở lệnh thành công (/buy, /sell, /buyall…), sau đó 10s/lần; không còn position nào thì không tự sửa nữa (chỉ sửa khi số liệu thay đổi)",
                "/setting: chọn nhịp 1 giờ đầu (3 / 5 / 10s) và nhịp sau 1 giờ (10 / 30 / 60s); bỏ mục Chậm lại khi không thao tác"]),
    ("1.36.2", ["/status chỉ tự cập nhật nhanh (theo Auto Refresh) khi đang có position; không có position thì 5 phút/lần",
                "Chế độ tự chậm lại khi không thao tác chuyển vào /setting → 😴 Chậm lại khi không thao tác (mặc định Tắt)"]),
    ("1.36.1", ["Chống bị Telegram khoá bot nhiều giờ: /status chỉ tự cập nhật theo nhịp trong /setting khi bạn đang dùng; 15 phút không gõ / bấm gì thì chậm lại 60s/lần, sau 2 giờ còn 5 phút/lần (dòng Last Update ghi rõ). Gõ /status hoặc bấm nút bất kỳ dưới tin là nhanh lại ngay"]),
    ("1.36.0", ["/per có nút 🏆 WSOT: P&L% của từng acc theo công thức WSOT 2026 Bybit công bố — P&L% = Profit ÷ (Vốn đầu + Nạp), Profit = Equity (gồm PnL đang mở) − Vốn đầu + Rút − Nạp, tính từ 13/11 17:00; xếp hạng giữa các acc và dòng tổng",
                "Vốn đầu, nạp, rút lấy từ nhật ký ví USDT trên Bybit bằng API của từng acc (không cần đăng nhập web, không cần API tài khoản chính)",
                "Nút 📐 Hiệu chỉnh theo số WSOT: gõ P&L% đang hiện trên trang WSOT → tool tính lại Vốn đầu để số sau này khớp với Bybit"]),
    ("1.35.1", ["Position History: nguồn TP / SL ghi \"Lệnh buy\" thay cho \"/buy\" (tránh bấm nhầm thành gửi lệnh /buy)"]),
    ("1.35.0", ["/status bỏ dòng 📊 Trạng thái — 🟢 ĐANG CHẠY (chỉ báo khi bot đang dừng)",
                "Có từ 2 position trở lên: hàng ô check ✅ EVAA ⬜ CROSS … ở đầu tin — bấm để hiện / ẩn bảng của từng coin (hiện 1, nhiều hay ẩn hết). Tool nhớ lựa chọn; coin mới mở luôn hiện"]),
    ("1.34.2", ["Position History: bảng chi tiết từng acc ghi PnL (USDT) to ở trên, ROI % nhỏ ở dưới — giống cột PnL của bảng chính"]),
    ("1.34.1", ["Telegram lỗi Bad Gateway / Timeout liên tiếp: tool tự mở lại kết nối mới tới Telegram để bot nhanh hoạt động lại"]),
    ("1.34.0", ["Position History: mỗi position 1 dòng (gộp mọi lần đóng từ lúc mở tới lúc đóng hết, kể cả các acc chạm TP / SL vào các giờ khác nhau, hay đóng tay một phần trước)",
                "Bấm mở 1 position: mỗi acc ghi TP / SL đang chạy (template TP v1 / TP v2 / Part-TP, Custom TP-SL, Edit TP/SL hay lệnh /buy…), mức TP / SL % từ entry và lý do đóng (TP / SL / Tool…)",
                "Thông tin TP / SL từng acc được ghi lại từ bản này trở đi (các position đã đóng trước đó không có)"]),
    ("1.33.1", ["Realized PnL tách riêng từng position: bỏ bảng Realized PnL gộp ở cuối /status, mỗi coin có dòng Realized trong bảng của coin đó",
                "Coin đang mở từ trước (chưa có số liệu riêng) được tool tự tính lại Realized từ lịch sử lệnh trên Bybit",
                "Tin báo đóng lệnh ghi tổng cả position của từng coin, không gộp các coin"]),
    ("1.33.0", ["/status: mỗi coin có dòng Realized ngay trong bảng của coin đó (số acc đã đóng do TP / SL / đóng tay, PnL đã gồm phí); bảng Realized PnL tổng ở cuối chỉ hiện khi có từ 2 coin",
                "Dòng TP / SL: lãi / lỗ dự kiến tính theo TP / SL riêng của từng acc; các acc đặt khác nhau (vd TP v2) thì hiện khoảng giá, vd TP 0.02077–0.02115 (+10…+12%)"]),
    ("1.32.2", ["/status: dòng Template chưa áp dụng ghi gọn là None; dòng Trailing bỏ chữ (sàn); SL / TP đặt đúng entry hiện (= entry) thay cho (-0.00%)"]),
    ("1.32.1", ["Tin hướng dẫn Custom TP-SL, Trailing Stop, Close Custom Size và cảnh báo khớp lệnh dùng chung 1 kiểu: tiêu đề, bảng thông tin, bảng Cách gõ (chữ mẫu dạng code), ghi chú nhỏ ở cuối"]),
    ("1.32.0", ["Enter custom TP-SL: dấu của SL theo hướng giá so với entry — 50 +5 = SL lời (trên entry 5%), 50 -5 hoặc 50 5 = SL lỗ (dưới entry 5%), 50 0 = SL hoà vốn"]),
    ("1.31.1", ["Mở Custom Trailing / Custom TP-SL / Close Custom Size rồi không gõ mà bấm sang nút khác dưới /status → tin hướng dẫn tự bị xoá, ô nhập huỷ luôn"]),
    ("1.31.0", ["Nút mới dưới /status: Trailing Stop (ngay dưới Close Order) — giống Binance: Callback Rate · Size · Activation Price",
                "Bấm nhanh 1% / 2% / 3% / 5% / 10%: đặt Trailing toàn bộ position trên sàn Bybit (chạy cả khi tắt máy)",
                "✏️ Custom Trailing: gõ 3 (toàn bộ) · 3 20 (chỉ 20 USDT, tool tự theo dõi) · 3 all 4.10 (chờ giá chạm 4.10 mới bám)",
                "/status ghi Trailing đang chạy (đỉnh, mức sẽ chốt); nút Remove Trailing để gỡ"]),
    ("1.30.1", ["Gõ /status (hoặc bảng /status tự gửi) thì tin hỏi Custom TP-SL, Close Custom Size, cảnh báo và bảng Order Template đang treo tự bị xoá, ô nhập cũng huỷ luôn"]),
    ("1.30.0", ["Edit TP & SL → ✏️ Enter custom TP-SL: gõ \"TP SL\" (vd 10 5 = TP +10%, SL −5% từ entry từng acc), đặt luôn không hỏi",
                "Nếu TP / SL đó làm lệnh khớp ngay: bot cảnh báo, gợi ý mức TP / SL an toàn, hỏi Tiếp tục / Cancel"]),
    ("1.29.2", ["Khi Telegram đang giới hạn bot, bấm nút sẽ hiện thông báo rõ (giới hạn tới mấy giờ) thay vì im lặng",
                "Bấm nút lúc bị giới hạn không còn làm tool gửi dồn lên Telegram (tránh bị khoá lâu hơn)"]),
    ("1.29.1", ["Order Template: bảng giải thích ở trên, các nút TP v1 / TP v2 / Part-TP v1 nằm ngay dưới bảng (kèm nút Đóng)"]),
    ("1.29.0", ["Mở Order Template: bot gửi kèm bảng mô tả TP v1 / TP v2 / Part-TP v1 (tự xoá khi đóng menu)",
                "Template sẽ khớp lệnh ngay (giá đã vượt TP / qua SL / qua mốc Part-TP): bot cảnh báo và hỏi Tiếp tục / Cancel trước khi làm"]),
    ("1.28.2", ["Nút dưới /status gọn hơn: mỗi nút chính 1 dòng; mở nút nào chỉ hiện nút phụ của nút đó, ẩn các nút khác (bấm ▾ để quay lại)"]),
    ("1.28.1", ["/status luôn ghi dòng 📋 Template cho từng coin (chưa áp dụng / TP v1 / TP v2 / Part-TP v1 đang ở mốc nào), ở mọi kiểu hiển thị"]),
    ("1.28.0", ["Nút mới dưới /status: Order Template → 🧑🏻‍🤝‍🧑🏻TP v1 / 🧑🏻‍🤝‍🧑🏻TP v2 / Part-TP v1 (TP / SL riêng từng acc, tính từ entry của từng acc)",
                "TP v2: SL lời chưa đặt được thì tạm để −2%, tool tự dời lên khi giá vượt qua; Part-TP v1: tool tự chốt dần ở +3/5/7/10/15% và dời SL",
                "/status ghi template đang chạy; sửa lỗi bấm lại Close Order mở nhầm menu Edit TP & SL"]),
    ("1.27.2", ["Bar v3: đổi sang ô █░ chữ đều (monospace) — ô của thanh TP và SL bằng nhau trên mọi điện thoại, không còn xuống dòng"]),
    ("1.27.1", ["/setting dùng nút thường dưới tin, không bị cắt chữ: mỗi mục 1 nút riêng (Hiển thị /status, Auto Refresh), bấm vào mới hiện lựa chọn"]),
    ("1.27.0", ["Bar v3: thanh mảnh 20 ô [ ▰▰▰▱▱… ] cho TP / SL — chi tiết gấp đôi, không bị xuống dòng trên điện thoại",
                "Chọn kiểu hiển thị /status (1m 📊 / Bar v1 / Bar v2 / Bar v3) chuyển vào /setting; tool nhớ lựa chọn. /status gọn hơn, bỏ hàng 3 nút"]),
    ("1.26.0", ["Lệnh /setting: Auto Refresh content — chọn 3s / 5s / 10s cho mọi nội dung tự cập nhật (/status, Bar v1, Bar v2, chart 1m). Mặc định 5s"]),
    ("1.25.4", ["Bar v2 gọn hơn: dòng đầu ghi Entry thay cho uPnL (uPnL đã có trong bảng), bỏ chữ \"Tới\" và \"USDT\""]),
    ("1.25.3", ["Bar v2: thay chữ \"dự kiến\" bằng % của TP / SL so với entry, vd Tới TP 4.38 (+29.97%)"]),
    ("1.25.2", ["Đổi tên 3 nút /status cho gọn: 1m 📊 · Bar v1 · Bar v2"]),
    ("1.25.1", ["/status có 3 nút trên 1 dòng: 1m Candle · Health Bar (ảnh) · Health Bar v2 (chữ, mặc định)"]),
    ("1.25.0", ["Health Bar mới bằng chữ (không còn ảnh): thanh 🏁 Tới TP / 💀 Tới SL kiểu game, % quãng đường đã đi",
                "Lãi/lỗ dự kiến khi chạm TP / SL (tổng các acc, đã trừ phí) — số lãi viên xanh, số lỗ viên đỏ; uPnL hiện tại cũng có màu",
                "Nhẹ hơn nhiều cho Telegram: Health Bar không phải tải ảnh lên mỗi lần cập nhật"]),
    ("1.24.2", ["Giảm số lần sửa tin /status (5s/lần, Health Bar 10s/lần) để Telegram không khoá bot hàng giờ vì sửa tin quá dày",
                "Bị Telegram giới hạn: tool chờ đúng thời gian Telegram yêu cầu và tự sửa chậm lại, không gửi dồn thêm"]),
    ("1.24.1", ["Sửa: /update xong không thấy change log — giờ change log gửi riêng và tự thử lại tới khi gửi được",
                "Sửa: /per có lúc chỉ hiện ảnh biểu đồ — luôn gửi kèm bảng; Telegram lỗi tạm thời thì thử lại; có lỗi thì bot báo ra chat"]),
    ("1.24.0", ["/per → Position History: tên mỗi lệnh (vd ▸ Long ZKP) là nút bấm — mở ra Entry, giá đóng trung bình, ROI% và PnL của từng acc"]),
    ("1.23.1", ["Bỏ /setting, Rebalance và /mainkey — không dùng API key tài khoản chính vì lý do an toàn. Nếu bản 1.23.0 đã lưu key chính thì key đó được xoá khỏi máy"]),
    ("1.22.0", ["/status nhiều coin: mỗi coin có Health Bar / chart 1m riêng, nằm ngay trên bảng của coin đó",
                "Close Order và Edit TP & SL: khi có nhiều coin, chọn position trước (mỗi coin 1 dòng) rồi mới chọn % / TP / SL",
                "Nút \"▸ 5 acc\" mở chi tiết riêng cho từng coin"]),
    ("1.21.3", ["Lệnh /debug: xem tình trạng tự cập nhật của /status (lần sửa gần nhất, lỗi Telegram trả về, thời gian chờ) để tìm lỗi"]),
    ("1.21.2", ["/status: chữ \"5 acc\" trong ô bảng tổng giờ là nút bấm — bấm để mở / đóng bảng từng acc"]),
    ("1.21.1", ["/status: bỏ mục thu gọn và nút Chi tiết từng acc; thay bằng nút \"▸ 5 acc\" ngay dưới bảng tổng — bấm để mở / đóng bảng từng acc, không còn tự thu lại"]),
    ("1.21.0", ["Position bị đóng ngoài tool (dính TP, SL, thanh lý, hoặc bạn đóng tay trên Bybit): bot tự báo lý do + bảng PnL đã gồm phí từng acc",
                "Position History (/per) ghi lý do đóng của từng lần: 🏁 TP / 💀 SL / ☠️ Thanh lý / ✋ Đóng tay / 🤖 Tool"]),
    ("1.20.0", ["/status gọn: 1 dòng tổng hợp cả 5 acc (tổng size, entry trung bình, PnL % trung bình, tổng uPnL)",
                "Chi tiết từng acc nằm trong mục thu gọn — bấm \"▸ Chi tiết từng acc\" để mở / đóng"]),
    ("1.19.0", ["Chat gọn hơn: gõ /status, /per, /update, /start, /stop, /help thì tin cũ của chính lệnh đó (cả tin bạn gõ và tin bot trả lời) tự bị xoá, chỉ giữ bản mới nhất",
                "Bảng /status tự gửi sau khi vào lệnh cũng thay thế bảng /status cũ"]),
    ("1.18.1", ["Close Custom Size: tiêu đề ghi rõ đã đóng bao nhiêu và còn lại bao nhiêu; mỗi acc ghi \"Đóng X · còn Y\"",
                "Sau khi đóng, bot gửi luôn bảng /status mới để thấy position còn lại"]),
    ("1.18.0", ["Close Order có thêm nút Close Custom Size: hiện Total Size của cả 5 acc, bạn gõ số USDT muốn đóng, tool chia đều cho các acc",
                "Gõ quá nhỏ: báo size tối thiểu + nút Close Minimum. Gõ lớn hơn position: báo để nhập lại"]),
    ("1.17.2", ["Close Order: bấm 10% / 30% / 50% / 70% / 100% là đóng ngay, bỏ bước Xác nhận"]),
    ("1.17.1", ["Nút dưới /status phản hồi nhanh hơn: bấm Close Order, Edit TP & SL, chọn % … chỉ đổi hàng nút, không tải lại cả tin và ảnh",
                "Nút 1m Candle / Health Bar đổi ảnh ngay, không chờ vòng cập nhật"]),
    ("1.17.0", ["Vào lệnh chắc hơn: thiếu ký quỹ thì tool tự nâng đòn bẩy lên max của coin, vẫn thiếu thì giảm dần size — không còn báo lỗi bỏ dở",
                "Mạng tới Bybit chập chờn: tool tự gửi lại lệnh ngay, có mã chống trùng nên không bao giờ vào 2 lệnh"]),
    ("1.16.2", ["Vào thêm lệnh vào position đang mở cùng coin: tool tính đòn bẩy trên cả position và không hạ đòn bẩy, hết lỗi \"ab not enough for new leverage\"",
                "Nếu Bybit vẫn không cho đổi đòn bẩy, tin báo ghi đúng đòn bẩy thực tế của lệnh"]),
    ("1.16.1", ["Sửa lỗi Health Bar / chart 1m biến mất hẳn khỏi /status sau một lần Telegram lỗi tạm thời — giờ tự hiện lại sau ít giây",
                "Lỗi máy chủ Telegram (502/500) không còn làm tin /status ngừng cập nhật"]),
    ("1.16.0", ["/status có Health Bar: 💀 SL bên trái, 🏁 TP bên phải; lỗ thì thanh đỏ chạy từ entry về SL, lãi thì thanh xanh chạy về TP",
                "2 nút ngay dưới tiêu đề /status: 1m Candle / Health Bar — mặc định Health Bar",
                "Health Bar cập nhật theo giá mỗi ~3 giây; chart nến 1m vẫn ~15 giây"]),
    ("1.15.0", ["Lệnh mới /lev auto — tool tự chọn đòn bẩy thấp nhất vừa đủ để vào đúng size, bạn chỉ cần quan tâm size"]),
    ("1.14.2", ["/status bỏ dòng Chế độ · Đòn bẩy cho gọn"]),
    ("1.14.1", ["Lệnh bị từ chối vì size nhỏ hơn mức tối thiểu: tin lỗi có nút Open Minimum Order — mở lại đúng lệnh đó (coin, Long/Short, TP, SL) với size tối thiểu",
                "Size tối thiểu tính cả bước khối lượng của sàn + 3% dự phòng giá chạy, nên lệnh theo gợi ý không còn bị từ chối"]),
    ("1.14.0", ["Sau khi /buy, /sell, /buyall, /sellall (và lệnh từ kênh) vào lệnh thành công, bot tự gửi bảng /status ngay bên dưới — không cần gõ /status",
                "Lỗi \"minimum order value\" của Bybit giờ có gợi ý size tối thiểu và lệnh gõ lại"]),
    ("1.13.2", ["Tin báo đóng position (/close, Close Order 100%) gọn như bảng /status: 3 cột, PnL % dưới tên acc, tên coin rút gọn, Size làm tròn, dòng Fee ở cuối"]),
    ("1.13.1", ["Thêm nút Remove TP (dưới Edit TP) và Remove SL (dưới Edit SL) — gỡ TP/SL của mọi position trên mọi acc"]),
    ("1.13.0", ["Nút dưới /status: Close Partial Position đổi thành Close Order — bấm mới bung hàng 10/30/50/70/100%",
                "Nút mới Edit TP & SL → Edit TP / Edit SL → 1/3/5/7/10% tính từ giá entry, áp dụng cho mọi position trên mọi acc"]),
    ("1.12.2", ["/status còn 3 cột: PnL % nằm dưới tên acc (chỉ hiện khi có position)",
                "Position ghi gọn: Long EVAA x5 · Size 300 (làm tròn, bỏ chữ USDT)", "Dòng Total fee đổi tên thành Fee"]),
    ("1.12.1", ["/status gọn hơn: bỏ cột Phí, thêm dòng Total fee ở cuối bảng",
                "Cột PnL USDT đổi tên thành uPnL; chấm 🟢/🔴 nằm cùng dòng với PnL %"]),
    ("1.12.0", ["/status có chart nến 1 phút (60 nến gần nhất) của coin đang mở, kèm vạch ENTRY / TP / SL",
                "Chart tự cập nhật khoảng 15 giây/lần cho đến khi mọi sub account đóng hết position",
                "Đang mở nhiều coin thì vẽ coin có size lớn nhất"]),
    ("1.11.1", ["Bỏ dòng Total fee ở /per và Position History (PnL đã gồm phí)"]),
    ("1.11.0", ["/per và Position History gọn hơn trên điện thoại: bỏ cột Fee, thêm dòng Total fee cuối bảng",
                "Chấm 🟢/🔴 nằm cùng dòng với số PnL; Position History ghi Long/Short và số acc (vd 4 acc)",
                "Biểu đồ balance: trục dọc không còn lặp cùng một số khi balance gần như không đổi",
                "Tiêu đề và dòng chú thích cuối tin ngắn lại"]),
    ("1.10.2", ["Rà soát toàn bộ số hiển thị: tối đa 2 số sau dấu chấm; giá entry/exit từ 1 trở lên cũng 2 số (vd 2003.12)",
                "Riêng giá coin dưới 1 USDT giữ 4 chữ số có nghĩa (vd 0.004321) để không bị hiện thành 0.00"]),
    ("1.10.1", ["PnL và phí hiện 2 số sau dấu chấm (vd -1.07) ở /per, Position History, /status, /close — bảng gọn hơn trên điện thoại"]),
    ("1.10.0", ["Lệnh mới /buyall #coin tp sl — mở Long toàn bộ vốn mỗi acc với đòn bẩy max của coin (size lớn nhất có thể)",
                "Lệnh mới /sellall #coin tp sl — giống /buyall nhưng mở Short",
                "Bỏ lệnh /allin (thay bằng /buyall); /buyall và /sellall không cần đặt /lev trước"]),
    ("1.9.0", ["/per có biểu đồ đường: total balance trung bình của các acc (1 day: mốc 4 giờ; week/month: mốc theo ngày)",
               "Tool tự ghi balance mỗi 5 phút để vẽ biểu đồ (dữ liệu bắt đầu từ bản này)"]),
    ("1.8.1", ["Mọi chỗ hiện size đều tính bằng USDT (/status, /close, /per, tin vào lệnh, tin báo lỗi)",
               "Position History ghi rõ tên acc khi không phải tất cả acc cùng đóng"]),
    ("1.8.0", ["Lệnh /per — performance của các acc với nút 1 day / This week / This Month",
               "Nút Position History — 5 position đóng gần nhất, gộp cả các acc"]),
    ("1.7.0", ["Lệnh /sell #coin size tp sl — mở Short (ngược với /buy): TP khi giá giảm tp%, SL khi giá tăng sl%"]),
    ("1.6.2", ["Realized PnL chỉ hiện khi còn position đang mở; đóng hết thì kết quả cả đợt nằm trong tin báo đóng",
               "Nút Close Partial Position chỉ hiện khi có position đang mở"]),
    ("1.6.1", ["Bảng /status gọn hơn: No Position, Avai, Last Update; bỏ dòng chú thích phí",
               "Realized PnL: dòng trên đổi tên thành PnL (đã gồm phí)"]),
    ("1.6.0", ["Tin /status có nút đóng một phần position: 10% / 30% / 50% / 70% / 100% (bấm xong phải Xác nhận)",
               "Sau khi đóng, đầu tin /status hiện Realized PnL: Profit or Loss và Total fee"]),
    ("1.5.2", ["Khi lệnh lỗi, bot thêm dòng 💡 gợi ý cách sửa: size tối thiểu, size tối đa theo số dư, lỗi API key…"]),
    ("1.5.1", ["Chỉ cập nhật khi bạn gõ /update (hoặc bấm nút trên tool) — bỏ tự động cập nhật",
               "/update trả về change log dạng rich message"]),
    ("1.5.0", ["Lệnh /update qua bot Telegram",
               "Bản mới được chạy thử trước khi thay; lỗi khi khởi động thì tự quay về bản cũ"]),
    ("1.4.2", ["Tự đồng bộ lại giờ với Bybit khi bị từ chối vì lệch giờ"]),
    ("1.4.1", ["/lev áp dụng cho mọi lệnh (/buy, /allin, lệnh kênh)", "Hiện đúng giá trị thật của lệnh sau khi làm tròn"]),
    ("1.4.0", ["Tin /status tự cập nhật ngay trong tin"]),
    ("1.3.0", ["Bot trả lời bằng rich message (bảng): /status, /close, /help, /start, /stop"]),
    ("1.2.0", ["/close báo phí và PnL thực tế từng acc"]),
    ("1.1.0", ["Vào lệnh nhanh hơn: giá có sẵn, đòn bẩy đặt song song với lệnh"]),
    ("1.0.9", ["Bot không còn lag khi kết nối tới Telegram bị treo"]),
    ("1.0.6", ["Lệnh /lev và /allin"]),
    ("1.0.5", ["Lệnh /help và /buy"]),
]


def ver_key(v):
    try:
        return tuple(int(x) for x in str(v).split("."))
    except Exception:
        return (0,)


def changelog_since(old=None, limit=6):
    """Cac ban moi hon `old` (old=None -> chi ban hien tai)."""
    if old is None:
        return CHANGELOG[:1]
    return [e for e in CHANGELOG if ver_key(old) < ver_key(e[0]) <= ver_key(VERSION)][:limit] or CHANGELOG[:1]


def changelog_msg(title, entries):
    """-> (ban chu, blocks rich message)"""
    T = [title] + [f"v{v}\n" + "\n".join(f"  • {c}" for c in ch) for v, ch in entries]
    blocks = [r_head(title),
              r_table(["Bản", "Thay đổi"], [[B(f"v{v}"), "\n".join(f"• {c}" for c in ch)] for v, ch in entries])]
    return "\n".join(T), blocks

import asyncio, contextvars, hashlib, hmac, html as htmllib, itertools, json, signal, socket, struct, zlib, math, os, re, sys, time, unicodedata, webbrowser
from collections import deque
from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from urllib.parse import urlencode, urlparse

import aiohttp
from aiohttp import web

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# --- Chay tren server (Linux + systemd) ---
# BABYBB_SERVER=1 : khong mo trinh duyet, /update dung git, cai dat qua Telegram, bao khi khoi dong lai
# BABYBB_DATA=dir : noi luu config.json / balance_log.csv (mac dinh: cung thu muc voi file nay)
# BABYBB_PORT=n   : cong giao dien web (0 = tat giao dien web)
SERVER = os.environ.get("BABYBB_SERVER", "") not in ("", "0")
DATA_DIR = os.path.abspath(os.environ.get("BABYBB_DATA") or BASE_DIR)
try:
    os.makedirs(DATA_DIR, exist_ok=True)
    if DATA_DIR != BASE_DIR:
        os.chmod(DATA_DIR, 0o700)
except Exception:
    pass
CONFIG_PATH = os.path.join(DATA_DIR, "config.json")
try:
    PORT = int(os.environ.get("BABYBB_PORT", "8787"))
except ValueError:
    PORT = 8787
GIT_MODE = SERVER and os.path.isdir(os.path.join(BASE_DIR, ".git"))
BAD_COMMIT = os.path.join(DATA_DIR, "bad_commit")       # ban loi khi khoi dong -> auto-deploy bo qua dung ban nay
START_T = time.time()
RESTART_CODE = 42
DEFAULT_UPDATE_URL = "https://raw.githubusercontent.com/meohocgioi/BabyBB/main/bybit_copy.py"
SAFETY = 0.95          # chi dung 95% so du de tinh don bay (chua phi)
SIGNAL_MAX_AGE = 60    # bo qua tin cu hon 60s

ENVS = {
    "mainnet": "https://api.bybit.com",
    "demo": "https://api-demo.bybit.com",
    "testnet": "https://api-testnet.bybit.com",
}

DEFAULT_CFG = {
    "env": "mainnet",
    "accounts": [],                 # [{name, key, secret}]
    "mode": "follow",               # follow = theo het lenh kenh | custom = chi theo coin
    "size_unit": 1000,              # size 1 trong lenh = 1000 USDT
    "custom_size": 1000,            # USDT gia tri position (che do custom)
    "custom_tp": 10,                # %
    "custom_sl": 2,                 # %
    "update_note": "",              # tin bao se gui qua bot sau khi khoi dong lai
    "realized": {"pnl": 0.0, "fee": 0.0, "n": 0},   # PnL da chot cua dot position hien tai
    "live_msg": None,               # [chat, message_id, rich] cua tin /status dang tu cap nhat
    "widgets": True,                # True = bot gui Rich Message (bang bieu), False = chu thuong
    "allin_lev": "",                # don bay /lev cho moi lenh: "" chua dat | so | "max"
    "channel_id": "", "channel_title": "",
    "bot_token": "", "bot_owner_id": "",
    "refresh": 3,                   # giay / lan sua /status trong 1 gio dau sau khi mo lenh
    "refresh_slow": 10,             # giay / lan sua /status sau do
    "plans": {},                    # Order Template dang chay: {"Acc1:EVAAUSDT": {...}} (nho lai khi khoi dong lai)
    "view": "hb2",                  # kieu hien thi /status: c1 (chart 1m) / hb (Bar v1 anh) / hb2 (Bar v2) / hb3 (Bar v3)                   # giay giua 2 lan tu cap nhat noi dung (/status, Health Bar, chart): 3 / 5 / 10
    "update_url": DEFAULT_UPDATE_URL,
    "running": False,
}

cfg = dict(DEFAULT_CFG)
logs = deque(maxlen=300)
status = {}            # name -> {balance, positions:[...], error}
instruments = {}       # symbol -> {step, min, maxmkt, tick, maxlev}
clients = []           # list[Bybit]
http = None            # aiohttp.ClientSession
order_lanes = []       # 2 session RIENG cho lenh vao / doi don bay: ket noi toi Bybit luon mo san (khong cho bat tay TLS)
lane_busy = [False, False]   # lan dang duoc goi giu ket noi -> lenh di lan con lai
lane_t = [0.0, 0.0]          # lan gan nhat moi lan duoc goi giu ket noi


def lane_trace():
    """Ghi lai yeu cau nao phai MO KET NOI MOI (thay vi dung ket noi co san) — de biet lenh cham do dau."""
    tc = aiohttp.TraceConfig()

    async def created(session, ctx, params):
        if isinstance(ctx.trace_request_ctx, dict):
            ctx.trace_request_ctx["new"] = True
    tc.on_connection_create_end.append(created)
    return tc


def order_session():
    """Session cho lenh: lan dang ranh, uu tien lan vua duoc goi giu ket noi gan nhat."""
    if len(order_lanes) < 2:
        return order_lanes[0] if order_lanes else None
    free = [i for i in (0, 1) if not lane_busy[i]]
    return order_lanes[max(free, key=lambda k: lane_t[k]) if free else 0]
FAST_PATHS = ("/v5/order/create", "/v5/position/set-leverage", "/v5/position/trading-stop")
order_ack = {"t": 0.0}  # luc Bybit nhan lenh cuoi cung cua lan vao lenh gan nhat
lane_stat = {}         # do toc do mang toi Bybit (lan giu ket noi 20 giay/lan): {"t", "ms": [...]}
order_stat = {}        # lan vao lenh gan nhat: {"t", "sym", "rt": [ms tung lan gui], "resend": so lan phai gui lai}
ALT_BASE = {"https://api.bybit.com": "https://api.bytick.com"}   # 2 dia chi chinh thuc cua Bybit (cung 1 he thong)
fast_base = None       # dia chi dang dung cho lenh neu NHANH HON dia chi mac dinh (tu do, tu chon) — None = mac dinh
margin_mode = {}       # ten acc -> REGULAR_MARGIN (cross) / ISOLATED_MARGIN / PORTFOLIO_MARGIN
hedge_accs = set()     # acc dang o hedge mode (positionIdx 1/2) -> lan sau gui dung ngay tu dau
time_offset = 0        # ms lech gio so voi Bybit
seen_msgs = deque(maxlen=200)
prices = {"t": 0.0, "map": {}}   # gia moi nhat cua tat ca hop dong (cap nhat moi giay)
lev_cache = {}                   # (ten acc, symbol) -> don bay da dat tren Bybit
risk_tiers = {}                  # symbol -> [(gia tri position toi da, don bay toi da cua bac)] — bac rui ro cua Bybit
RISK_ROOM = 0.98                 # chi dung 98% muc tran cua bac (Bybit tinh ca lenh dang cho + gia co the nhich len)
PRICE_MAX_AGE = 4


def hide_secrets(text):
    """Khong bao gio ghi token bot / API key ra log (loi mang co the chua ca URL kem token)."""
    text = str(text)
    try:
        tok = str(cfg.get("bot_token") or "")
        if len(tok) > 10:
            text = text.replace(tok, tok.split(":")[0] + ":***")
        for a in cfg.get("accounts") or []:
            for k in ("key", "secret"):
                v = str(a.get(k) or "")
                if len(v) > 6:
                    text = text.replace(v, "***")
    except Exception:
        pass
    return re.sub(r"(bot\d+:)[A-Za-z0-9_-]{20,}", r"\1***", text)


def log(msg):
    line = f"[{datetime.now().strftime('%H:%M:%S')}] {hide_secrets(msg)}"
    logs.appendleft(line)
    try:
        print(line, flush=True)
    except Exception:
        pass


def load_cfg():
    global cfg
    cfg = dict(DEFAULT_CFG)
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg.update(json.load(f))
        except Exception as e:
            log(f"Lỗi đọc config.json: {e}")
    if not str(cfg.get("update_url") or "").strip():
        cfg["update_url"] = DEFAULT_UPDATE_URL
    if not cfg.get("refresh_v2"):          # 1.36.3: mac dinh moi 3s (1 gio dau) -> 10s
        cfg.update(refresh=3, refresh_slow=10, refresh_v2=True)
        save_cfg()
    for k in ("wsot_init", "wsot_cal", "wsot_team"):       # WSOT 2026 da ket thuc (1.38.0)
        cfg.pop(k, None)
    for k, v in (cfg.get("lev_known") or {}).items():      # don bay da biet tu cac lan chay truoc
        try:
            n_, sym_ = k.split("|", 1)
            lev_cache[(n_, sym_)] = float(v)
        except Exception:
            pass
    had = [cfg.pop(k, None) for k in ("main_key", "main_secret")]
    if any(x is not None for x in had):    # ban 1.23.0 co the da luu API key tai khoan chinh -> xoa han
        save_cfg()


def save_cfg():
    """Ghi ra file tam (chi chu may doc duoc), day han xuong dia, roi moi thay file cu -> mat dien giua chung khong hong config."""
    tmp = CONFIG_PATH + ".tmp"
    data = json.dumps(cfg, ensure_ascii=False, indent=2)
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(data)
        f.flush()
        try:
            os.fsync(f.fileno())
        except OSError:
            pass
    os.replace(tmp, CONFIG_PATH)


# --- systemd: bao "da san sang" + nhip song (watchdog) + dung em ---
def sd_notify(msg):
    addr = os.environ.get("NOTIFY_SOCKET")
    if not addr:
        return
    try:
        if addr[0] == "@":
            addr = "\0" + addr[1:]
        with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as sk:
            sk.sendto(msg.encode(), addr)
    except Exception:
        pass


async def watchdog_loop():
    """Vong lap chinh con chay thi con gui nhip song; treo -> systemd tu khoi dong lai (WatchdogSec)."""
    try:
        every = max(5.0, int(os.environ.get("WATCHDOG_USEC", "0")) / 1e6 / 3)
    except ValueError:
        every = 30.0
    while True:
        sd_notify("WATCHDOG=1")
        await asyncio.sleep(every)


async def graceful_stop(why):
    """SIGTERM (systemctl restart / auto-deploy / server reboot): cho lenh dang vao/dong xong roi moi thoat."""
    if stopping["on"]:
        return
    stopping["on"] = True
    log(f"⏹ Nhận yêu cầu dừng ({why}) — chờ lệnh đang chạy xong rồi thoát")
    sd_notify("STOPPING=1")
    for _ in range(60):
        if not busy["n"]:
            break
        await asyncio.sleep(0.5)
    try:
        cfg["clean_stop"] = time.time()
        save_cfg()
    except Exception:
        pass
    os._exit(0)


stopping = {"on": False}


def git(*args, timeout=60):
    """Chay git trong thu muc tool. -> (ok, output)"""
    import subprocess
    try:
        r = subprocess.run(["git", "-C", BASE_DIR, *args], capture_output=True, timeout=timeout)
        return r.returncode == 0, (r.stdout + r.stderr).decode("utf-8", "replace").strip()
    except Exception as e:
        return False, f"{type(e).__name__}: {e}"


# ----------------------------------------------------------------------------
# Lenh Telegram:  m #coin size tp sl
# ----------------------------------------------------------------------------
CMD_RE = re.compile(
    r"^\s*m\s+#([A-Za-z0-9]+)"
    r"(?:\s+(\d+(?:[.,]\d+)?)\s+(\d+(?:[.,]\d+)?)\s+(\d+(?:[.,]\d+)?))?\s*$",
    re.I,
)


def parse_command(text):
    """Tra ve dict {coin, size, tp, sl} (size/tp/sl co the None) hoac None."""
    if not text:
        return None
    first = text.strip().splitlines()[0] if text.strip() else ""
    m = CMD_RE.match(first)
    if not m:
        return None
    f = lambda s: float(s.replace(",", ".")) if s else None
    return {"coin": m.group(1).upper(), "size": f(m.group(2)),
            "tp": f(m.group(3)), "sl": f(m.group(4))}


def plan_from_command(cmd):
    """Ap dung che do follow/custom -> (notional_usdt, tp%, sl%) hoac (None, ly do)."""
    if cfg["mode"] == "custom":
        return float(cfg["custom_size"]), float(cfg["custom_tp"]), float(cfg["custom_sl"])
    if cmd["size"] is None:
        return None, "lệnh thiếu size/tp/sl (chế độ theo kênh)"
    return cmd["size"] * float(cfg["size_unit"]), cmd["tp"], cmd["sl"]


# ----------------------------------------------------------------------------
# So hoc
# ----------------------------------------------------------------------------
def D(x):
    return Decimal(str(x))


def fmt(d):
    s = format(d, "f")
    return s.rstrip("0").rstrip(".") if "." in s else s


def floor_step(x, step):
    return (D(x) // step) * step


def round_tick(x, tick):
    return (D(x) / tick).quantize(Decimal(1), rounding=ROUND_HALF_UP) * tick


FEE_RESERVE = 0.0012   # phi mo + du phong phi dong (taker 0.055% x2)


def allin_plan(avail, want, maxlev):
    """All-in: (lev, notional) voi lev = min(want, max cua coin); want = None -> max."""
    lev = maxlev if want is None else min(float(want), maxlev)
    lev = max(1.0, lev)
    lev = int(lev) if lev == int(lev) else lev
    return lev, avail * 0.97 / (1 / lev + FEE_RESERVE)


def calc_leverage(notional, avail, maxlev):
    """Don bay nho nhat de mo du notional voi so du avail. Tra ve (lev, notional_thuc)."""
    usable = avail * SAFETY
    if usable <= 0:
        return None, 0
    lev = max(1, math.ceil(notional / usable))
    if lev > maxlev:
        lev = int(maxlev)
        notional = min(notional, usable * lev)
    return lev, notional


# ----------------------------------------------------------------------------
# Bybit V5 REST
# ----------------------------------------------------------------------------
class Bybit:
    def __init__(self, name, key, secret, base):
        self.name, self.key, self.secret, self.base = name, key, secret.encode(), base

    async def req(self, method, path, params=None, auth=True, host=None, timeout=None):
        r = await self._req(method, path, params, auth, host, timeout)
        if auth and is_time_error(r):
            # Dong ho may lech so voi Bybit -> dong bo lai ngay roi gui lai 1 lan
            await sync_time(force=True)
            r = await self._req(method, path, params, auth, host, timeout)
            if is_time_error(r):
                r["retMsg"] = "Lệch giờ với Bybit — tool đang tự đồng bộ lại, thử lại sau vài giây"
        return r

    async def _req(self, method, path, params=None, auth=True, host=None, timeout=None):
        params = params or {}
        headers = {}
        if method == "GET":
            payload = urlencode(params)
            url = self.base + path + ("?" + payload if payload else "")
            data = None
        else:
            payload = json.dumps(params, separators=(",", ":"))
            url = self.base + path
            data = payload
            headers["Content-Type"] = "application/json"
        if auth:
            ts = str(int(time.time() * 1000) + time_offset)
            recv = "10000"
            sign = hmac.new(self.secret, (ts + self.key + recv + payload).encode(),
                            hashlib.sha256).hexdigest()
            headers.update({"X-BAPI-API-KEY": self.key, "X-BAPI-TIMESTAMP": ts,
                            "X-BAPI-RECV-WINDOW": recv, "X-BAPI-SIGN": sign})
        global fast_base
        sess = order_session() if path in FAST_PATHS else None
        fast = sess is not None
        if not fast:
            sess = http
        alt = fast_base if (fast and fast_base and not host and ALT_BASE.get(self.base) == fast_base) else None
        if alt or host:
            url = (host or alt) + url[len(self.base):]     # host: dia chi du phong duoc chi dinh cho lan gui nay
        ctx = {}
        kw = {"timeout": aiohttp.ClientTimeout(total=timeout)} if timeout else {}   # mac dinh: 10 giay cua session
        try:
            async with sess.request(method, url, data=data, headers=headers, trace_request_ctx=ctx, **kw) as r:
                txt = await r.text()
        except Exception:
            if alt:
                fast_base = None           # dia chi phu truc trac -> lan gui lai (cung orderLinkId) di dia chi mac dinh
            raise
        try:
            j = json.loads(txt)
            if fast and isinstance(j, dict):
                j["_new"] = bool(ctx.get("new"))       # lenh nay phai mo ket noi moi?
            return j
        except Exception:
            return {"retCode": -1, "retMsg": f"HTTP {r.status}: {txt[:150]}"}

    async def balance(self):
        r = await self.req("GET", "/v5/account/wallet-balance", {"accountType": "UNIFIED"})
        if r.get("retCode") != 0:
            raise RuntimeError(r.get("retMsg"))
        a = r["result"]["list"][0]
        self.equity = None
        for k in ("totalEquity", "totalWalletBalance"):      # total balance (gom ca PnL dang mo)
            try:
                self.equity = float(a.get(k))
                break
            except (TypeError, ValueError):
                continue
        for k in ("totalAvailableBalance", "totalWalletBalance", "totalEquity"):
            try:
                return float(a.get(k))
            except (TypeError, ValueError):
                continue
        return 0.0

    async def positions(self):
        r = await self.req("GET", "/v5/position/list",
                           {"category": "linear", "settleCoin": "USDT", "limit": "200"})
        if r.get("retCode") != 0:
            raise RuntimeError(r.get("retMsg"))
        out = []
        for p in r["result"]["list"]:
            size = float(p.get("size") or 0)
            if size <= 0:
                continue
            avg = float(p.get("avgPrice") or 0)
            pnl = float(p.get("unrealisedPnl") or 0)
            value = avg * size
            out.append({"symbol": p["symbol"], "side": p["side"], "size": p["size"],
                        "avg": avg, "pnl": pnl,
                        "pct": (pnl / value * 100) if value else 0,
                        "lev": p.get("leverage"), "idx": int(p.get("positionIdx") or 0),
                        "fee": max(0.0, -float(p.get("curRealisedPnl") or 0)),
                        "tp": p.get("takeProfit"), "sl": p.get("stopLoss"),
                        "ts": p.get("trailingStop"), "act": p.get("activePrice")})
        return out


def public_client():
    return Bybit("public", "", "", ENVS.get(cfg["env"], ENVS["mainnet"]))


def rebuild_clients():
    global clients
    base = ENVS.get(cfg["env"], ENVS["mainnet"])
    clients = [Bybit(a.get("name") or f"Acc{i+1}", a["key"], a["secret"], base)
               for i, a in enumerate(cfg["accounts"]) if a.get("key") and a.get("secret")]
    lev_cache.clear()
    for k in list(status):
        if k not in [c.name for c in clients]:
            status.pop(k, None)


def is_time_error(r):
    return r.get("retCode") == 10002 or "timestamp" in str(r.get("retMsg", "")).lower()


_sync = {"t": 0.0, "lock": None}


async def sync_time(force=False):
    """Tinh do lech giua dong ho may va Bybit. Bybit tu choi lenh neu gio gui di
    som hon gio server qua 1 giay hoac tre hon 10 giay."""
    global time_offset
    if _sync["lock"] is None:
        _sync["lock"] = asyncio.Lock()
    async with _sync["lock"]:
        if time.time() - _sync["t"] < (1 if force else 20):
            return                     # vua dong bo xong (nhieu acc cung goi 1 luc)
        try:
            r = await public_client()._req("GET", "/v5/market/time", auth=False)
            server = int(int(r["result"]["timeNano"]) / 1e6)
            new = server - int(time.time() * 1000) - 300   # lui 300ms cho an toan
            if abs(new - time_offset) > 1500:
                log(f"🕒 Đồng hồ máy lệch {new / 1000:+.1f}s so với Bybit — đã tự bù")
            time_offset = new
            _sync["t"] = time.time()
        except Exception as e:
            log(f"Không đồng bộ được giờ Bybit: {e}")


def _store_instrument(it):
    try:
        instruments[it["symbol"]] = {
            "step": D(it["lotSizeFilter"]["qtyStep"]),
            "min": D(it["lotSizeFilter"]["minOrderQty"]),
            "maxmkt": D(it["lotSizeFilter"].get("maxMktOrderQty") or it["lotSizeFilter"]["maxOrderQty"]),
            "tick": D(it["priceFilter"]["tickSize"]),
            "maxlev": float(it["leverageFilter"]["maxLeverage"]),
            "minval": float(it["lotSizeFilter"].get("minNotionalValue") or 0),
        }
    except Exception:
        pass


def _store_tiers(rows):
    by = {}
    for it in rows:
        try:
            by.setdefault(it["symbol"], []).append((float(it["riskLimitValue"]), float(it["maxLeverage"])))
        except Exception:
            pass
    for sym, v in by.items():
        risk_tiers[sym] = sorted(v)
    return len(by)


async def load_tiers(symbol=None):
    """Bang bac rui ro (risk limit) cua Bybit: moi bac = gia tri position toi da + don bay toi da duoc dung o bac do."""
    pub, cursor, rows = public_client(), "", []
    while True:
        p = {"category": "linear"}
        if symbol:
            p["symbol"] = symbol
        if cursor:
            p["cursor"] = cursor
        r = await pub.req("GET", "/v5/market/risk-limit", p, auth=False)
        if r.get("retCode") != 0:
            raise RuntimeError(r.get("retMsg"))
        rows += r["result"].get("list") or []
        cursor = r["result"].get("nextPageCursor") or ""
        if not cursor or symbol:
            break
        await asyncio.sleep(0.2)             # ~15 coin / trang: di tu tu, khong tranh duong voi lenh
    return _store_tiers(rows)


async def risk_loop():
    """Lay san bang bac rui ro cua moi coin (lam moi 6 gio/lan) de luc vao lenh tinh duoc ngay don bay + size hop le."""
    while True:
        try:
            if clients:
                await load_tiers()
                await asyncio.sleep(6 * 3600)
                continue
        except Exception as e:
            log(f"Chưa lấy được bảng bậc rủi ro của Bybit ({str(e)[:80]}) — thử lại sau 5 phút")
        await asyncio.sleep(300 if clients else 5)


def tier_cap(symbol, lev):
    """Gia tri position toi da Bybit cho phep khi dat don bay lev (None = chua co bang bac rui ro cua coin nay)."""
    t = risk_tiers.get(symbol)
    if not t:
        return None
    ok = [v for v, ml in t if ml + 1e-9 >= float(lev)]
    return max(ok) if ok else 0.0


def risk_fits(symbol, lev, value):
    cap = tier_cap(symbol, lev)
    return cap is None or value <= cap * RISK_ROOM + 0.01


def risk_maxlev(symbol, value, maxlev):
    """Don bay cao nhat ma bac rui ro van cho mo position gia tri value (chua co bang -> max cua coin)."""
    t = risk_tiers.get(symbol)
    if not t:
        return maxlev
    ok = [ml for v, ml in t if v * RISK_ROOM >= value]
    return min(maxlev, max(ok) if ok else min(ml for _, ml in t))


def risk_reject(r):
    """Bybit tu choi vi gia tri position vuot tran cua bac rui ro o don bay dang dat."""
    m = str(r.get("retMsg", "")).lower()
    return r.get("retCode") in (110086, 110090, 3400139) or "risk tier" in m or "risk limit" in m


def qty_reject(r):
    """Bybit tu choi vi so luong cua 1 LENH qua lon (vuot khoi luong toi da cho 1 lenh market)."""
    m = str(r.get("retMsg", "")).lower()
    if risk_reject(r) or short_margin(r):
        return False
    q = any(w in m for w in ("qty", "quantity", "contracts", "order size", "order amount"))
    return "too large" in m or (q and any(w in m for w in ("max", "exceed", "upper limit")))


def limit_reject(r):
    """Loi dang 'vuot gioi han' khac cua Bybit (open interest, gioi han position...) -> thu lai voi size nho hon."""
    m = str(r.get("retMsg", "")).lower()
    if r.get("retCode") == 10006 or any(w in m for w in ("price", "rate limit", "too many", "lower", "below", "minimum",
                                                         "permission", "api key", "apikey", " ip")):
        return False                     # gioi han toc do / gia / muc toi thieu / quyen: giam size khong giai quyet duoc
    return r.get("retCode") in (110021, 110131) or any(w in m for w in ("limit", "exceed", "too large", "maximum"))


def split_qty(total, cap, step, minq):
    """Chia total thanh it lenh nhat, moi lenh <= cap (khoi luong toi da 1 lenh market), cac lenh bang nhau (lech toi da 1 buoc)."""
    if cap <= 0 or total <= cap:
        return [total]
    n = int((total / cap).to_integral_value(rounding="ROUND_CEILING"))
    base = floor_step(total / n, step)
    parts = [base] * n
    left = total - base * n
    i = 0
    while left >= step and i < n:
        if parts[i] + step <= cap:
            parts[i] += step
            left -= step
        i += 1
    return [p for p in parts if p >= minq] or [total]


def risk_plan(symbol, want, avail, lev0, maxlev, ex_val=0.0, cur=None, hint=None, shrink=1.0, only=None):
    """Don bay + size kha thi NHAT khi bi bac rui ro gioi han: don bay cao -> tran gia tri position thap,
    don bay thap -> can nhieu ky quy. Thu moi muc don bay, lay muc cho size lon nhat (<= want); bang nhau thi lay
    muc gan lev0 nhat. hint = 'ha don bay xuong N tro xuong' Bybit ghi trong loi. -> (lev, size)"""
    total = avail + (ex_val / cur if ex_val and cur else 0.0)

    def margin(L):                       # size them toi da theo ky quy (chua 5% du phong + phi), tinh ca position cu
        return max(0.0, (total * SAFETY - ex_val / L) / (1 / L + FEE_RESERVE))

    def tier(L):                         # size them toi da theo bac rui ro
        if hint is not None and L > hint + 1e-9:
            return 0.0
        cap = tier_cap(symbol, L)
        return float("inf") if cap is None else max(0.0, cap * RISK_ROOM - ex_val)
    if only is not None:
        cands = {float(only)}
    else:
        cands = {float(x) for x in range(1, int(maxlev) + 1)} | {float(lev0)}
        cands |= {ml for _, ml in risk_tiers.get(symbol) or []}
        if hint is not None:
            cands.add(float(hint))
        cands = {L for L in cands if 1 <= L <= maxlev + 1e-9}
    best = [(min(want, margin(L), tier(L)) * shrink, L) for L in sorted(cands)]
    top = max(v for v, _ in best)
    if top <= 0:
        return lev0, 0.0
    v, L = min(((v, L) for v, L in best if v >= top - max(0.01, top * 0.001)), key=lambda x: (abs(x[1] - float(lev0)), x[1]))
    return (int(L) if L == int(L) else L), v


async def load_instruments(symbol=None):
    pub, cursor, n = public_client(), "", 0
    while True:
        p = {"category": "linear", "limit": "1000"}
        if symbol:
            p["symbol"] = symbol
        if cursor:
            p["cursor"] = cursor
        r = await pub.req("GET", "/v5/market/instruments-info", p, auth=False)
        if r.get("retCode") != 0:
            raise RuntimeError(r.get("retMsg"))
        for it in r["result"]["list"]:
            if it.get("quoteCoin") == "USDT" and it.get("status") == "Trading":
                _store_instrument(it)
                n += 1
        cursor = r["result"].get("nextPageCursor") or ""
        if not cursor or symbol:
            break
    return n


resolve_err = {"msg": ""}      # lan tim hop dong gan nhat khong hoi duoc Bybit (loi mang) -> bao dung nguyen nhan


def coin_cands(coin):
    """Ten coin -> cac ten hop dong co the, theo thu tu uu tien: DUNG TEN truoc, roi cac kieu Bybit them so cho coin gia nho
    (1000PEPE, 10000SATS, 1000000MOG, SHIB1000 — van la chinh coin do). Coin ten toan so (#4): chi dung ten."""
    c = str(coin).upper()
    if re.match(r"^[0-9]+$", c):
        return [c + "USDT"]
    return [c + "USDT", "1000" + c + "USDT", "10000" + c + "USDT", "1000000" + c + "USDT", c + "1000USDT"]


def near_names(coin, k=3):
    """Khong thay hop dong -> vai ten gan giong dang co tren Bybit. Chi de GOI Y, tool khong tu chon thay nguoi dung."""
    c = str(coin).upper()
    if len(c) < 2:
        return []
    names = {s[:-4] for s in instruments if s.endswith("USDT") and "-" not in s and len(s) > 4}
    return sorted((n for n in names if n != c and (n.startswith(c) or n.endswith(c))), key=lambda n: (len(n), n))[:k]


async def resolve_symbol(coin):
    cands = coin_cands(coin)
    for s in cands:
        if s in instruments:
            return s
    # chua co trong danh sach (coin moi list / danh sach chua tai duoc) -> hoi truc tiep Bybit ca 4 cach viet, thu 2 luot
    resolve_err["msg"] = ""
    for _ in range(2):
        res = await asyncio.gather(*(asyncio.wait_for(load_instruments(x), 4) for x in cands), return_exceptions=True)
        for x in cands:
            if x in instruments:
                return x
        errs = [e for e in res if isinstance(e, NET_ERR) or (isinstance(e, Exception) and (      # loi mang / qua thoi gian /
                str(e).startswith("HTTP ") or any(w in str(e).lower() for w in TRANSIENT_WORDS)))]   # may chu Bybit dang loi
        if len(errs) < len(cands):
            return None                    # Bybit tra loi duoc: khong co hop dong nay that
        resolve_err["msg"] = str(errs[0]) or type(errs[0]).__name__
        await asyncio.sleep(0.2)
    return None


# ----------------------------------------------------------------------------
# Vao lenh
# ----------------------------------------------------------------------------
def lev_know(name, symbol, lev):
    """Ghi nho don bay dang dat tren Bybit (luu ca vao config de khoi dong lai van biet)."""
    lev = float(lev)
    if lev_cache.get((name, symbol)) != lev:
        lev_cache[(name, symbol)] = lev
        cfg.setdefault("lev_known", {})[f"{name}|{symbol}"] = lev
        try:
            save_cfg()
        except Exception:
            pass


async def margin_mode_loop():
    """Che do ky quy cua tung acc (Cross / Isolated) — de biet co can ep dung muc don bay hay khong."""
    while True:
        for c in list(clients):
            try:
                r = await c.req("GET", "/v5/account/info")
                m = (r.get("result") or {}).get("marginMode")
                if m:
                    margin_mode[c.name] = str(m)
            except Exception:
                pass
        await asyncio.sleep(600 if clients and all(c.name in margin_mode for c in clients) else 15)


async def set_lev(c, symbol, lev):
    """Dat don bay; tra ve None neu ok, nguoc lai tra ve thong bao loi. Loi mang / loi tam thoi cua Bybit -> thu lai 1 lan
    (don bay da doi roi thi lan sau Bybit bao 'khong doi' = ok)."""
    err = ""
    for k in range(2):
        try:
            r = await c.req("POST", "/v5/position/set-leverage",
                            {"category": "linear", "symbol": symbol,
                             "buyLeverage": f"{lev:g}", "sellLeverage": f"{lev:g}"}, timeout=ORDER_TIMEOUT)
        except Exception as e:
            err = str(e) or type(e).__name__
            await asyncio.sleep(0.1)
            continue
        if r.get("retCode") in (0, 110043):
            lev_know(c.name, symbol, lev)
            return None
        err = str(r.get("retMsg"))
        if not transient(r):
            break
        await asyncio.sleep(0.2)
    return err or "không đặt được đòn bẩy"


ORDER_WARM_EVERY = 8       # moi ket noi cho lenh duoc goi nhe 8 giay/lan (Bybit dong ket noi de khong qua ~20 giay)
_route = {"win": 0, "lose": 0, "warm": None, "every": ORDER_WARM_EVERY, "rounds": 0}


async def pick_route(base, i, n):
    """1 vong giu ket noi cho lan i: goi nhe n ket noi tren dia chi mac dinh (luon san sang) + do dia chi con lai.
    Dia chi phu nhanh hon >= 15% trong 3 vong lien tiep -> mo san du ket noi tren CA 2 lan roi moi chuyen lenh
    sang do; het nhanh hon / loi -> quay ve dia chi mac dinh. Ket noi nao bi Bybit dong (phai mo lai) -> goi day hon."""
    global fast_base
    sess = order_lanes[i]

    seen = {}

    async def ping(b):
        t, ctx = time.time(), {}
        async with sess.get(b + "/v5/market/time", trace_request_ctx=ctx) as r:
            await r.read()
            if b == base:
                h = r.headers
                key = (f"HTTP/{r.version.major}.{r.version.minor} · Connection: {h.get('Connection', '—')} · "
                       f"Keep-Alive: {h.get('Keep-Alive', '—')} · Server: {h.get('Server', '—')[:20]}")
                seen[key] = seen.get(key, 0) + 1
        ms = (time.time() - t) * 1000
        if ctx.get("new"):
            newc[b] = newc.get(b, 0) + 1
        return ms
    newc = {}

    async def burst(b, k):
        res = await asyncio.gather(*(ping(b) for _ in range(k)), return_exceptions=True)
        return sorted(x for x in res if isinstance(x, float))
    med = lambda m: m[len(m) // 2] if m else None
    alt = ALT_BASE.get(base)
    if not alt:
        fast_base, m_main, m_alt = None, await burst(base, n), []
    else:
        use_alt = fast_base == alt
        warming = _route["warm"] is not None
        m_main, m_alt = await asyncio.gather(burst(base, n), burst(alt, n if (use_alt or warming) else 3))
        a, b = med(m_main), med(m_alt)
        if use_alt:
            _route["lose"] = _route["lose"] + 1 if (b is None or (a is not None and b > a * 0.95)) else 0
            if b is None or _route["lose"] >= 3:
                fast_base = None
                _route.update(win=0, lose=0, warm=None)
                log(f"⚡ Lệnh quay về địa chỉ mặc định của Bybit ({base.split('//')[1]})")
        elif warming:
            if a is None or b is None or b >= a * 0.85:
                _route.update(win=0, warm=None)
            else:
                if len(m_alt) >= n - 1:
                    _route["warm"].add(i)
                if _route["warm"] >= {0, 1}:               # ca 2 lan da co san ket noi tren dia chi moi
                    fast_base = alt
                    _route.update(win=0, lose=0, warm=None)
                    log(f"⚡ Lệnh chuyển sang địa chỉ nhanh hơn của Bybit: {alt.split('//')[1]} ({b:.0f}ms so với {a:.0f}ms)")
        else:
            _route["win"] = _route["win"] + 1 if (a is not None and b is not None and b < a * 0.85) else 0
            if _route["win"] >= 3:
                _route["warm"] = set()
    cur, oth = (m_alt, m_main) if (alt and fast_base == alt) else (m_main, m_alt)
    if not cur:
        return
    host = alt if (alt and fast_base == alt) else base
    _route["rounds"] += 1
    hist = lane_stat.setdefault("hist", [])                # so ket noi phai mo lai o cac vong gan day
    hist.append(newc.get(host, 0))
    del hist[:-10]
    lane_stat.update(t=time.time(), ms=cur, cold=newc.get(host, 0), host=host, hdr=dict(seen),
                     other=(base if fast_base == alt else alt, med(oth), newc.get(base if fast_base == alt else alt, 0)) if alt else None)


async def order_lane_loop():
    """Giu san 2 ket noi / acc (+2) toi Bybit tren MOI lan rieng cho lenh; 2 lan duoc goi nhe so le nhau
    -> ket noi khong bi Bybit dong vi de khong, va luc nao cung co 1 lan ranh cho lenh.
    Luc /buy, /sell: lenh + doi don bay di ngay tren ket noi co san, khong phai mo ket noi moi (mat them 2 luot di-ve)."""
    i = 0
    while True:
        try:
            if len(order_lanes) == 2 and clients:
                lane_busy[i] = True
                try:
                    await pick_route(ENVS.get(cfg["env"], ENVS["mainnet"]), i, 2 * len(clients) + 2)
                finally:
                    lane_busy[i] = False
                    lane_t[i] = time.time()
        except Exception:
            pass
        i = 1 - i
        await asyncio.sleep(_route["every"] / 2)


# ===== Gui lenh qua WebSocket Trade cua Bybit: 1 ket noi co dinh / acc, luon mo, da dang nhap san =====
# Lenh la 1 tin nhan tren ket noi do (khong phai 1 yeu cau HTTP rieng) -> khong phu thuoc viec may chu trung gian
# cua Bybit co san ket noi phia sau hay khong. Khong gui duoc / khong thay tra loi -> gui lai bang REST voi
# CUNG orderLinkId (Bybit tu chan trung, khong bao gio vao 2 lenh).
WS_TRADE = {"https://api.bybit.com": "wss://stream.bybit.com/v5/trade",
            "https://api-testnet.bybit.com": "wss://stream-testnet.bybit.com/v5/trade"}    # Demo Trading: Bybit khong ho tro
WS_PONG_WAIT = 3
WS_PING_EVERY = 10
WS_ORDER_TIMEOUT = 2.5
WS_WARM_EVERY = 45         # "lam nong" duong lenh cua moi ket noi: lenh dau tien tren 1 ket noi WebSocket moi cham ~450ms
WS_GATEWAY_ERR = (10016, 10019, 10403, 10404, 10429, 20006)     # loi cua cong WebSocket: lenh CHUA duoc xu ly -> di REST
ws_trade = {}          # ten acc -> WsTrade
ws_http = None


def ws_on():
    return bool(cfg.get("ws_orders"))


class WsFail(Exception):
    """Lenh khong di duoc qua WebSocket. sent = True: co the lenh DA toi Bybit."""
    def __init__(self, sent):
        super().__init__("ws")
        self.sent = sent


class WsTrade:
    def __init__(self, c):
        self.c, self.ws, self.ok, self.pending = c, None, False, {}
        self.rt, self.err, self.since, self.ping_t = deque(maxlen=60), "", 0.0, 0.0
        self.warm0, self.warm = None, deque(maxlen=40)     # thoi gian lan lam nong dau tien / cac lan sau (yeu cau huy)
        self.warmc0, self.warmc = None, deque(maxlen=40)   # nhu tren, cho duong LENH VAO (lenh thu bi tu choi)
        self.warm_create, self.reconn = True, -1           # reconn: so lan phai ket noi lai tu khi chay
        self.task = asyncio.create_task(self.run())

    def ready(self):
        if self.ping_t and time.time() - self.ping_t > WS_PONG_WAIT:
            return False                   # ping gui di qua 3 giay chua thay tra loi: ket noi co the da chet lang -> lenh di duong thuong
        return self.ok and self.ws is not None and not self.ws.closed

    async def _warm(self):
        """Gui 1 yeu cau HUY mot lenh KHONG TON TAI (Bybit tra loi 'khong co lenh nay', khong anh huong gi) de duong
        xu ly lenh cua ket noi nay duoc mo san: lenh that dau tien khong phai ganh ~450ms khoi dong. Lap lai 45s/lan
        de giu nong va do xem duong lenh co bi nguoi lai khong. Xong lan dau moi cho phep gui lenh that qua ket noi."""
        first = True
        try:
            while True:
                t = time.time()
                try:
                    await self._call("order.cancel", {"category": "linear", "symbol": "BTCUSDT",
                                                      "orderLinkId": "bbwarm" + os.urandom(6).hex()}, 4)
                    ms = (time.time() - t) * 1000
                    if first:
                        self.warm0 = ms
                    else:
                        self.warm.append(ms)
                except WsFail:
                    pass
                await self._warm_create(first)
                if first:
                    first, self.ok, self.since = False, True, time.time()
                await asyncio.sleep(WS_WARM_EVERY)
        except Exception:
            pass

    async def _warm_create(self, first):
        """Lam nong rieng duong LENH VAO bang 1 lenh thu CHAC CHAN bi tu choi: so luong nho hon muc toi thieu cua san,
        lai la lenh chi-giam (reduce-only), Limit PostOnly o gia 1 USDT -> khong the khop, khong tao position.
        Neu Bybit bat ngo nhan lenh thu -> huy ngay va thoi khong lam nong kieu nay nua."""
        if not self.warm_create:
            return
        link = "bbwarm" + os.urandom(6).hex()
        t = time.time()
        try:
            r = await self._call("order.create", {
                "category": "linear", "symbol": "BTCUSDT", "side": "Buy", "orderType": "Limit", "price": "1",
                "qty": "0.000001", "timeInForce": "PostOnly", "reduceOnly": True, "positionIdx": 0,
                "orderLinkId": link}, 4)
        except WsFail:
            return
        ms = (time.time() - t) * 1000
        if r.get("retCode") == 0:
            self.warm_create = False
            log(f"⚠️ WebSocket {self.c.name}: Bybit nhận lệnh thử làm nóng (không mong đợi) — đã huỷ lệnh thử và tắt kiểu làm nóng này")
            try:
                await self._call("order.cancel", {"category": "linear", "symbol": "BTCUSDT", "orderLinkId": link}, 4)
            except WsFail:
                pass
            return
        if first:
            self.warmc0 = ms
        else:
            self.warmc.append(ms)

    async def _ping(self, ws):
        try:
            while True:
                await asyncio.sleep(WS_PING_EVERY)
                if self.ping_t:            # ping truoc (10 giay truoc) van chua co tra loi -> ket noi da chet: dong, run() se mo lai
                    await ws.close()
                    return
                self.ping_t = time.time()
                await ws.send_str('{"op":"ping"}')
        except Exception:
            pass

    async def run(self):
        while True:
            url = WS_TRADE.get(getattr(self.c, "base", None))
            if not url or ws_http is None:
                await asyncio.sleep(5)
                continue
            ws = pinger = warmer = None
            try:
                ws = await asyncio.wait_for(ws_http.ws_connect(url, heartbeat=None), 10)
                exp = int(time.time() * 1000) + time_offset + 10000
                sign = hmac.new(self.c.secret, f"GET/realtime{exp}".encode(), hashlib.sha256).hexdigest()
                await ws.send_str(json.dumps({"op": "auth", "args": [self.c.key, exp, sign]}))
                m = await asyncio.wait_for(ws.receive(), 10)
                j = json.loads(m.data) if m.type == aiohttp.WSMsgType.TEXT else {}
                if j.get("retCode") != 0:
                    raise RuntimeError(f"đăng nhập bị từ chối: {j.get('retMsg') or m.type}")
                self.ws, self.ping_t = ws, 0.0     # self.ok bat len sau khi lam nong xong (trong _warm)
                self.reconn += 1
                if self.err:
                    log(f"WebSocket lệnh {self.c.name}: đã kết nối lại")
                self.err = ""
                pinger = asyncio.create_task(self._ping(ws))
                warmer = asyncio.create_task(self._warm())
                async for m in ws:
                    if m.type != aiohttp.WSMsgType.TEXT:
                        continue
                    j = json.loads(m.data)
                    if j.get("op") == "pong" or j.get("ret_msg") == "pong":
                        if self.ping_t:
                            self.rt.append((time.time() - self.ping_t) * 1000)
                            self.ping_t = 0.0
                        continue
                    fut = self.pending.pop(j.get("reqId"), None)
                    if fut is not None and not fut.done():
                        fut.set_result(j)
                raise RuntimeError("Bybit đóng kết nối")
            except asyncio.CancelledError:
                raise
            except Exception as e:
                msg = hide_secrets(f"{type(e).__name__}: {str(e)[:80]}")
                if msg != self.err:
                    log(f"WebSocket lệnh {self.c.name}: {msg} — trong lúc chờ kết nối lại, lệnh đi đường thường")
                self.err = msg
            finally:
                self.ok, self.ws, self.ping_t = False, None, 0.0
                for t_ in (pinger, warmer):
                    if t_:
                        t_.cancel()
                for f in self.pending.values():
                    if not f.done():
                        f.set_exception(WsFail(True))
                self.pending.clear()
                if ws is not None:
                    try:
                        await ws.close()
                    except Exception:
                        pass
            await asyncio.sleep(3)

    async def order(self, body):
        """Gui 1 lenh, cho Bybit tra loi. -> dict giong REST ({retCode, retMsg, result})."""
        if not self.ready():
            raise WsFail(False)
        return await self._call("order.create", body, WS_ORDER_TIMEOUT)

    async def _call(self, op, body, timeout):
        if self.ws is None or self.ws.closed:
            raise WsFail(False)
        rid = os.urandom(12).hex()
        fut = asyncio.get_running_loop().create_future()
        self.pending[rid] = fut
        msg = {"reqId": rid, "header": {"X-BAPI-TIMESTAMP": str(int(time.time() * 1000) + time_offset),
                                        "X-BAPI-RECV-WINDOW": "10000"},
               "op": op, "args": [body]}
        try:
            await self.ws.send_str(json.dumps(msg, separators=(",", ":")))
        except Exception:
            self.pending.pop(rid, None)
            raise WsFail(True)
        try:
            j = await asyncio.wait_for(fut, timeout)
        except asyncio.TimeoutError:
            self.pending.pop(rid, None)
            raise WsFail(True)
        return {"retCode": j.get("retCode"), "retMsg": j.get("retMsg"), "result": j.get("data") or {}, "_ws": True}


async def ws_order(c, body):
    """Thu gui lenh qua WebSocket. -> (ket qua | None neu phai di REST, co_the_da_gui)."""
    wt = ws_trade.get(c.name)
    if not ws_on() or wt is None or wt.c is not c or not wt.ready():
        return None, False
    try:
        r = await wt.order(body)
    except WsFail as e:
        log(f"WebSocket lệnh {c.name}: không thấy trả lời — gửi lại bằng đường thường (cùng mã lệnh, không vào trùng)")
        return None, e.sent
    if is_time_error(r):
        return None, False
    if r.get("retCode") in WS_GATEWAY_ERR:
        return None, True                  # cong WebSocket bao loi: lenh CO THE da toi noi -> REST bao 'trung' = da vao
    return r, False


def is_dup(r):
    return r.get("retCode") == 110072 or "duplicate" in str(r.get("retMsg", "")).lower()


NET_ERR = (asyncio.TimeoutError, aiohttp.ClientError, OSError)


ORDER_TIMEOUT = 4          # giay cho 1 lan gui lenh / doi don bay bang duong thuong (binh thuong 0.1-0.25 giay)
SERVER_ERR = (10000, 10016, 131001)       # may chu Bybit loi / qua thoi gian: lenh CO THE da duoc nhan


def server_err(r):
    m = str(r.get("retMsg", "")).lower()
    return r.get("retCode") in SERVER_ERR or (r.get("retCode") == -1 and (m.startswith("http 5") or m.startswith("http 429")))


async def rest_order(c, body, maybe=False, stat=None):
    """Gui lenh bang duong thuong (REST): dia chi chinh -> thu lai -> dia chi du phong chinh thuc cua Bybit -> dia chi chinh.
    Loi mang, qua thoi gian (4 giay) hay may chu Bybit bao loi (HTTP 5xx, 'server error') deu duoc gui lai.
    Moi lan gui dung CUNG orderLinkId nen Bybit tu chan trung: lan truoc da toi noi thi lan sau bao 'trung' = da vao lenh."""
    alt = ALT_BASE.get(getattr(c, "base", None))
    err, sent, last, slow, alt_used = "", bool(maybe), None, False, False
    for k in range(4 if alt else 3):
        # Thu tu: dia chi chinh -> (loi tuc thi: thu lai dia chi chinh; bi TREO het 4 giay: sang ngay dia chi du phong) -> ...
        host = None
        if alt and not alt_used and k and (slow or k >= 2):
            host, alt_used = alt, True
        try:
            t_req = time.time()
            r = await c.req("POST", "/v5/order/create", body, timeout=ORDER_TIMEOUT, **({"host": host} if host else {}))
        except NET_ERR as e:
            err, sent = type(e).__name__, True
            slow = isinstance(e, asyncio.TimeoutError) or time.time() - t_req > ORDER_TIMEOUT * 0.8
            if k == 0 and not slow:
                await asyncio.sleep(0.15)
            continue
        if stat is not None:
            stat.setdefault("rt", []).append((time.time() - t_req) * 1000)
            if isinstance(r, dict) and r.get("_new"):
                stat["new"] = stat.get("new", 0) + 1
        if host and r.get("retCode") == 0:
            log(f"{c.name}: không tới được {c.base.split('//')[-1]} ({err}) — lệnh đã gửi qua địa chỉ dự phòng {host.split('//')[-1]}")
        if sent and is_dup(r):
            return {"retCode": 0, "retMsg": "OK"}           # lan gui truoc da toi Bybit va da vao lenh
        if server_err(r):
            err, sent, last = str(r.get("retMsg"))[:60], True, r
            await asyncio.sleep(0.15 * (k + 1))
            continue
        return r
    return last or {"retCode": -1, "retMsg": f"mạng tới Bybit lỗi: {err or 'không gửi được'}"}


async def send_order(c, body, stat=None):
    """Gui 1 lenh: WebSocket truoc (neu bat va dang ket noi), khong duoc thi duong thuong. Bybit bao loi TAM THOI
    (qua tai, dang xu ly, gioi han toc do, dang quyet toan...) -> cho mot nhip roi gui lai DUNG lenh do, cung orderLinkId:
    neu lan truoc thuc ra da vao thi Bybit bao 'trung' va tool hieu la da vao — khong bao gio vao 2 lan.
    -> (ket qua, co di qua WebSocket khong)"""
    t0, sent, via, r = time.time(), False, False, {"retCode": -1, "retMsg": "không gửi được"}
    for k in range(4):
        t_req = time.time()
        r, maybe = await ws_order(c, body)
        if r is not None:
            via = True
            if stat is not None:
                stat.setdefault("rt", []).append((time.time() - t_req) * 1000)
                stat["ws"] = stat.get("ws", 0) + 1
        else:
            r = await rest_order(c, body, maybe or sent, stat)
        if sent and is_dup(r):
            return {"retCode": 0, "retMsg": "OK"}, via
        if not transient(r) or time.time() - t0 > 6:
            return r, via
        sent = True
        if stat is not None:
            stat["wait"] = stat.get("wait", 0) + 1
        await asyncio.sleep(0.4 if r.get("retCode") == 10006 else 0.15 * (k + 1))
    return r, via


async def ws_trade_loop():
    """Moi acc 1 ket noi WebSocket Trade; doi danh sach acc / API key -> mo lai."""
    while True:
        try:
            cur = {c.name: c for c in clients}
            for n in [n for n, w in ws_trade.items() if cur.get(n) is not w.c]:
                ws_trade.pop(n).task.cancel()
            for c in clients:
                if c.name not in ws_trade and WS_TRADE.get(getattr(c, "base", None)):
                    ws_trade[c.name] = WsTrade(c)
        except Exception:
            pass
        await asyncio.sleep(2)


FILL_FINAL = ("Filled", "Cancelled", "PartiallyFilledCanceled", "Rejected", "Deactivated")
TOPUP_MAX = 2              # so lan gui bu toi da cho phan lenh khong khop
fill_notes = {"lines": [], "task": None}


def fill_note(line):
    """Bao ve Telegram chuyen khop thieu / gui bu / TP-SL: gom cac dong cua nhieu acc thanh 1 tin (gui sau 1.5 giay)."""
    log(line)
    fill_notes["lines"].append(line)

    async def flush():
        await asyncio.sleep(1.5)
        lines, fill_notes["lines"], fill_notes["task"] = fill_notes["lines"], [], None
        if lines:
            await notify("\n".join(lines))
    if fill_notes["task"] is None:
        fill_notes["task"] = asyncio.create_task(flush())


async def order_state(c, symbol, link, timeout=4):
    """Trang thai THAT cua 1 lenh theo ma lenh -> {status, qty, done, why} neu Bybit co lenh nay;
    False neu Bybit tra loi duoc va KHONG co lenh nay; None neu khong hoi duoc (mang / may chu loi)."""
    asked = False
    for path in ("/v5/order/realtime", "/v5/order/history"):
        try:
            r = await c.req("GET", path, {"category": "linear", "symbol": symbol, "orderLinkId": link}, timeout=timeout)
        except Exception:
            continue
        if r.get("retCode") != 0:
            continue
        asked = True
        for it in (r.get("result") or {}).get("list") or []:
            if it.get("orderLinkId") == link:
                try:
                    return {"status": str(it.get("orderStatus")), "qty": D(it.get("qty") or "0"),
                            "done": D(it.get("cumExecQty") or "0"), "why": str(it.get("rejectReason") or "")}
                except Exception:
                    return None
    return False if asked else None


def unsure(r):
    """Khong biet lenh da toi Bybit hay chua (mat mang, qua thoi gian, may chu bao loi). Luc nay KHONG duoc dat lenh moi
    thay the khi chua hoi lai Bybit theo ma lenh — lenh cu co the da vao, dat them la vao gap doi."""
    return r.get("retCode") == -1 or server_err(r)


async def late_check(c, symbol, side, link, q, idx, tp, sl, price):
    """Lenh gui dung luc mat mang toi Bybit, khong ro da vao chua: hoi lai dan (toi ~40 giay) roi bao ket qua that."""
    coin = coin_of(symbol)
    try:
        for w in (2, 4, 8, 12, 15):
            await asyncio.sleep(w)
            st_ = await order_state(c, symbol, link)
            if st_:
                px = float(prices["map"].get(symbol) or price)
                if st_["done"] > 0:
                    fill_note(f"ℹ️ {c.name}: lệnh {side_vn(side)} {coin} gửi lúc mạng lỗi thực ra ĐÃ vào (~{float(st_['done']) * px:.0f} USDT) "
                              f"— tool đang đặt lại TP/SL theo entry.")
                    spawn(fix_tpsl(c, symbol, tp, sl, idx, side))
                else:
                    fill_note(f"ℹ️ {c.name}: lệnh {side_vn(side)} {coin} gửi lúc mạng lỗi đã tới Bybit nhưng KHÔNG khớp — có thể gửi lại lệnh.")
                return
            if st_ is False:
                fill_note(f"ℹ️ {c.name}: lệnh {side_vn(side)} {coin} gửi lúc mạng lỗi KHÔNG vào (Bybit không nhận được) — có thể gửi lại lệnh.")
                return
        fill_note(f"⚠️ {c.name}: vẫn chưa hỏi được Bybit lệnh {side_vn(side)} {coin} đã vào hay chưa — xem /status trước khi gửi lại.")
    except Exception as e:
        log(f"⚠️ {c.name}: kiểm tra lại lệnh {symbol}: {type(e).__name__}: {str(e)[:80]}")


async def confirm_fill(c, symbol, side, links, idx, tp, sl, price, q_before, via_ws, opp, round_=0):
    """Bybit tra loi 'da NHAN lenh' chu chua chac da KHOP: lenh market duoc doi thanh lenh IOC co gioi han truot gia,
    phan khong khop (so lenh mong / gia chay qua bien do) bi huy. Hoi lai trang thai tung lenh theo ma lenh; con thieu
    thi gui bu phan thieu (toi da TOPUP_MAX lan) roi bao so thuc te. Chi gui bu khi CA trang thai lenh VA position deu
    cho thay con thieu -> khong bao gio vao gap doi; position vua bi dong / giam thi khong gui bu."""
    try:
        ins, coin = instruments[symbol], coin_of(symbol)
        states = {}
        for wait in (0.35, 0.55, 1.1, 2.0):
            await asyncio.sleep(wait)
            todo = [l for l, _ in links if states.get(l, {}).get("status") not in FILL_FINAL]
            for l, st_ in zip(todo, await asyncio.gather(*(order_state(c, symbol, l) for l in todo))):
                if st_:
                    states[l] = st_
            if all(states.get(l, {}).get("status") in FILL_FINAL for l, _ in links):
                break

        async def pos_q():
            return sum(float(p["size"]) for p in await c.positions() if p["symbol"] == symbol and p["side"] == side)
        final = [(l, q) for l, q in links if states.get(l, {}).get("status") in FILL_FINAL]
        if not final:
            if links and not opp and round_ == 0:      # khong hoi duoc trang thai lenh -> it nhat xem position co tang khong
                if not (await pos_q() > q_before * (1 + 1e-9) + 1e-12):
                    fill_note(f"⚠️ {c.name}: Bybit đã nhận lệnh {side_vn(side)} {symbol}" + (" qua WebSocket" if via_ws else "")
                              + " nhưng position chưa tăng — xem /status; nếu thiếu thì gõ lại lệnh."
                              + (" Có thể tắt WebSocket trong /setting." if via_ws else ""))
            return
        want = sum(q for _, q in final)
        done = sum(min(states[l]["done"], q) for l, q in final)
        short = want - done
        px = float(prices["map"].get(symbol) or price)
        usd = lambda q: float(q) * px
        if short < ins["min"] or short < want * D("0.005") or usd(short) < float(ins.get("minval") or 0):
            if round_:
                fill_note(f"ℹ️ {c.name}: lệnh {coin} lần đầu khớp thiếu (sổ lệnh mỏng / giá chạy nhanh) → tool đã gửi bù, đã đủ size.")
            return
        base, now_q = D(str(q_before)), None
        if not opp:
            now_q = D(str(await pos_q()))
            tol = max(ins["step"] * 2, want * D("0.005"))
            if now_q >= base + want - short / 2:        # position da du: so lieu lenh chua kip cap nhat -> khong lam gi
                log(f"{c.name}: Bybit báo lệnh {coin} khớp thiếu nhưng position đã đủ — không gửi bù")
                return
            if now_q < base + done - tol:               # position nho hon ca phan da khop: vua bi dong / giam -> khong gui bu
                fill_note(f"⚠️ {c.name}: lệnh {coin} chỉ khớp ~{usd(done):.0f}/{usd(want):.0f} USDT; position vừa bị đóng/giảm nên tool KHÔNG gửi bù.")
                return
        if round_ >= TOPUP_MAX:
            fill_note(f"⚠️ {c.name}: {coin} còn thiếu ~{usd(short):.0f} USDT sau {TOPUP_MAX} lần gửi bù — sổ lệnh mỏng hoặc giá chạy quá "
                      f"biên độ trượt giá của Bybit. Size thật xem ở /status.")
            return
        d = 1 if side == "Buy" else -1
        body = {"category": "linear", "symbol": symbol, "side": side, "orderType": "Market", "positionIdx": idx}
        tpsl = {}
        if tp:
            tpsl["takeProfit"] = fmt(round_tick(D(px) * (1 + d * D(tp) / 100), ins["tick"]))
        if sl:
            tpsl["stopLoss"] = fmt(round_tick(D(px) * (1 - d * D(sl) / 100), ins["tick"]))
        if tpsl:
            tpsl["tpslMode"] = "Full"
        new_links, rej = [], None
        pos_dirty[c.name] = time.time()
        for q in split_qty(floor_step(short, ins["step"]), ins["maxmkt"], ins["step"], ins["min"]):
            link = f"bbt{os.urandom(8).hex()}"
            r, _ = await send_order(c, {**body, **tpsl, "qty": fmt(q), "orderLinkId": link})
            if r.get("retCode") != 0 and tpsl and not short_margin(r) and not risk_reject(r) and not permanent(r) \
                    and not unsure(r):                 # (khong ro lenh bu da toi chua thi KHONG dat lenh moi thay the)
                link = f"bbt{os.urandom(8).hex()}"
                r, _ = await send_order(c, {**body, "qty": fmt(q), "orderLinkId": link})
            if r.get("retCode") != 0:
                rej = r
                break
            new_links.append((link, q))
        if not new_links:
            fill_note(f"⚠️ {c.name}: lệnh {coin} chỉ khớp ~{usd(done):.0f}/{usd(want):.0f} USDT; gửi bù bị Bybit từ chối: "
                      f"{str((rej or {}).get('retMsg'))[:80]}. Size thật xem ở /status.")
            return
        log(f"{c.name}: lệnh {coin} khớp thiếu ~{usd(short):.0f} USDT → gửi bù lần {round_ + 1}")
        spawn(fix_tpsl(c, symbol, tp, sl, idx, side))
        await confirm_fill(c, symbol, side, new_links, idx, tp, sl, price,
                           float(now_q) if now_q is not None else q_before, via_ws, opp, round_ + 1)
    except Exception as e:
        log(f"⚠️ {c.name}: kiểm tra khớp lệnh {symbol}: {type(e).__name__}: {str(e)[:80]}")


async def price_loop():
    """Lay gia tat ca hop dong moi giay de luc vao lenh khong phai hoi gia nua."""
    while True:
        try:
            if clients:
                r = await public_client().req("GET", "/v5/market/tickers", {"category": "linear"}, auth=False)
                if r.get("retCode") == 0:
                    m = {}
                    for t in r["result"]["list"]:
                        try:
                            m[t["symbol"]] = float(t["lastPrice"])
                        except Exception:
                            pass
                    prices["map"], prices["t"] = m, time.time()
        except Exception:
            pass
        await asyncio.sleep(1)


ORDER_PRICE_AGE = 8    # vao lenh: gia cu toi 8 giay van dung de tinh so luong (TP/SL duoc dat lai theo entry that sau khi khop)


STALE_PRICE_OK = 120   # khong hoi duoc gia moi: gia cu toi 2 phut van dung duoc de tinh so luong (lech gia = lech size tuong ung)


async def get_price(symbol):
    """Gia de tinh so luong coin tu size USDT. Gia vong cap nhat (1 giay/lan) con moi thi dung luon; khong thi hoi Bybit
    (toi da 2.5 giay moi lan, lan 2 qua dia chi du phong); van khong duoc thi dung gia cu toi 2 phut thay vi bo lenh.
    TP/SL luon duoc dat lai theo gia entry that sau khi khop nen gia nay chi anh huong do chinh xac cua size."""
    m = prices["map"]
    if time.time() - prices["t"] <= ORDER_PRICE_AGE and symbol in m:
        return m[symbol], None
    err = ""
    alt = ALT_BASE.get(ENVS.get(cfg["env"], ENVS["mainnet"]))
    for host in (None, alt):
        r = None
        try:
            r = await public_client().req("GET", "/v5/market/tickers", {"category": "linear", "symbol": symbol},
                                          auth=False, timeout=2.5, **({"host": host} if host else {}))
            px = float(r["result"]["list"][0]["lastPrice"])
            if px > 0:
                return px, None
            err = "giá = 0"
        except Exception as e:
            err = str((r or {}).get("retMsg") or e or type(e).__name__)
    if symbol in m and m[symbol] > 0 and time.time() - prices["t"] <= STALE_PRICE_OK:
        log(f"Không hỏi được giá {symbol} ({err[:60]}) — dùng giá {time.time() - prices['t']:.0f} giây trước để vào lệnh")
        return m[symbol], None
    return None, err


async def avail_of(c, max_age=None):
    """So du kha dung cua acc: so cua vong cap nhat (3 giay/lan) neu con moi; khong thi hoi Bybit (thu 2 lan);
    van khong duoc thi dung so cu. -> (so du | None, loi)"""
    st = status.get(c.name) or {}
    b = st.get("balance")
    if b is not None and (max_age is None or time.time() - st.get("t", 0) < max_age):
        return b, ""
    err = ""
    for _ in range(2):
        try:
            return await asyncio.wait_for(c.balance(), 4), ""
        except Exception as e:
            err = str(e) or type(e).__name__
            await asyncio.sleep(0.1)
    return b, err


async def open_one(c, symbol, notional, tp, sl, price, allin=None, side="Buy"):
    """allin = None: lenh co size. allin = ("lev", so) hoac ("max",): all-in toan bo so du."""
    ins = instruments[symbol]
    size_note, lev_first = "", False           # ghi chu giam size (chi 1 cau) · phai doi don bay TRUOC khi gui lenh
    ex, fixed_lev = None, False
    ex_val0, cur0 = 0.0, None                  # gia tri + don bay cua position cung chieu dang co (neu co)
    filled, links = [D(0)], []                 # so luong Bybit da nhan · (ma lenh, so luong) tung lenh da nhan
    order = {"positionIdx": 0}
    try:
        avail, berr = await avail_of(c, 8 if allin else None)
        if avail is None:
            return f"❌ {c.name}: không lấy được số dư từ Bybit ({(berr or 'mạng lỗi')[:80]})"
        poss = [p for p in (status.get(c.name) or {}).get("positions") or [] if p["symbol"] == symbol]
        hedge = c.name in hedge_accs or any(p.get("idx") for p in poss)
        # position cung coin: uu tien cung chieu; hedge mode thi chieu nguoc la position rieng (khong phai giam / dao)
        ex = next((p for p in poss if p["side"] == side), None) or (None if hedge else next(iter(poss), None))
        cur = None
        if ex:
            try:
                cur = float(ex.get("lev") or 0) or lev_cache.get((c.name, symbol)) or 1.0
            except (TypeError, ValueError):
                cur = lev_cache.get((c.name, symbol)) or 1.0
            if ex["side"] == side:
                ex_val0, cur0 = float(ex["size"]) * ex["avg"], cur
        if allin:
            if avail <= 0:
                return f"❌ {c.name}: số dư = 0"
            want = allin[1] if allin[0] == "lev" else None
            lev, real = allin_plan(avail, want, ins["maxlev"])
            note = f" | toàn bộ vốn {avail:.2f} USDT"
            if want and lev < want:
                note += f" (coin chỉ cho tối đa x{lev:g})"
        else:
            lev, real = calc_leverage(notional, avail, ins["maxlev"])
            if lev is None:
                if not ex_val0:
                    return f"❌ {c.name}: số dư = 0"
                lev, real = 1, 0.0             # het so du kha dung nhung dang co position: nang don bay ca position se giai phong ky quy
            note = ""
            size_note = "" if real >= notional - 0.01 else f" (giảm size còn {real:.0f} USDT vì max đòn bẩy x{lev})"
            st = allin_setting()       # /lev da dat -> dung muc do (tu nang neu khong du ky quy cho size)
            fixed_lev = bool(st)
            if st:
                want = ins["maxlev"] if st[0] == "max" else min(st[1], ins["maxlev"])
                lev = max(lev, int(want) if want == int(want) else want)
            # Da co position cung coin: Bybit ap don bay cho CA position va khong cho HA don bay khi so du
            # khong du ky quy cho phan cu ("ab not enough for new leverage") -> tinh tren tong position, khong ha.
            if ex:
                if ex["side"] != side:             # lenh nguoc chieu = giam/dao position: giu nguyen don bay
                    lev, real, note, size_note = cur, notional, "", ""
                else:
                    ex_val = ex_val0
                    room = avail * SAFETY + ex_val / cur          # ky quy co the dung cho ca position
                    need = math.ceil((ex_val + notional) / room) if room > 0 else ins["maxlev"]
                    lev = max(cur, min(max(need, 1), ins["maxlev"]))

                    def cap(lv):
                        """Size them toi da o don bay lv: ky quy ca position + phi mo/dong phan them phai nam trong
                        so du (kha dung + ky quy phan cu duoc giai phong khi nang don bay), co chua 5% du phong
                        -> lenh qua ngay lan gui dau, khong bi Bybit tu choi roi phai tinh lai."""
                        total = avail + ex_val / cur
                        return max(0.0, (total * SAFETY - ex_val / lv) / (1 / lv + FEE_RESERVE))
                    while cap(lev) < notional - 0.01 and lev < ins["maxlev"]:
                        lev = min(math.floor(lev) + 1, ins["maxlev"])
                    lev = int(lev) if lev == int(lev) else lev
                    real = min(notional, cap(lev))
                    size_note = "" if real >= notional - 0.01 else f" (giảm size còn {real:.0f} USDT — tối đa với số dư ở x{lev:g})"
                    note = ""
                    if lev != cur:
                        note = f" | cả position x{cur:g} → x{lev:g}"
                        lev_first = True           # lenh tinh theo don bay moi: gui truoc khi doi chac chan bi tu choi
        # Dat don bay SONG SONG voi lenh (khong cho) -> tiet kiem 1 luot di-ve toi Bybit.
        # Neu da biet don bay dang dung thi bo qua luon.
        same = not (ex and ex["side"] != side)         # khong phai lenh nguoc chieu (giam / dao position)
        if same and not risk_fits(symbol, lev, real + ex_val0):
            # Bac rui ro cua Bybit: don bay cang cao thi gia tri position toi da cang thap. Muc don bay da tinh
            # khong mo noi size nay -> chon don bay + size kha thi nhat TRUOC khi gui (khong de Bybit tu choi).
            L2, S2 = risk_plan(symbol, real, avail, lev, ins["maxlev"], ex_val0, cur0)
            if S2 > 0:
                if S2 < real - 0.01:
                    size_note = f" (giảm size còn {S2:.0f} USDT — tối đa Bybit cho phép với số dư này)"
                lev, real = L2, S2
                if ex_val0 and not allin:
                    lev_first = float(lev) != float(cur0)
                    note = f" | cả position x{cur0:g} → x{lev:g}" if lev_first else ""
        lev_task, pre_err, lazy = None, None, False
        known = lev_cache.get((c.name, symbol))
        cross = margin_mode.get(c.name) in ("REGULAR_MARGIN", "PORTFOLIO_MARGIN")
        keep_ok = risk_fits(symbol, ins["maxlev"], real) if known is None else risk_fits(symbol, known, real)
        if not allin and not fixed_lev and ex is None and cross and keep_ok and (known is None or known >= float(lev)):
            # /lev auto + Cross Margin + chua co position: don bay khong doi gia thanh ly, chi can DU de mo size.
            # Doi don bay cung luc voi lenh lam lenh cham han (Bybit xu ly lan luot tung yeu cau cua 1 acc) ->
            # da biet don bay tren san du dung thi giu nguyen; chua biet thi gui lenh luon, Bybit bao thieu ky quy moi doi.
            lazy = known is None
            if known is not None:
                lev = int(known) if known == int(known) else known
        elif known != float(lev):
            if lev_first:
                pre_err = await set_lev(c, symbol, lev)
            else:
                lev_task = asyncio.create_task(set_lev(c, symbol, lev))
        qty = floor_step(D(real) / D(price), ins["step"])     # TONG so luong; vuot muc toi da 1 lenh market -> place() tu chia
        minval = float(ins.get("minval") or 0)
        if qty < ins["min"] or float(qty) * price < minval * 0.999:
            if lev_task:
                lev_task.cancel()
            mu = min_usdt(symbol, price)
            if allin or notional >= mu:            # size dat du lon nhung so du khong mo noi muc toi thieu cua san
                return (f"❌ {c.name}: số dư không đủ để mở size tối thiểu ~{mu:g} USDT của {coin_of(symbol)} "
                        f"(với số dư hiện tại mở được tối đa ~{max(real, 0):.2f} USDT)")
            return f"❌ {c.name}: size quá nhỏ (min ≈ {mu:g} USDT)"
        d = 1 if side == "Buy" else -1     # Long: TP tren, SL duoi. Short: nguoc lai
        order = {"category": "linear", "symbol": symbol, "side": side,
                 "orderType": "Market", "qty": fmt(qty),
                 "positionIdx": (1 if side == "Buy" else 2) if hedge else 0}
        n_try, via_ws = [0], [False]
        q_before = sum(float(p["size"]) for p in poss if p["side"] == side)
        opp = (not hedge) and any(p["side"] != side for p in poss)

        async def create(body):
            """Gui 1 lenh (WebSocket -> duong thuong -> dia chi du phong, tu gui lai khi Bybit loi tam thoi). Moi lan DAT co
            orderLinkId rieng, giu nguyen qua cac lan gui lai cua lan dat do -> Bybit tu chan trung, khong bao gio vao 2 lenh."""
            n_try[0] += 1
            body = {**body, "orderLinkId": f"bb{os.urandom(8).hex()}{n_try[0]}"}
            r, via = await send_order(c, body, order_stat)
            if via:
                via_ws[0] = True
            if r.get("retCode") != 0 and unsure(r):
                # Mat mang / qua thoi gian / may chu loi o MOI lan gui: khong ro lenh nay da toi Bybit chua. Hoi lai theo ma lenh
                # truoc khi lam gi tiep — neu da vao ma lai dat lenh moi (ma lenh khac) thi position thanh gap doi.
                await asyncio.sleep(0.3)
                found = await order_state(c, symbol, body["orderLinkId"], 2)
                if found is False:                     # Bybit tra loi 'khong co': hoi them 1 lan nua cho chac (so lieu co the tre)
                    await asyncio.sleep(0.7)
                    found = await order_state(c, symbol, body["orderLinkId"], 2)
                if found:
                    r = {"retCode": 0, "retMsg": "OK"}     # da toi noi: khop bao nhieu thi confirm_fill kiem tra tiep
                elif found is None:
                    spawn(late_check(c, symbol, side, body["orderLinkId"], D(body["qty"]), body["positionIdx"], tp, sl, price))
                    r = {"retCode": UNSURE, "retMsg": "KHÔNG CHẮC lệnh đã vào hay chưa — mạng tới Bybit lỗi đúng lúc gửi "
                                                      f"({str(r.get('retMsg'))[:50]}); tool sẽ báo lại khi hỏi được Bybit"}
                # found is False (2 lan): lenh chua toi Bybit -> cac buoc sau duoc phep dat lenh moi
            if r.get("retCode") == 0:
                links.append((body["orderLinkId"], D(body["qty"])))
            return r
        tpsl = {}
        if tp:
            tpsl["takeProfit"] = fmt(round_tick(D(price) * (1 + d * D(tp) / 100), ins["tick"]))
        if sl:
            tpsl["stopLoss"] = fmt(round_tick(D(price) * (1 - d * D(sl) / 100), ins["tick"]))
        if tpsl:
            tpsl["tpslMode"] = "Full"

        cap_q, n_parts, nofb = [ins["maxmkt"]], [0], [False]   # tran so luong 1 lenh · so lenh da nhan · bo TP/SL cung khong qua

        async def place_one(q):
            body = {**order, "qty": fmt(q)}
            r = await create({**body, **tpsl})
            if r.get("retCode") != 0 and ("position idx" in str(r.get("retMsg", "")).lower() or r.get("retCode") == 110029):
                # che do position tren san (one-way / hedge) khac voi dieu tool dang nho -> doi sang kieu con lai, gui lai
                if body["positionIdx"] == 0 and r.get("retCode") != 110029:
                    idx2 = 1 if side == "Buy" else 2
                    hedge_accs.add(c.name)
                else:
                    idx2 = 0
                    hedge_accs.discard(c.name)
                order["positionIdx"] = body["positionIdx"] = idx2
                r = await create({**body, **tpsl})
            if r.get("retCode") != 0 and tpsl and lev_task is None and not nofb[0] and not short_margin(r) \
                    and not risk_reject(r) and not qty_reject(r) and not permanent(r) and not min_reject(r):
                # Co the la TP/SL bi tu choi (gia chay qua nhanh, qua nhieu lenh TP/SL...) -> vao lenh truoc, dat TP/SL sau
                r2 = await create(body)
                if r2.get("retCode") == 0 or (r2.get("retCode"), r2.get("retMsg")) != (r.get("retCode"), r.get("retMsg")):
                    tpsl.clear()                   # vuong la o TP/SL: cac lan gui sau cua lenh nay cung bo TP/SL (dat lai sau khi khop)
                else:
                    nofb[0] = True                 # bo TP/SL van bi tu choi y nhu cu -> loi khong nam o TP/SL, khong thu kieu nay nua
                r = r2
            return r

        async def place():
            """Gui phan CON THIEU cua order['qty'] (tong muc tieu). Lon hon khoi luong toi da cua 1 lenh market ->
            chia thanh nhieu lenh bang nhau, gui cung luc (moi dot 5 lenh). Bybit van bao 1 lenh qua lon -> chia nho hon."""
            bad = {"retCode": 0, "retMsg": "OK"}
            for _ in range(5):
                rem = D(order["qty"]) - filled[0]
                if rem < ins["min"]:
                    return {"retCode": 0, "retMsg": "OK"}
                parts, bad = split_qty(rem, cap_q[0], ins["step"], ins["min"]), None
                for i in range(0, len(parts), 5):
                    grp = parts[i:i + 5]
                    # 1 lenh (truong hop thuong gap): goi thang, de lenh len duong TRUOC yeu cau doi don bay dang chay song song
                    rs = [await place_one(grp[0])] if len(grp) == 1 else await asyncio.gather(*(place_one(p) for p in grp))
                    for p, x in zip(grp, rs):
                        if x.get("retCode") == 0:
                            filled[0] += p
                            n_parts[0] += 1
                        elif bad is None:
                            bad = x
                    if bad:
                        break
                if bad is None:
                    return {"retCode": 0, "retMsg": "OK"}
                if not qty_reject(bad):
                    return bad
                try:                               # muc toi da 1 lenh cua san vua doi? -> lay lai, roi chia nho hon
                    await asyncio.wait_for(load_instruments(symbol), 3)
                except Exception:
                    pass
                new_cap = floor_step(min(instruments[symbol]["maxmkt"], max(parts) / 2), ins["step"])
                if new_cap < ins["min"]:
                    return bad
                cap_q[0] = new_cap
            return bad

        pos_dirty[c.name] = time.time()
        r = await place()
        t_ack = time.time()
        lev_err = pre_err
        if lev_task:
            lev_err = await lev_task
            lev_task = None
            if r.get("retCode") != 0 and (not lev_err or not (short_margin(r) or risk_reject(r))):
                r = await place()          # lenh den truoc khi don bay kip doi / TP-SL bi tu choi luc dang doi don bay -> gui lai
        # Bybit tu choi -> tuy loai loi ma doi don bay / giam size / chia lenh / gui lai, cho toi khi vao duoc:
        #   thieu ky quy        : dat dung don bay -> nang don bay (khong vuot bac rui ro) -> giam dan size (toi da 8 luot)
        #   vuot bac rui ro     : ha don bay theo bang bac / goi y cua Bybit, khong du so du thi lay size lon nhat (3 luot)
        #   sat muc toi thieu   : nang len dung muc toi thieu cua san (1 luot)
        #   Bybit ban / loi tam thoi keo dai: cho 0.5 giay roi gui lai dung size do
        #   gioi han khac / loi chua ro: gui lai 1 lan, roi giam size con 70% moi luot (5 luot)
        #   loi vinh vien (API key, quyen, coin bi khoa): dung ngay, bao loi
        tries, want0, refreshed, rk, why, gk = 0, real, False, 0, "thiếu ký quỹ", 0
        bumped, lev_stuck = False, False
        qty0 = qty                         # so luong dinh dat luc dau (da lam tron theo buoc cua san)
        while r.get("retCode") != 0 and not permanent(r):
            if short_margin(r):
                if tries >= 8:
                    break
                tries += 1
                mx = risk_maxlev(symbol, real + ex_val0, ins["maxlev"])    # nang don bay nhung khong vuot muc bac rui ro cho phep
                mx = int(mx) if mx == int(mx) else mx
                if lazy:                           # don bay dang dat tren san thap hon muc can -> dat dung muc can, gui lai
                    lazy = False
                    lev_err = await set_lev(c, symbol, lev)
                    if not lev_err:
                        r = await place()
                        continue
                if not allin and lev < mx and not lev_err:
                    err = await set_lev(c, symbol, mx)
                    if not err:
                        note += f" (thiếu ký quỹ → tự nâng đòn bẩy x{lev:g} → x{mx:g})"
                        lev = mx
                        r = await place()
                        continue
                lev_eff = float(lev)
                if lev_err:                        # khong doi duoc don bay: tinh size theo don bay dang co THAT tren san
                    lev_eff = float(lev_cache.get((c.name, symbol)) or cur0 or lev)
                if not refreshed:                  # hoi lai so du that tu Bybit, tinh size vua du o don bay hien tai
                    refreshed = True
                    try:
                        fresh = await asyncio.wait_for(c.balance(), 4)
                        real = min(real * 0.98, float(filled[0]) * price          # phan da vao + phan so du con lai mo duoc
                                   + fresh * SAFETY * lev_eff / (1 + FEE_RESERVE * lev_eff))
                    except Exception:
                        real *= 0.9
                else:
                    real *= 0.85
                q2 = floor_step(D(real) / D(price), ins["step"])
                if q2 < ins["min"] or q2 - filled[0] < ins["min"]:
                    break
                qty = q2
                order["qty"] = fmt(qty)
                r = await place()
            elif same and risk_reject(r) and rk < 3 and not lev_stuck:
                # Vuot tran bac rui ro o don bay dang dat tren san -> doi sang don bay + size kha thi nhat, gui lai
                rk += 1
                m_h = re.search(r"leverage to (\d+(?:\.\d+)?) or below", str(r.get("retMsg", "")), re.I)
                if symbol not in risk_tiers:
                    try:
                        await asyncio.wait_for(load_tiers(symbol), 3)
                    except Exception:
                        pass
                # goi y cua Bybit tinh cho size DANG DAT; da co bang bac thi tinh theo bang (size nho hon co the dung don bay cao hon)
                hint = float(m_h.group(1)) if (m_h and symbol not in risk_tiers) else None
                L2, S2 = risk_plan(symbol, want0, avail, lev, ins["maxlev"], ex_val0, cur0, hint, 0.85 ** (rk - 1))
                on_ex = lev_cache.get((c.name, symbol))
                if S2 > 0 and (on_ex is None or float(on_ex) != float(L2)):
                    err = await set_lev(c, symbol, L2)
                    if err and on_ex is not None:      # khong doi duoc don bay -> giu don bay cu, chi giam size cho vua bac
                        L2, S2 = risk_plan(symbol, want0, avail, on_ex, ins["maxlev"], ex_val0, cur0, None,
                                           0.85 ** (rk - 1), only=on_ex)
                    elif err:                          # khong doi duoc, cung khong biet don bay tren san -> chi con cach giam size
                        lev_err, lev_stuck = err, True
                        continue
                q2 = floor_step(D(S2) / D(price), ins["step"])
                if S2 <= 0 or q2 < ins["min"]:
                    lev_stuck = True                   # bang bac khong ra phuong an -> giam dan size o nhanh duoi
                    continue
                if S2 < want0 - 0.01:
                    why = "giới hạn rủi ro của Bybit"
                elif rk == 1 and float(L2) != float(lev):
                    note += f" (Bybit giới hạn size ở đòn bẩy cao → dùng x{L2:g})"
                lev, real, lazy, qty = L2, S2, False, q2
                order["qty"] = fmt(qty)
                r = await place()
            elif min_reject(r):
                # Gia tri lenh sat muc toi thieu cua san (gia nhich, lam tron) -> nang len dung muc toi thieu, gui lai 1 lan
                need = max(D(str(minval)) * D("1.03") / D(str(price)), ins["min"])
                q2 = (need / ins["step"]).to_integral_value(rounding="ROUND_CEILING") * ins["step"]
                if bumped or filled[0] > 0 or q2 <= D(order["qty"]) or (not allin and notional < minval * 0.95):
                    break
                bumped, qty, real = True, q2, float(q2) * price
                want0 = min(want0, real)
                order["qty"] = fmt(qty)
                r = await place()
            else:
                if gk >= 5:
                    break
                gk += 1
                if transient(r):
                    # Bybit van dang ban / gioi han toc do / mang vua loi (da hoi lai: lenh CHUA vao): cho them roi gui lai
                    # DUNG size do — khong giam size vi loi nay khong lien quan den size
                    await asyncio.sleep(0.5)
                elif gk == 1 and not limit_reject(r) and not risk_reject(r):
                    # Loi chua ro nguyen nhan: lay lai thong so hop dong (buoc so luong / muc toi thieu / max don bay co the
                    # vua doi) roi gui lai dung size do 1 lan
                    try:
                        await asyncio.wait_for(load_instruments(symbol), 3)
                        ins = instruments[symbol]
                    except Exception:
                        await asyncio.sleep(0.25)
                    q2 = floor_step(D(real) / D(price), ins["step"])
                    if q2 >= ins["min"] and q2 - filled[0] >= ins["min"]:
                        qty = q2
                        order["qty"] = fmt(qty)
                else:                                  # 'vuot gioi han' / van loi: giam dan size (70% moi luot)
                    real, why = real * 0.7, "Bybit giới hạn size của lệnh này"
                    q2 = floor_step(D(real) / D(price), ins["step"])
                    if q2 < ins["min"] or q2 - filled[0] < ins["min"] or float(q2) * price < minval:
                        break
                    qty = q2
                    order["qty"] = fmt(qty)
                r = await place()
        if r.get("retCode") == UNSURE and filled[0] <= 0:
            return f"❌ {c.name}: {r.get('retMsg')}. Xem /status trước khi gửi lại lệnh."
        if r.get("retCode") != 0 and filled[0] <= 0:
            extra = f" | đặt đòn bẩy x{lev:g} lỗi: {lev_err}" if lev_err else ""
            return f"❌ {c.name}: vào lệnh lỗi: {r.get('retMsg')}{extra}"
        if r.get("retCode") != 0:          # vao duoc 1 phan, phan con lai Bybit khong nhan nua
            size_note = (f" (giảm size còn {float(filled[0]) * price:.0f} USDT — phần còn lại Bybit từ chối: "
                         f"{str(r.get('retMsg'))[:90]})")
        elif filled[0] < qty0:             # that su vao it hon dinh dat (khong tinh phan lam tron theo buoc so luong cua san)
            size_note = f" (giảm size còn {float(filled[0]) * price:.0f} USDT vì {why})"
        elif size_note:                    # da giam tu truoc khi gui (so du / don bay / bac rui ro): ghi con so THAT sau khi lam tron
            size_note = re.sub(r"giảm size còn [\d.,]+ USDT", f"giảm size còn {float(filled[0]) * price:.0f} USDT", size_note, count=1)
        qty = filled[0]
        if n_parts[0] > 1:
            note += f" (chia {n_parts[0]} lệnh)"
        if tries or rk or gk or bumped or n_try[0] > n_parts[0]:
            t_ack = time.time()        # phai gui lai -> tinh theo lan gui cuoi
            order_stat["resend"] = order_stat.get("resend", 0) + n_try[0] - n_parts[0]
        order_ack["t"] = max(order_ack["t"], t_ack)
        lev_txt = "" if lazy else f"x{lev:g}"       # lazy: vao o don bay dang co san tren Bybit (xem o /status)
        if lev_err:                    # lenh da vao o don bay dang co san tren Bybit
            old = lev_cache.get((c.name, symbol))
            log(f"{c.name}: không đổi được đòn bẩy {symbol} sang x{lev:g} ({lev_err}) — lệnh vào ở đòn bẩy cũ")
            lev_txt = (f"x{old:g}" if old else "đòn bẩy cũ") + f" (không đổi được sang x{lev:g})"
            note = note.split(" | cả position")[0]
        spawn(fix_tpsl(c, symbol, tp, sl, order["positionIdx"], side))
        # Bybit moi bao 'da NHAN lenh': kiem tra khop that o nen, thieu thi gui bu (xem confirm_fill)
        spawn(confirm_fill(c, symbol, side, list(links), order["positionIdx"], tp, sl, price,
                           q_before, via_ws[0], opp))
        val = float(qty) * price       # gia tri thuc sau khi lam tron so luong theo buoc cua san
        return f"✅ {c.name}: {side_vn(side)} {symbol} ~{val:.2f} USDT{', ' + lev_txt if lev_txt else ''}{size_note}{note}"
    except Exception as e:
        if filled[0] > 0:              # da co lenh duoc Bybit nhan roi moi loi: KHONG duoc bao la chua vao
            try:
                spawn(fix_tpsl(c, symbol, tp, sl, order.get("positionIdx", 0), side))
            except Exception:
                pass
            log(f"⚠️ {c.name}: lỗi sau khi đã vào lệnh {symbol}: {type(e).__name__}: {e}")
            return (f"✅ {c.name}: {side_vn(side)} {symbol} ~{float(filled[0]) * price:.2f} USDT "
                    f"(đã vào lệnh; có lỗi phụ sau đó: {type(e).__name__} — xem /status)")
        return f"❌ {c.name}: {str(e) or type(e).__name__}"


CC_TTL = 300                  # cho nhap size trong 5 phut


def cc_info(symbol=None):
    """Position dang mo cua 1 coin (mac dinh coin lon nhat) tren cac acc -> dict de dong theo size USDT, hoac None."""
    tgs = chart_targets()
    tg = next((t for t in tgs if t["symbol"] == symbol), None) if symbol else (tgs[0] if tgs else None)
    if not tg:
        return None
    sym, ins = tg["symbol"], instruments.get(tg["symbol"])
    if not ins:
        return None
    price = cur_price(tg)
    subs = []
    for c in clients:
        for p in (status.get(c.name) or {}).get("positions") or []:
            if p["symbol"] == sym:
                subs.append({"c": c, "qty": D(str(p["size"])), "usd": float(p["size"]) * price})
    if not subs:
        return None
    # so luong nho nhat 1 acc dong duoc: theo min so luong VA gia tri lenh toi thieu cua san (+3% gia chay)
    need = max(ins["min"], D(str(ins.get("minval", 0) or 0)) * D("1.03") / D(str(price)))
    unit = (need / ins["step"]).to_integral_value(rounding="ROUND_CEILING") * ins["step"]
    min_total = math.ceil(float(unit) * price * len(subs) * 1.02 * 100) / 100
    return {"symbol": sym, "side": tg["side"], "price": price, "subs": subs, "ins": ins, "unit": unit,
            "total": sum(x["usd"] for x in subs), "min": min_total}


def cc_plan(info, amount):
    """Chia deu amount USDT cho cac acc; acc nao position nho hon phan cua minh thi dong het,
    phan con thieu chia tiep cho cac acc con lai. -> {ten acc: so luong coin}"""
    left, todo, plan = amount, sorted(info["subs"], key=lambda x: x["usd"]), {}
    step = info["ins"]["step"]
    for i, x in enumerate(todo):
        share = left / (len(todo) - i)
        take = min(share, x["usd"])
        left -= take
        if take >= x["usd"] * 0.995:
            q = x["qty"]                                         # dong het position cua acc nay
        else:
            q = floor_step(D(str(take)) / D(str(info["price"])), step)
        if q >= info["unit"] or q == x["qty"]:       # dong het position luon duoc phep
            plan[x["c"].name] = q
    return plan


def prompt_blocks(title, info, how, note=None, warn=None, how_head=("Gõ", "Kết quả")):
    """Mau chung cho moi tin hoi (Close Custom Size / Custom TP-SL / Trailing Stop):
    tieu de · canh bao · bang thong tin · bang Cach go (o mau code) · ghi chu nho."""
    blocks = [r_head(title)]
    if warn:
        blocks.append(r_par([B("⚠️ " + warn.lstrip("⚠️ "))]))
    blocks.append(r_table(["", ""], info, [None, "right"], show_header=False))
    blocks.append(r_table(list(how_head), [[K(r[0])] + list(r[1:]) for r in how]))
    if note:
        blocks.append(r_foot(note))
    return blocks


def cc_prompt_blocks(info, warn=None):
    coin = coin_of(info["symbol"])
    R = [["Position", B(f"{side_vn(info['side'])} {coin}")],
         ["Total Size", B(f"{info['total']:.2f} USDT")],
         ["Tối thiểu", f"{info['min']:.2f} USDT"]]
    half = max(math.ceil(info["min"]), int(info["total"] / 2))
    how = [[f"{half}", f"Đóng {half} USDT"], [f"{info['total']:.0f}", "Đóng hết"]]
    return prompt_blocks("✂️ Close Custom Size", R, how, "Số USDT muốn đóng, tool chia đều cho các acc.", warn)


async def cc_ask(chat, warn=None, min_btn=False, symbol=None):
    """Gui bang mini + o nhap size (force reply)."""
    fill_drop(chat)                        # dang dien do 1 lenh vao -> huy: tu gio so go vao la size DONG
    info = cc_info(symbol or (live.get("cc") or {}).get("symbol"))
    if not info:
        live.pop("cc", None)
        return send(chat, "Không có position nào đang mở.")
    text = (("⚠️ " + warn + "\n") if warn else "") + \
           f"✂️ Close Custom Size — {side_vn(info['side'])} {coin_of(info['symbol'])}\n" \
           f"Total Size: {info['total']:.2f} USDT (tối thiểu {info['min']:.2f})\nEnter size to close (USDT):"
    kb = {"force_reply": True, "input_field_placeholder": f"Size USDT muốn đóng (≤ {info['total']:.0f})"}
    if min_btn:
        kb = {"inline_keyboard": [[{"text": f"Close Minimum (~{info['min']:.2f} USDT)", "callback_data": "ccm"}]]}
    mid, _ = await _send_rich(chat, text, cc_prompt_blocks(info, warn and "⚠️ " + warn), kb)
    live["cc"] = {"t": time.time(), "mid": mid, "symbol": info["symbol"]}
    track_new("cc", chat, mid)                 # xoa tin hoi cu
    if min_btn:                          # van cho go lai so khac: them 1 tin hoi co o nhap
        m2, _ = await _send(chat, "Hoặc gõ size khác (USDT):", {"force_reply": True,
                                                                 "input_field_placeholder": f"≥ {info['min']:.2f}"})
        live["cc"]["mid2"] = m2
        track_add("cc", chat, m2)


async def cc_close(chat, amount):
    """Dong amount USDT (chia deu cac acc) cua position dang mo."""
    info = cc_info((live.get("cc") or {}).get("symbol"))
    if not info:
        live.pop("cc", None)
        return send(chat, "Không có position nào đang mở.")
    if amount > info["total"] * 1.001 + 0.01:
        return await cc_ask(chat, f"{amount:g} USDT lớn hơn tổng position ({info['total']:.2f} USDT). Nhập lại size nhỏ hơn.")
    if amount < info["min"]:
        return await cc_ask(chat, f"{amount:g} USDT quá nhỏ: mỗi acc phải đóng ít nhất ~{float(info['unit']) * info['price']:.2f} USDT (mức tối thiểu của sàn), "
                                  f"tổng cộng tối thiểu {info['min']:.2f} USDT.", min_btn=True)
    live.pop("cc", None)
    if amount >= info["total"] * 0.995:
        plan = {x["c"].name: x["qty"] for x in info["subs"]}       # gan bang tong -> dong het
    else:
        plan = cc_plan(info, amount)
    log(f"✂️ Close Custom Size {amount:g} USDT {info['symbol']}: " + ", ".join(f"{k} {fmt(v)}" for k, v in plan.items()))
    busy["n"] += 1
    ack, t0 = [], time.time()
    try:
        res = await asyncio.gather(*(close_one(c, plan={info["symbol"]: plan[c.name]}, ack=ack)
                                     for c in clients if c.name in plan))
    finally:
        busy["n"] -= 1
    rows = [x for sub in res for x in sub]
    add_realized(rows)
    done = sum(float(x.get("size") or 0) * info["price"] for x in rows if x.get("ok"))   # theo gia hien tai
    closed = {}
    for x in rows:
        if x.get("ok"):
            closed[x["acc"]] = closed.get(x["acc"], 0) + float(x.get("size") or 0) * info["price"]
    remain = {y["c"].name: max(0.0, y["usd"] - closed.get(y["c"].name, 0)) for y in info["subs"]}
    left = sum(remain.values())
    title = (f"✂️ Đã đóng ~{done:.2f} USDT {coin_of(info['symbol'])} — còn lại ~{left:.2f} USDT"
             if left > 0.01 else f"✂️ Đã đóng hết ~{done:.2f} USDT {coin_of(info['symbol'])}") + ack_ms(ack, t0)
    await _send_rich(chat, *close_report(rows, title=title, remain=remain if left > 0.01 else None))
    try:                                   # gui bang /status moi ngay ben duoi de thay position con lai
        await asyncio.sleep(0.6)
        await asyncio.gather(*(refresh_one(c) for c in clients))
        await start_live(chat)
    except Exception as e:
        log(f"⚠️ Không gửi được bảng /status sau khi đóng: {type(e).__name__}: {str(e)[:100]}")


_watch_seen = set()        # (ten acc, ma lenh dong) da bao roi (/rename doi ten trong nay luon)


async def close_watch_loop():
    """Position giam / bien mat -> hoi Bybit ly do (TP / SL / thanh ly / dong tay) va PnL da gom phi, bao qua bot.
    Lenh do chinh tool dong (ma bb...) da duoc bao roi -> bo qua."""
    pending, seen = [], _watch_seen
    while True:
        await asyncio.sleep(1)
        try:
            if close_events:
                pending += close_events
                close_events.clear()
            if not pending or time.time() - min(e["t"] for e in pending) < 3:
                continue                       # cho 3s de gom cac acc cung dong (TP/SL kich cung luc)
            batch, pending = pending, []
            if not (cfg["bot_token"] and cfg["bot_owner_id"]):
                continue
            accs = {e["c"].name: e["c"] for e in batch}
            syms = {e["sym"] for e in batch}
            start = int((min(e["t"] for e in batch) - 180) * 1000) + time_offset

            async def one(c):
                r = await c.req("GET", "/v5/position/closed-pnl", {"category": "linear", "startTime": str(start), "limit": "100"})
                recs = [x for x in ((r.get("result") or {}).get("list") or [])
                        if x.get("symbol") in syms and (c.name, x.get("orderId")) not in seen]
                why = await order_reasons(c, [x.get("orderId") for x in recs], start - 60000) if recs else {}
                return c, recs, why
            got = []
            for k in range(10):                # Bybit can vai giay moi ghi nhan xong (Demo Trading co khi cham hon 10s)
                got = await asyncio.gather(*(one(c) for c in accs.values()))
                have = all(recs for _, recs, _ in got)
                # ly do dong (TP / SL / tay / tool) nam o lich su lenh, Bybit ghi sau closed-pnl: chua co thi cho them,
                # neu khong lenh do CHINH TOOL dong bi bao lai lan nua voi tieu de "?" va Realized bi cong 2 lan
                known = all(x.get("orderId") in why for _, recs, why in got for x in recs)
                if (have and known) or (k >= 3 and known) or k == 9:
                    break
                await asyncio.sleep(2)
            rows, reasons = [], set()
            for c, recs, why in got:
                agg = {}
                for x in recs:
                    seen.add((c.name, x.get("orderId")))
                    w = why.get(x.get("orderId"), "?")
                    if w == "🤖 Tool":
                        continue               # tool tu dong -> da co tin bao rieng
                    a = agg.setdefault(x["symbol"], {"q": 0.0, "ev": 0.0, "xv": 0.0, "pnl": 0.0, "fee": 0.0,
                                                     "side": "Buy" if x.get("side") == "Sell" else "Sell",
                                                     "lev": x.get("leverage") or "?", "why": set()})
                    a["q"] += float(x.get("closedSize") or x.get("qty") or 0)
                    a["ev"] += float(x.get("cumEntryValue") or 0); a["xv"] += float(x.get("cumExitValue") or 0)
                    a["pnl"] += float(x.get("closedPnl") or 0)
                    a["fee"] += float(x.get("openFee") or 0) + float(x.get("closeFee") or 0)
                    a["why"].add(w)
                for sym, a in agg.items():
                    reasons |= a["why"]
                    rows.append({"acc": c.name, "symbol": sym, "side": a["side"], "size": fmt(a["q"]), "usd": a["ev"],
                                 "lev": a["lev"], "entry": a["ev"] / a["q"] if a["q"] else 0,
                                 "exit": a["xv"] / a["q"] if a["q"] else None, "fee": a["fee"], "pnl": a["pnl"],
                                 "pct": a["pnl"] / a["ev"] * 100 if a["ev"] else 0, "est": False, "ok": True, "err": ""})
            if len(seen) > 5000:
                seen.clear()
            if not rows:
                continue
            add_realized(rows)
            r0 = rows[0]
            why = " / ".join(sorted(reasons)) or "?"
            if "?" in reasons:
                why = why.replace("?", "❔ Chưa rõ lý do")
            title = f"{why} — {side_vn(r0['side'])} {coin_of(r0['symbol'])} đã đóng ({len(rows)} acc)"
            log(f"{title}: PnL {sum(x['pnl'] for x in rows):+.2f} USDT")
            await _send_rich(cfg["bot_owner_id"], *close_report(rows, title=title))
        except Exception as e:
            log(f"close watch: {type(e).__name__}: {str(e)[:100]}")


VIEW_DESC = {"c1": "chart nến 1 phút (ảnh)", "hb": "thanh có đầu lâu / cờ (ảnh)",
             "hb2": "ô màu 10 ô (chữ)", "hb3": "thanh 20 ô █░ (chữ)"}


def setting_blocks(note=None, page=None):
    """/setting: bang tom tat + nut thuong (inline keyboard) duoi tin. Moi muc 1 nut rieng, bam vao moi hien lua chon."""
    cur, view = refresh_s(), live_view()
    blocks = [r_head("⚙️ Setting"),
              r_table(["Mục", "Đang chọn"],
                      [["Hiển thị /status", B(f"{dict(VIEWS)[view]}")],
                       ["Tự cập nhật 1 giờ đầu sau khi mở lệnh", B(f"{cur}s / lần")],
                       ["Tự cập nhật sau 1 giờ", B(f"{slow_s()}s / lần")],
                       ["Gửi lệnh qua WebSocket", B("Bật" if ws_on() else "Tắt")]], [None, "right"])]
    if page == "view":
        blocks.append(r_par("Chọn kiểu hiển thị bảng /status:\n" +
                            "\n".join(f"• {t}: {VIEW_DESC[k]}" for k, t in VIEWS)))
        rows = [[{"text": ("✅ " if view == k else "") + f"{t} — {VIEW_DESC[k]}", "callback_data": f"v:{k}"}] for k, t in VIEWS]
    elif page == "rf":
        blocks.append(r_par("Nhịp tự sửa /status (Bar, chart 1m) trong 1 giờ đầu sau khi mở lệnh thành công (/buy, /sell…). "
                            "Sau 1 giờ tự chuyển sang nhịp chậm; không còn position thì không tự sửa.\n"
                            "⚠️ 1s sát mức Telegram cho phép: khi Telegram giới hạn, tin đứng yên một lúc rồi tool tự sửa chậm lại "
                            "(15s trở lên) trong 1 tiếng — dòng Last Update sẽ ghi rõ. Ảnh (1m, Bar v1) vẽ lại nhanh nhất 3s/lần."))
        rows = [[{"text": ("✅ " if cur == v else "") + f"{v}s", "callback_data": f"rf:{v}"} for v in REFRESH_CHOICES]]
    elif page == "slow":
        blocks.append(r_par("Nhịp tự sửa /status sau 1 giờ kể từ lần mở lệnh gần nhất. Chậm hơn = ít bị Telegram khoá bot hơn khi giữ lệnh lâu."))
        rows = [[{"text": ("✅ " if slow_s() == v else "") + f"{v}s", "callback_data": f"rs:{v}"} for v in SLOW_CHOICES]]
    elif page == "ws":
        blocks.append(r_par("Bật: lệnh vào / đóng đi trên 1 kết nối cố định tới Bybit (WebSocket), luôn mở sẵn cho từng acc — "
                            "để tốc độ đều hơn. Kết nối trục trặc thì tool tự gửi bằng đường thường với cùng mã lệnh (không vào trùng). "
                            "Tắt: mọi lệnh đi đường thường như trước. Demo Trading không dùng được WebSocket."))
        rows = [[{"text": ("✅ " if ws_on() else "") + "Bật", "callback_data": "wsx:1"},
                 {"text": ("✅ " if not ws_on() else "") + "Tắt", "callback_data": "wsx:0"}]]
    else:
        rows = [[{"text": f"⚡ Gửi lệnh qua WebSocket: {'Bật' if ws_on() else 'Tắt'}", "callback_data": "st:ws"}],
                [{"text": f"🖥 Hiển thị /status: {dict(VIEWS)[view]}", "callback_data": "st:view"}],
                [{"text": f"⏱ 1 giờ đầu sau khi mở lệnh: {cur}s", "callback_data": "st:rf"}],
                [{"text": f"🐢 Sau 1 giờ: {slow_s()}s", "callback_data": "st:slow"}]]
    if page:
        rows.append([{"text": "⬅️ Quay lại", "callback_data": "st:"}])
    if note:
        blocks.append(r_par(note))
    blocks.append(r_foot(f"Last Update: {datetime.now().strftime('%H:%M:%S')}"))
    return blocks, {"inline_keyboard": rows}


async def setting_show(chat, mid, note=None, page=None):
    blocks, kb = setting_blocks(note, page)
    return await bot_api("editMessageText", _quiet=True, chat_id=chat, message_id=mid,
                         rich_message={"blocks": blocks}, reply_markup=kb)


async def setting_send(chat, umid=None):
    blocks, kb = setting_blocks()
    mid, _ = await _send_rich(chat, f"⚙️ Setting\n/status: {refresh_s()}s/lần trong 1 giờ đầu, sau đó {slow_s()}s/lần", blocks, kb)
    track_new("setting", chat, mid, umid)


# ===== Order Template: dat TP / SL rieng tung acc, chot loi tung phan =====
SL_BASE = 2.0                                   # SL mac dinh: cach entry 2% (phia lo)
TP_V1 = [(3, -2), (5, -2), (7, -2), (10, -2), (12, -2)]      # (TP %, SL %) theo thu tu Acc1..Acc5
TP_V2 = [(3, -2), (5, 0), (7, 2), (10, 5), (12, 7)]          # SL duong = SL loi (dat khi gia da vuot qua)
PTP_STEPS = [(3, 0.30, -2), (5, 0.30, 0), (7, 0.50, 2), (10, 0.70, 5), (15, 1.00, None)]   # (moc %, chot % size con lai, SL moi %)
TEMPLATES = {"v1": ("🧑🏻‍🤝‍🧑🏻TP v1", "TP 3/5/7/10/12% · SL −2%"),
             "v2": ("🧑🏻‍🤝‍🧑🏻TP v2", "TP 3/5/7/10/12% · SL −2/0/+2/+5/+7%"),
             "p1": ("Part-TP v1", "chốt dần 3·5·7·10·15%")}
PLAN_LIVE_PAD = 0.002                           # SL loi chi dat khi gia da vuot muc SL them 0.2% (Bybit moi nhan)


def lvl(entry, side, pct):
    """Gia cach entry pct% theo huong co loi (+) / lo (-) cua position."""
    d = 1 if side == "Buy" else -1
    return entry * (1 + d * pct / 100)


async def set_tpsl_one(c, p, tp=None, sl=None):
    """Dat TP / SL (gia) cho 1 position cua 1 acc. tp/sl = None: giu nguyen; 0: go bo. -> (ok, loi)"""
    ins = instruments.get(p["symbol"])
    if not ins:
        await load_instruments(p["symbol"])
        ins = instruments.get(p["symbol"])
    body = {"category": "linear", "symbol": p["symbol"], "tpslMode": "Full", "positionIdx": p["idx"]}
    for k, v in (("takeProfit", tp), ("stopLoss", sl)):
        if v is not None:
            body[k] = "0" if v == 0 else fmt(round_tick(D(str(v)), ins["tick"]))
    r = await c.req("POST", "/v5/position/trading-stop", body)
    return r.get("retCode") in (0, 34040), str(r.get("retMsg"))


def acc_positions(sym):
    """[(client, position)] cua 1 coin tren cac acc, theo thu tu Acc1..AccN."""
    out = []
    for c in clients:
        for p in (status.get(c.name) or {}).get("positions") or []:
            if p["symbol"] == sym:
                out.append((c, p))
    return out


def sl_valid(side, sl, price):
    """Bybit chi nhan SL Long thap hon gia hien tai, SL Short cao hon gia hien tai."""
    return sl < price * (1 - PLAN_LIVE_PAD) if side == "Buy" else sl > price * (1 + PLAN_LIVE_PAD)


def template_info_blocks():
    """Bang mo ta 3 template de de nho (gui kem khi mo nut Order Template)."""
    acc = lambda i: f"Acc{i + 1}"
    v1 = [[B(acc(i)), f"{tp:+g}%", pct_lbl(sl)] for i, (tp, sl) in enumerate(TP_V1)]
    v2 = [[B(acc(i)), f"{tp:+g}%", pct_lbl(sl)] for i, (tp, sl) in enumerate(TP_V2)]
    p1 = [[B(f"+{t:g}%"), "toàn bộ phần còn lại" if f >= 1 else f"{int(f * 100)}% phần còn lại",
           "—" if sl is None else ("giữ −2%" if sl == -2 else pct_lbl(sl))] for t, f, sl in PTP_STEPS]
    return [r_head("📋 Order Template"),
            r_par("TP / SL tính từ entry của TỪNG acc. Lệnh Short tự đảo chiều."),
            r_head("🧑🏻‍🤝‍🧑🏻 TP v1", 4), r_table(["Acc", "TP", "SL"], v1, [None, "right", "right"]),
            r_head("🧑🏻‍🤝‍🧑🏻 TP v2", 4), r_table(["Acc", "TP", "SL"], v2, [None, "right", "right"]),
            r_par("SL lời (= entry / +2 / +5 / +7%) chưa đặt được vì giá chưa tới: tạm để −2%, tool tự dời lên khi giá vượt qua."),
            r_head("Part-TP v1", 4), r_table(["Giá đạt", "Chốt", "SL dời về"], p1, [None, None, "right"]),
            r_par("Gỡ TP trên sàn, đặt SL −2%; tool tự chốt từng mốc (máy phải bật). Mốc đã bị giá vượt qua khi bấm sẽ được hỏi xác nhận trước.")]


def tpl_kb(sym):
    rows = [[{"text": label, "callback_data": f"tpl:{k}"}] for k, (label, _) in TEMPLATES.items()]
    if any(pl.get("sym") == sym and pl.get("type") != "trail" for pl in (cfg.get("plans") or {}).values()):
        rows.append([{"text": "✖ Huỷ template đang chạy", "callback_data": "tpl:x"}])
    rows.append([{"text": "⬅️ Đóng", "callback_data": "tplclose"}])
    return {"inline_keyboard": rows}


async def tpl_info_show(chat, on):
    """Mo Order Template: gui bang mo ta (o tren) kem cac nut template (o duoi). on=False: xoa tin do."""
    sym = sel_sym() if on else None
    if on and sym:
        blocks = template_info_blocks()
        blocks[0] = r_head(f"📋 Order Template — {coin_of(sym)}")
        mid, _ = await _send_rich(chat, f"📋 Order Template — {coin_of(sym)}: TP v1 / TP v2 / Part-TP v1", blocks, tpl_kb(sym))
        track_new("tpl_info", chat, mid)
    else:
        track_new("tpl_info", chat)            # dong menu / chua chon coin -> xoa bang mo ta


def template_hits(k, sym):
    """Nhung gi se KHOP NGAY neu kich hoat template luc nay. -> [dong canh bao]"""
    pos = acc_positions(sym)
    if not pos:
        return []
    px = cur_price({"symbol": sym, "entry": pos[0][1]["avg"]})
    out = []
    for i, (c, p) in enumerate(pos):
        e, sd = p["avg"], p["side"]
        d = 1 if sd == "Buy" else -1
        gain = (px / e - 1) * 100 * d
        if k in ("v1", "v2"):
            tp_pct, sl_pct = (TP_V1 if k == "v1" else TP_V2)[min(i, 4)]
            if gain >= tp_pct:
                out.append(f"🏁 {c.name}: giá đang {gain:+.2f}%, đã vượt TP {tp_pct:+g}% → chốt lời NGAY toàn bộ acc này")
            elif sl_pct < 0 and gain <= sl_pct:
                out.append(f"💀 {c.name}: giá đang {gain:+.2f}%, đã qua SL {sl_pct:+g}% → cắt lỗ NGAY toàn bộ acc này")
        else:
            if gain <= -SL_BASE:
                out.append(f"💀 {c.name}: giá đang {gain:+.2f}%, đã qua SL −{SL_BASE:g}% → cắt lỗ NGAY toàn bộ acc này")
            else:
                hit = [t for t, _, _ in PTP_STEPS if gain >= t]
                if hit:
                    left = 1.0
                    for t, f, _ in PTP_STEPS[:len(hit)]:
                        left *= (1 - f)
                    out.append(f"🎯 {c.name}: giá đang {gain:+.2f}%, đã qua mốc " + ", ".join(f"+{t:g}%" for t in hit)
                               + (" → chốt NGAY toàn bộ" if left <= 0 else f" → chốt NGAY ~{(1 - left) * 100:.0f}% size"))
    return out


async def apply_template(k, sym):
    plans = cfg.setdefault("plans", {})
    for key in [x for x, pl in plans.items() if pl.get("sym") == sym and pl.get("type") != "trail"]:
        plans.pop(key)                         # template moi thay template cu cua coin nay
    pos = acc_positions(sym)
    if not pos:
        return "Không có position nào đang mở."
    price = cur_price({"symbol": sym, "entry": pos[0][1]["avg"]})
    title, lines = TEMPLATES[k][0], []
    busy["n"] += 1
    try:
        for i, (c, p) in enumerate(pos):
            e, sd = p["avg"], p["side"]
            gain = (price / e - 1) * 100 * (1 if sd == "Buy" else -1)
            stop_now = (k == "p1" and gain <= -SL_BASE)
            if k in ("v1", "v2"):
                tp_pct, sl_pct = (TP_V1 if k == "v1" else TP_V2)[min(i, 4)]
                tp, sl = lvl(e, sd, tp_pct), lvl(e, sd, sl_pct)
                if gain >= tp_pct or (sl_pct < 0 and gain <= sl_pct):     # muc da bi vuot -> khop ngay (ban da xac nhan)
                    rows = await close_one(c, only=sym)
                    add_realized(rows)
                    pnl = sum(x.get("pnl", 0) for x in rows)
                    okc = rows and all(x.get("ok") for x in rows)
                    what = "chốt lời" if gain >= tp_pct else "cắt lỗ"
                    lines.append(f"{'✅' if okc else '❌'} {c.name}: {what} ngay toàn bộ (giá {gain:+.2f}%) {dot(pnl)} {pnl:+.2f}"
                                 + ("" if okc else f" — {rows[0].get('err') if rows else '?'}"))
                    continue
                wait = not sl_valid(sd, sl, price)
                ok, err = await set_tpsl_one(c, p, tp=tp, sl=lvl(e, sd, -SL_BASE) if wait else sl)
                if ok and wait:
                    plans[f"{c.name}:{sym}"] = {"type": "slwait", "acc": c.name, "sym": sym, "side": sd,
                                                "entry": e, "sl": sl, "sl_pct": sl_pct}
                lines.append(f"{'✅' if ok else '❌'} {c.name}: TP {num(tp)} ({tp_pct:+g}%) · SL " +
                             (f"{num(lvl(e, sd, -SL_BASE))} (−{SL_BASE:g}%), tự dời lên {num(sl)} ({pct_lbl(sl_pct)}) khi giá vượt qua"
                              if wait else f"{num(sl)} ({pct_lbl(sl_pct)})") + ("" if ok else f" — {err[:60]}"))
            elif stop_now:                     # Part-TP: gia da qua SL −2% -> cat lo ngay (ban da xac nhan)
                rows = await close_one(c, only=sym)
                add_realized(rows)
                pnl = sum(x.get("pnl", 0) for x in rows)
                lines.append(f"{'✅' if rows and all(x.get('ok') for x in rows) else '❌'} {c.name}: cắt lỗ ngay toàn bộ (giá {gain:+.2f}%) {dot(pnl)} {pnl:+.2f}")
            else:                              # Part-TP v1: go TP tren san, SL −2%, tool tu chot theo moc
                ok, err = await set_tpsl_one(c, p, tp=0, sl=lvl(e, sd, -SL_BASE))
                if ok:
                    plans[f"{c.name}:{sym}"] = {"type": "ptp", "acc": c.name, "sym": sym, "side": sd,
                                                "entry": e, "step": 0}
                lines.append(f"{'✅' if ok else '❌'} {c.name}: entry {num(e)} · SL {num(lvl(e, sd, -SL_BASE))} (−{SL_BASE:g}%) · đã gỡ TP"
                             + ("" if ok else f" — {err[:60]}"))
    finally:
        busy["n"] -= 1
    cfg.setdefault("tpl_applied", {})[sym] = k
    save_cfg()
    live.update(png_sym=None)
    head = f"📋 {title} — {coin_of(sym)}"
    if k == "p1":
        head += "\nTool tự chốt: " + " → ".join(f"+{t:g}%: {int(f * 100)}%" for t, f, _ in PTP_STEPS) + " (của phần còn lại)"
    log(head.replace("\n", " | "))
    return head + "\n" + "\n".join(lines)


async def cancel_plans(sym):
    plans = cfg.setdefault("plans", {})
    gone = [x for x, pl in plans.items() if pl.get("sym") == sym and pl.get("type") != "trail"]
    for x in gone:
        plans.pop(x)
    (cfg.get("tpl_applied") or {}).pop(sym, None)
    save_cfg()
    return f"✖ Đã huỷ template của {coin_of(sym)} ({len(gone)} acc). TP / SL đang đặt trên sàn giữ nguyên."


def plan_note(sym):
    """1 dong tren /status: template dang ap dung cho coin nay."""
    pl = [x for x in (cfg.get("plans") or {}).values() if x.get("sym") == sym and x.get("type") != "trail"]
    applied = (cfg.get("tpl_applied") or {}).get(sym)
    if not pl:
        return f"📋 Template: {TEMPLATES[applied][0]} (đã đặt TP / SL)" if applied in TEMPLATES else "📋 Template: None"
    ptp = [x for x in pl if x["type"] == "ptp"]
    if ptp:
        st = min(x["step"] for x in ptp)
        nxt = f" · mốc tiếp +{PTP_STEPS[st][0]:g}%" if st < len(PTP_STEPS) else ""
        return f"📋 Template: Part-TP v1 · đã qua {st}/{len(PTP_STEPS)} mốc{nxt}"
    w = [x["acc"] for x in pl if x["type"] == "slwait"]
    return f"📋 Template: TP v2 · chờ dời SL lời: {', '.join(w)}" if w else "📋 Template: TP v2"


async def plan_step(key, pl, c, p, px):
    """Thuc hien 1 buoc cua template cho 1 acc. -> (khoa nhom tin bao, dong bao, xoa template?)"""
    e, sd = pl["entry"], pl["side"]
    if pl["type"] == "trail":
        q = min(D(str(pl["qty"])), D(str(p["size"])))
        rows = await close_one(c, plan={pl["sym"]: q})
        add_realized(rows)
        okc = rows and all(x.get("ok") for x in rows)
        pnl = sum(x.get("pnl", 0) for x in rows)
        await refresh_one(c)
        return (("trail", pl["sym"], pl["rate"], pl["peak"]),
                f"{c.name}: " + (f"chốt {fmt(q)} (~{float(q) * px:.2f} USDT) giá {num(px)} {dot(pnl)} {pnl:+.2f}" if okc
                                 else f"❌ chốt lỗi: {rows[0].get('err') if rows else '?'}"), True)
    if pl["type"] == "slwait":
        ok, err = await set_tpsl_one(c, p, sl=pl["sl"])
        return (("sl", pl["sym"]), f"{'✅' if ok else '❌'} {c.name}: SL → {num(pl['sl'])} ({pct_lbl(pl['sl_pct'])})"
                + ("" if ok else f" — {err[:60]}"), ok)
    st = pl["step"]
    trig, frac, new_sl = PTP_STEPS[st]
    ins = instruments.get(pl["sym"])
    size = D(str(p["size"]))
    q = size if frac >= 1 else floor_step(size * D(str(frac)), ins["step"])
    line = f"{c.name}: "
    if q >= ins["min"] or q == size:
        rows = await close_one(c, plan={pl["sym"]: q})
        add_realized(rows)
        okc = rows and all(x.get("ok") for x in rows)
        pnl = sum(x.get("pnl", 0) for x in rows)
        line += (f"chốt {fmt(q)} (~{float(q) * px:.2f} USDT) {dot(pnl)} {pnl:+.2f}" if okc
                 else f"❌ chốt lỗi: {rows[0].get('err') if rows else '?'}")
    else:
        line += "phần chốt nhỏ hơn mức tối thiểu của sàn — bỏ qua"
    if new_sl is not None and q < size:
        ok, err = await set_tpsl_one(c, p, sl=lvl(e, sd, new_sl))
        line += f" · SL → {num(lvl(e, sd, new_sl))} ({pct_lbl(new_sl)})" + ("" if ok else f" ❌ {err[:50]}")
    await refresh_one(c)                       # cap nhat size con lai ngay, tranh chot tiep theo so lieu cu
    pl["step"] = st + 1
    return (("ptp", pl["sym"], trig, int(frac * 100)), line, pl["step"] >= len(PTP_STEPS) or q == size)


def pct_lbl(x):
    return "= entry" if x == 0 else f"{x:+g}%"


async def plan_loop():
    """Theo doi gia moi giay: dat SL loi khi gia vuot qua (TP v2), chot loi tung phan (Part-TP v1).
    Cac acc duoc xu ly CUNG LUC de khong cham."""
    while True:
        await asyncio.sleep(1)
        ap = cfg.get("tpl_applied") or {}
        if ap and all((status.get(c.name) or {}).get("t") for c in clients):
            open_syms = {p["symbol"] for c in clients for p in (status.get(c.name) or {}).get("positions") or []}
            for sym in [x for x in ap if x not in open_syms]:
                ap.pop(sym); save_cfg()        # position da dong het -> template ket thuc
        plans = cfg.get("plans") or {}
        if not plans or busy["n"]:
            continue
        try:
            todo, changed = [], False
            px_ok = time.time() - prices["t"] <= PRICE_MAX_AGE
            for key, pl in list(plans.items()):
                c = next((x for x in clients if x.name == pl["acc"]), None)
                p = next((x for x in (status.get(pl["acc"]) or {}).get("positions") or []
                          if x["symbol"] == pl["sym"] and x["side"] == pl["side"]), None)
                if not c or not p:             # position da dong / acc khong con -> bo template
                    if not (status.get(pl["acc"]) or {}).get("error"):
                        plans.pop(key); changed = True
                    continue
                px = prices["map"].get(pl["sym"]) if px_ok else None
                if not px:
                    continue
                gain = (px / pl["entry"] - 1) * 100 * (1 if pl["side"] == "Buy" else -1)
                if pl["type"] == "slwait":
                    hit = sl_valid(pl["side"], pl["sl"], px)
                elif pl["type"] == "trail":
                    hit = trail_tick(pl, px)
                else:
                    hit = pl["step"] < len(PTP_STEPS) and gain >= PTP_STEPS[pl["step"]][0]
                if hit:
                    todo.append((key, pl, c, p, px))
            if todo:
                busy["n"] += 1
                try:
                    res = await asyncio.gather(*(plan_step(*t) for t in todo), return_exceptions=True)
                finally:
                    busy["n"] -= 1
                events = {}
                for (key, pl, c, p, px), r in zip(todo, res):
                    if isinstance(r, Exception):
                        log(f"Order Template {c.name}: {type(r).__name__}: {str(r)[:100]}")
                        continue
                    ek, line, done = r
                    events.setdefault(ek, []).append(line)
                    if done:
                        plans.pop(key, None)
                changed = True
                for k, lines in events.items():
                    head = (f"📋 TP v2 — {coin_of(k[1])}: giá đã vượt mức, dời SL lời" if k[0] == "sl"
                            else f"🧵 Trailing Stop {k[2]:g}% — {coin_of(k[1])}: giá hồi {k[2]:g}% từ đỉnh {num(k[3])}, đã chốt"
                            if k[0] == "trail"
                            else f"🎯 Part-TP v1 — {coin_of(k[1])} +{k[2]:g}%: chốt {k[3]}% phần còn lại")
                    log(head)
                    send(cfg["bot_owner_id"], head + "\n" + "\n".join(sorted(lines)))
            if changed:
                save_cfg()
                live_refresh_now()
        except Exception as e:
            log(f"Order Template: {type(e).__name__}: {str(e)[:120]}")


# ===== Trailing Stop (giong Binance: Callback Rate · Size · Activation Price) =====
TRAIL_PCTS = (1, 2, 3, 5, 10)


def trail_tick(pl, px):
    """Cap nhat dinh / kich hoat cho 1 Trailing Stop cua bot. -> True neu gia da hoi du callback (phai chot)."""
    up = pl["side"] == "Buy"
    if not pl.get("on"):
        if pl.get("act") and not (px >= pl["act"] if up else px <= pl["act"]):
            return False
        pl["on"], pl["peak"] = True, px
        log(f"🧵 Trailing Stop {coin_of(pl['sym'])} {pl['acc']}: đã kích hoạt ở giá {num(px)}")
    if (px > pl["peak"]) if up else (px < pl["peak"]):
        pl["peak"] = px
    stop = pl["peak"] * (1 - pl["rate"] / 100) if up else pl["peak"] * (1 + pl["rate"] / 100)
    return px <= stop if up else px >= stop


def trail_parse(txt, px=None):
    """'3' / '3 200' / '3 200 4.10' / '3 all 4.10' -> (callback %, size USDT hoac None = toan bo, gia kich hoat hoac None).
    Sai dinh dang -> None. Chua ro y (so kieu 1.000, size trong giong gia, gia kich hoat qua xa gia hien tai) -> cau ly do
    de hoi lai, KHONG tu doan. px = gia hien tai."""
    src = (txt or "").upper()
    t = src.replace("/", " ").replace("USDT", " ").split()
    if not 1 <= len(t) <= 3:
        return None
    rate, why = read_num(t[0].rstrip("%"))
    if rate is None:
        return group_note(t[0]) if why == "group" else None
    size = act = None
    if len(t) >= 2 and t[1] not in ("ALL", "MAX", "-", "100%", "0"):
        size, why = read_num(t[1])
        if size is None:
            return group_note(t[1]) if why == "group" else None
    if len(t) == 3 and t[2] not in ("-", "0"):
        act, why = read_num(t[2])
        if act is None:
            if why != "group":
                return None
            near = [a for a in group_reads(t[2]) if px and px / 20 <= a <= px * 20]
            if len(near) != 1:             # gia kieu 96.000: chi khi dung 1 cach doc nam gan gia hien tai moi dung cach do
                return group_note(t[2])
            act = near[0]
    if not 0.1 <= rate <= 30 or (size is not None and size <= 0) or (act is not None and act <= 0):
        return None
    if px:
        if act is not None and not px / 20 <= act <= px * 20:
            return (f"Giá kích hoạt {t[2]} quá xa giá hiện tại ({num(px)}) — kiểm tra lại. "
                    "Thứ tự: Callback% · Size USDT · Activation Price")
        if size is not None and len(t) == 2 and "USDT" not in src and px * 0.8 <= size <= px * 1.25:
            return (f"{t[1]} gần bằng giá hiện tại ({num(px)}) nên tool không chắc đó là size hay giá kích hoạt. "
                    f"Là size thì gõ: {t[0]} {t[1]}usdt · Là giá kích hoạt thì gõ: {t[0]} all {t[1]}")
    return rate, size, act


def trail_note(sym):
    """Dong Trailing Stop tren /status (tren san + bot tu theo doi) hoac None."""
    out = []
    nat = [(c, p) for c, p in acc_positions(sym) if float(p.get("ts") or 0) > 0]
    if nat:
        px = cur_price({"symbol": sym, "entry": nat[0][1]["avg"]})
        dist = float(nat[0][1]["ts"])
        act = float(nat[0][1].get("act") or 0)
        out.append(f"🧵 Trailing {len(nat)} acc · hồi ~{dist / px * 100:.2f}% (cách {num(dist)})"
                   + (f" · kích hoạt {num(act)}" if act else ""))
    bot = [x for x in (cfg.get("plans") or {}).values() if x.get("sym") == sym and x.get("type") == "trail"]
    if bot:
        b = bot[0]
        usd = sum(float(x["qty"]) for x in bot) * cur_price({"symbol": sym, "entry": b["entry"]})
        up = b["side"] == "Buy"
        if b.get("on"):
            stop = b["peak"] * (1 - b["rate"] / 100) if up else b["peak"] * (1 + b["rate"] / 100)
            st = f"đỉnh {num(b['peak'])} → chốt khi {'≤' if up else '≥'} {num(stop)}"
        else:
            st = f"chờ giá chạm {num(b['act'])}"
        out.append(f"🧵 Trailing {b['rate']:g}% · ~{usd:.2f} USDT ({len(bot)} acc, tool theo dõi) · {st}")
    return "\n".join(out) or None


def trail_has(sym):
    return bool(trail_note(sym))


async def trail_native(c, p, rate, act, px):
    """Dat Trailing Stop tren san Bybit cho TOAN BO position 1 acc. rate = 0 -> go. -> (ok, loi, khoang cach)"""
    ins = instruments.get(p["symbol"])
    if not ins:
        await load_instruments(p["symbol"])
        ins = instruments.get(p["symbol"])
    body = {"category": "linear", "symbol": p["symbol"], "tpslMode": "Full", "positionIdx": p["idx"]}
    dist = D(0)
    if rate:
        dist = max(round_tick(D(str((act or px) * rate / 100)), ins["tick"]), ins["tick"])
        body["trailingStop"] = fmt(dist)
        if act:
            body["activePrice"] = fmt(round_tick(D(str(act)), ins["tick"]))
    else:
        body["trailingStop"] = "0"
    r = await c.req("POST", "/v5/position/trading-stop", body)
    return r.get("retCode") in (0, 34040), str(r.get("retMsg")), dist


async def trail_ask(chat, sym, warn=None):
    fill_drop(chat)                        # dang dien do 1 lenh vao -> huy: tu gio so go vao la cua Trailing
    info = cc_info(sym)
    if not info:
        return send(chat, "Không có position nào đang mở.")
    text = ((("⚠️ " + warn + "\n") if warn else "") +
            f"🧵 Trailing Stop — {side_vn(info['side'])} {coin_of(sym)} · giá {num(info['price'])} · Total {info['total']:.2f} USDT\n"
            "Gõ: Callback%  [Size USDT]  [Activation Price]\n"
            "• 3 → giá hồi 3% từ đỉnh thì đóng toàn bộ\n"
            "• 3 20 → chỉ đóng 20 USDT (chia đều các acc)\n"
            f"• 3 all {num(lvl(info['price'], info['side'], 5))} → toàn bộ, chỉ bắt đầu bám khi giá chạm mức này\n"
            "Toàn bộ size: đặt thẳng trên sàn (chạy cả khi tắt máy). Một phần size: tool tự theo dõi (máy phải bật).")
    a = num(lvl(info["price"], info["side"], 5))
    blocks = prompt_blocks("🧵 Trailing Stop",
                           [["Position", B(f"{side_vn(info['side'])} {coin_of(sym)}")], ["Giá", num(info["price"])],
                            ["Total Size", f"{info['total']:.2f} USDT"]],
                           [["3", "Hồi 3% từ đỉnh → đóng toàn bộ"], ["3 20", "Chỉ đóng 20 USDT"],
                            [f"3 all {a}", f"Toàn bộ, bắt đầu bám khi giá chạm {a}"]],
                           "Thứ tự: Callback% · Size USDT · Activation Price. Toàn bộ size: đặt trên sàn, chạy cả khi tắt máy. "
                           "Một phần size: tool tự theo dõi, máy phải bật.", warn)
    rm, _ = await _send_rich(chat, text, blocks, {"force_reply": True, "input_field_placeholder": "Callback% [Size] [Activation]  (vd: 3)"})
    live["ctr"] = {"t": time.time(), "sym": sym}
    track_new("ctr", chat, rm)


TR_TTL = 60


async def trail_tp_ask(chat, sym, rate, size, act):
    """Position dang co TP -> hoi: go TP de trailing chay, hay giu TP."""
    pos = [(c, p) for c, p in acc_positions(sym) if float(p.get("tp") or 0) > 0]
    p0 = pos[0][1]
    tps = sorted({float(p["tp"]) for _, p in pos})
    tp_txt = num(tps[0]) if len(tps) == 1 else f"{num(tps[0])}–{num(tps[-1])}"
    pct = _pct_txt(tps[0], p0["avg"], p0["side"]) or ""
    live["tr_pending"] = (sym, rate, size, act, time.time() + TR_TTL)
    what = f"Trailing {rate:g}%" + (f" · {size:g} USDT" if size else "") + (f" · kích hoạt {num(act)}" if act else "")
    text = (f"🧵 {what} — {side_vn(p0['side'])} {coin_of(sym)}\n"
            f"Position đang có TP {tp_txt} ({pct}) trên sàn ở {len(pos)} acc: giá chạm TP trước thì đóng luôn ở TP, trailing không kịp chạy.\n"
            "Gỡ TP để trailing chạy, hay giữ TP?")
    blocks = [r_head(f"🧵 {what} — {side_vn(p0['side'])} {coin_of(sym)}"),
              r_par(["Position đang có ", B(f"TP {tp_txt} ({pct})"), f" trên sàn ở {len(pos)} acc. "
                     "Giá chạm TP trước thì đóng luôn ở TP, trailing không kịp chạy."]),
              r_foot(f"Gỡ TP: SL vẫn giữ để phòng giá dump trước khi trailing kích hoạt. Nút hết hạn sau {TR_TTL} giây.")]
    kb = {"inline_keyboard": [[{"text": "🧵 Gỡ TP, để trailing chạy", "callback_data": "trtp:1"}],
                              [{"text": "Giữ TP", "callback_data": "trtp:0"}]]}
    rm, _ = await _send_rich(chat, text, blocks, kb)
    track_new("tr_confirm", chat, rm)


async def trail_apply(chat, sym, rate, size=None, act=None, tp_choice=None):
    """Dat Trailing Stop cho coin sym tren moi acc. size None / >= tong -> tren san; nho hon -> tool tu theo doi.
    tp_choice: None = hoi neu position dang co TP; True = go TP truoc; False = giu TP."""
    info = cc_info(sym)
    if not info:
        live.pop("ctr", None)
        return send(chat, "Không có position nào đang mở.")
    if size is not None and size > info["total"] * 1.001 + 0.01:
        return await trail_ask(chat, sym, f"{size:g} USDT lớn hơn tổng position ({info['total']:.2f} USDT). Nhập lại.")
    if size is not None and size < info["total"] * 0.995 and size < info["min"]:
        return await trail_ask(chat, sym, f"{size:g} USDT quá nhỏ: tối thiểu {info['min']:.2f} USDT (mức tối thiểu của sàn cho mỗi acc).")
    live.pop("ctr", None)
    if tp_choice is None and any(float(p.get("tp") or 0) > 0 for _, p in acc_positions(sym)):
        track_new("ctr", chat)                 # xoa tin hoi Custom Trailing
        return await trail_tp_ask(chat, sym, rate, size, act)
    tp_note = ""
    if tp_choice:                              # go TP tren san truoc khi dat trailing
        has = [(c, p) for c, p in acc_positions(sym) if float(p.get("tp") or 0) > 0]
        res = await asyncio.gather(*(set_tpsl_one(c, p, tp=0) for c, p in has))
        bad = [c.name for (c, _), (ok, _) in zip(has, res) if not ok]
        tp_note = ("\n🧹 Đã gỡ TP " + (f"({len(has) - len(bad)}/{len(has)} acc, lỗi: {', '.join(bad)})" if bad else f"({len(has)} acc)")
                   + " — SL giữ nguyên")
        for c, _ in has:
            await refresh_one(c)
    px, up = info["price"], info["side"] == "Buy"
    note = ""
    if act and (act <= px if up else act >= px):
        note = f"\n(Giá kích hoạt {num(act)} đã bị vượt qua — bám ngay từ giá hiện tại)"
        act = None
    plans = cfg.setdefault("plans", {})
    for k in [k for k, pl in plans.items() if pl.get("sym") == sym and pl.get("type") == "trail"]:
        plans.pop(k)                           # Trailing moi thay Trailing cu (cua bot) cho coin nay
    head = f"🧵 Trailing Stop {rate:g}% — {side_vn(info['side'])} {coin_of(sym)}" + (f" · kích hoạt {num(act)}" if act else "")
    if size is None or size >= info["total"] * 0.995:
        busy["n"] += 1
        try:
            res = await asyncio.gather(*(trail_native(c, p, rate, act, px) for c, p in acc_positions(sym)))
        finally:
            busy["n"] -= 1
        lines = [f"{'✅' if ok else '❌'} {c.name}: " + (f"hồi {num(dist)} (~{rate:g}%) là đóng toàn bộ" if ok else err[:80])
                 for (c, _), (ok, err, dist) in zip(acc_positions(sym), res)]
        msg = head + " · toàn bộ size (đặt trên sàn)\n" + "\n".join(lines)
    else:
        plan = cc_plan(info, size)
        for c, p in acc_positions(sym):
            if c.name in plan:
                plans[f"trail:{c.name}:{sym}"] = {"type": "trail", "acc": c.name, "sym": sym, "side": p["side"],
                                                  "entry": p["avg"], "rate": rate, "qty": fmt(plan[c.name]),
                                                  "act": act, "on": False, "peak": None}
        for x in plans.values():               # khong co gia kich hoat -> bam ngay tu gia hien tai
            if x.get("type") == "trail" and x["sym"] == sym and not x["act"]:
                x["on"], x["peak"] = True, px
        msg = (head + f" · ~{sum(float(v) for v in plan.values()) * px:.2f} USDT ({len(plan)} acc)\n"
               + "\n".join(f"✅ {k}: {fmt(v)} (~{float(v) * px:.2f} USDT)" for k, v in plan.items())
               + "\nTool tự theo dõi giá mỗi giây — để tool chạy liên tục.")
    save_cfg()
    log(msg.split("\n")[0])
    track_new("ctr", chat)                     # xoa tin hoi
    live.update(menu=None)
    live_refresh_now()
    send(chat, msg + tp_note + note)


async def trail_remove(sym):
    plans = cfg.setdefault("plans", {})
    gone = [k for k, pl in plans.items() if pl.get("sym") == sym and pl.get("type") == "trail"]
    for k in gone:
        plans.pop(k)
    save_cfg()
    nat = [(c, p) for c, p in acc_positions(sym) if float(p.get("ts") or 0) > 0]
    res = await asyncio.gather(*(trail_native(c, p, 0, None, 0) for c, p in nat))
    lines = [f"{'✅' if ok else '❌'} {c.name}: " + ("đã gỡ" if ok else err[:80]) for (c, _), (ok, err, _) in zip(nat, res)]
    return (f"🧹 Đã gỡ Trailing Stop {coin_of(sym)}" + (f" (tool: {len(gone)} acc)" if gone else "")
            + ("\n" + "\n".join(lines) if lines else ""))


# ===== Enter custom TP-SL: go "TP SL" (% tu entry tung acc) =====
CTP_TTL = 300


def ctp_parse(txt):
    """'TP SL' -> (tp, sl) voi sl = % LO tinh tu entry (am = SL loi). Dau cua SL theo huong gia so voi entry:
    '50 +5' -> SL tren entry 5% (SL loi) · '50 -5' / '50 5' -> SL duoi entry 5% (SL lo) · '50 0' -> SL = entry.
    Chi nhan so ro rang (khong nhan 1e3, inf, 1.000...) -> khong ro thi None de hoi lai."""
    t = (txt or "").replace("%", " ").replace("/", " ").replace(";", " ").strip()
    parts = t.replace("−", "-").replace("–", "-").split()
    if len(parts) != 2:
        return None
    vals = [read_num(x.lstrip("+-"))[0] if re.match(r"^[+-]?[0-9]", x) else None for x in parts]
    if None in vals:
        return None
    tp = -vals[0] if parts[0].startswith("-") else vals[0]
    sl = -abs(vals[1]) if parts[1].startswith("+") else abs(vals[1])
    return (tp, sl) if tp > 0 else None


async def ctp_ask(chat, sym, warn=None):
    fill_drop(chat)                        # dang dien do 1 lenh vao -> huy: tu gio so go vao la TP SL cua position
    pos = acc_positions(sym)
    if not pos:
        return send(chat, "Không có position nào đang mở.")
    e = sum(float(p["size"]) * p["avg"] for _, p in pos) / sum(float(p["size"]) for _, p in pos)
    sd = pos[0][1]["side"]
    px = cur_price({"symbol": sym, "entry": e})
    gain = (px / e - 1) * 100 * (1 if sd == "Buy" else -1)
    text = ((("⚠️ " + warn + "\n") if warn else "") +
            f"✏️ Custom TP-SL — {side_vn(sd)} {coin_of(sym)} · entry {num(e)} · giá {num(px)} ({gain:+.2f}%)\n"
            "Gõ: TP SL (tính % từ entry của từng acc)\n"
            "• 50 -5 → TP +50%, SL −5% (lỗ)\n• 50 +5 → TP +50%, SL +5% (lời)\n• 50 0 → TP +50%, SL hoà vốn")
    p0 = pos[0][1]
    cur = " · ".join(x for x in (f"TP {num(float(p0['tp']))}" if float(p0.get("tp") or 0) else "",
                                f"SL {num(float(p0['sl']))}" if float(p0.get("sl") or 0) else "") if x) or "chưa có"
    info = [["Position", B(f"{side_vn(sd)} {coin_of(sym)}")], ["Entry", num(e)],
            ["Giá", f"{num(px)} ({gain:+.2f}%)"], ["Đang đặt", cur]]
    t50 = f"{num(lvl(e, sd, 50))} · +50%"
    how = [["50 -5", t50, f"{num(lvl(e, sd, -5))} · −5% lỗ"],
           ["50 +5", t50, f"{num(lvl(e, sd, 5))} · +5% lời"],
           ["50 0", t50, f"{num(e)} · hoà vốn"]]
    blocks = prompt_blocks("✏️ Custom TP-SL", info, how,
                           "Gõ TP rồi SL, tính % từ entry của từng acc. SL không dấu (50 5) = SL lỗ. Short tự đảo chiều.", warn,
                           how_head=("Gõ", "TP", "SL"))
    rm, _ = await _send_rich(chat, text, blocks, {"force_reply": True, "input_field_placeholder": "TP SL  (vd: 50 +5)"})
    live["ctp"] = {"t": time.time(), "sym": sym}
    track_new("ctp", chat, rm)


def ctp_hits(sym, tp, sl):
    """Acc nao se KHOP NGAY voi TP/SL nay + goi y muc an toan. -> (dong canh bao, goi y)"""
    out, gains, rows = [], [], []
    for c, p in acc_positions(sym):
        e, sd = p["avg"], p["side"]
        px = cur_price({"symbol": sym, "entry": e})
        g = (px / e - 1) * 100 * (1 if sd == "Buy" else -1)
        gains.append(g)
        if g >= tp:
            out.append(f"🏁 {c.name}: giá đang {g:+.2f}% ≥ TP +{tp:g}% → chốt lời NGAY toàn bộ acc này")
            rows.append([c.name, f"{g:+.2f}%", "🏁 chạm TP"])
        elif g <= -sl:
            out.append(f"💀 {c.name}: giá đang {g:+.2f}% ≤ SL {pct_lbl(-sl)} → đóng NGAY toàn bộ acc này")
            rows.append([c.name, f"{g:+.2f}%", "💀 chạm SL"])
    tips = []
    if gains and max(gains) >= tp:
        tips.append(("TP", f"{math.floor(max(gains)) + 1}", f"trở lên · giá đang {max(gains):+.2f}%"))
    if gains and min(gains) <= -sl:
        good = math.floor(-min(gains)) + 1
        sug = f"-{good}" if good > 0 else "0" if good == 0 else f"+{-good}"
        tips.append(("SL", sug, f"hoặc thấp hơn · giá đang {min(gains):+.2f}%"))
    return out, tips, rows


async def ctp_apply(chat, sym, tp, sl, force=False):
    hits, tips, hrows = ctp_hits(sym, tp, sl)
    if hits and not force:
        live["ctp_pending"] = (sym, tp, sl, time.time() + 60)
        txt = (f"⚠️ TP +{tp:g}% / SL {pct_lbl(-sl)} cho {coin_of(sym)} sẽ KHỚP LỆNH NGAY:\n" + "\n".join(hits)
               + ("\n\n💡 " + "\n💡 ".join(f"{k} {v} ({w})" for k, v, w in tips) if tips else "")
               + "\n\nTiếp tục, hoặc Cancel rồi gõ lại số khác. (nút hết hạn sau 60 giây)")
        blocks = [r_head("⚠️ Sẽ khớp lệnh ngay"),
                  r_par([f"TP +{tp:g}% · SL {pct_lbl(-sl)} cho ", B(coin_of(sym)), " — các acc này sẽ bị đóng ngay:"]),
                  r_table(["Acc", "Giá", "Lý do"], hrows, [None, "right", None])]
        if tips:
            blocks += [r_par([B("💡 Gợi ý để không bị khớp")]),
                       r_table(["", "Nên gõ", ""], [[k, K(v), w] for k, v, w in tips], show_header=False)]
        blocks.append(r_foot("Tiếp tục: acc chạm mức bị đóng ngay, acc còn lại được đặt TP/SL. Cancel: gõ lại số khác. Nút hết hạn sau 60 giây."))
        rm, _ = await _send_rich(chat, txt, blocks, {"inline_keyboard": [[{"text": "✅ Tiếp tục", "callback_data": "ctpok"},
                                                                         {"text": "✖ Cancel", "callback_data": "ctpno"}]]})
        track_new("ctp_confirm", chat, rm)
        return
    live.pop("ctp", None)
    (cfg.get("tpl_applied") or {}).pop(sym, None)              # sua tay -> template cu khong con dung
    cfg.setdefault("tpsl_src", {})[sym] = "Custom TP-SL"
    for x in [k for k, pl in (cfg.get("plans") or {}).items() if pl.get("sym") == sym and pl.get("type") != "trail"]:
        cfg["plans"].pop(x)
    save_cfg()
    lines = []

    async def one(c, p):
        e, sd = p["avg"], p["side"]
        px = cur_price({"symbol": sym, "entry": e})
        g = (px / e - 1) * 100 * (1 if sd == "Buy" else -1)
        if g >= tp or g <= -sl:                # da xac nhan -> khop ngay
            rows = await close_one(c, only=sym)
            add_realized(rows)
            pnl = sum(x.get("pnl", 0) for x in rows)
            okc = rows and all(x.get("ok") for x in rows)
            return (f"{'✅' if okc else '❌'} {c.name}: {'chốt lời' if g >= tp else 'cắt lỗ'} ngay toàn bộ (giá {g:+.2f}%) "
                    f"{dot(pnl)} {pnl:+.2f}")
        tpp, slp = lvl(e, sd, tp), lvl(e, sd, -sl)
        ok, err = await set_tpsl_one(c, p, tp=tpp, sl=slp)
        return f"{'✅' if ok else '❌'} {c.name}: TP {num(tpp)} (+{tp:g}%) · SL {num(slp)} ({pct_lbl(-sl)})" + ("" if ok else f" — {err[:60]}")
    busy["n"] += 1
    try:
        lines = await asyncio.gather(*(one(c, p) for c, p in acc_positions(sym)))
    finally:
        busy["n"] -= 1
    track_new("ctp", chat)                     # xoa tin hoi
    live.update(png_sym=None)
    live_refresh_now()
    head = f"✏️ Custom TP-SL — {coin_of(sym)}: TP +{tp:g}% · SL {pct_lbl(-sl)} (từ entry từng acc)"
    log(head)
    send(chat, head + "\n" + "\n".join(lines))


MARGIN_CODES = (110004, 110006, 110007, 110012, 110039, 110040, 110044, 110045, 110051, 110052, 110053)


def short_margin(r):
    """Bybit tu choi vi khong du ky quy / so du (gom ca 'tai san khong du cho ky quy', 'lenh se gay thanh ly ngay')."""
    m = str(r.get("retMsg", "")).lower()
    return (r.get("retCode") in MARGIN_CODES or "insufficient" in m or "not enough" in m
            or "cannot cover" in m or "unable to cover" in m)


TRANSIENT_CODES = (10000, 10006, 10016, 10019, 10429, 131001, 110063, 110079)
TRANSIENT_WORDS = ("too many visits", "server error", "server timeout", "internal system error", "try again later",
                   "please try again", "restarting", "service unavailable", "system busy", "svc error")


def transient(r):
    """Loi TAM THOI phia Bybit / duong truyen (qua tai, dang xu ly, gioi han toc do, dang quyet toan...):
    cho mot nhip roi gui lai dung lenh do la qua — khong can doi size hay don bay."""
    code, m = r.get("retCode"), str(r.get("retMsg", "")).lower()
    if code == -1:
        return m.startswith("http 5") or m.startswith("http 429") or "mạng tới bybit" in m
    return code in TRANSIENT_CODES or any(w in m for w in TRANSIENT_WORDS)


UNSURE = -2                # ma noi bo: khong chac lenh da toi Bybit hay chua (mat mang luc gui) -> khong dat lenh moi thay the
PERMANENT_CODES = (10003, 10004, 10005, 10007, 10008, 10009, 10010, 10024, 10027, 10028, 10029, 33004,
                   110023, 110042, 110066, 110067, 110068, 110069, 110070, 110071, 110088, 110095, 110103)


def permanent(r):
    """Loi ma doi size / don bay / gui lai deu vo ich (API key, quyen, IP, vung bi chan, coin bi khoa giao dich):
    bao loi ngay, khong ton thoi gian thu tiep."""
    m = str(r.get("retMsg", "")).lower()
    return (r.get("retCode") in PERMANENT_CODES or r.get("retCode") == UNSURE
            or any(w in m for w in ("api key", "apikey", "permission denied", "unmatched ip", "error sign")))


def min_reject(r):
    """Gia tri lenh nho hon muc toi thieu cua san (sat nguong: gia nhich / lam tron so luong)."""
    m = str(r.get("retMsg", "")).lower()
    return r.get("retCode") == 110094 or "notional value below" in m or "below the lower limit" in m


async def fix_tpsl(c, symbol, tp, sl, idx, side="Buy"):
    """Sau khi khop: dat lai TP/SL chinh xac theo gia entry thuc te."""
    if not tp and not sl:
        return
    ins = instruments[symbol]
    for _ in range(6):
        await asyncio.sleep(0.4)
        try:
            d = 1 if side == "Buy" else -1
            pos = [p for p in await c.positions() if p["symbol"] == symbol and p["side"] == side]
            if not pos or not pos[0]["avg"]:
                continue
            avg = D(pos[0]["avg"])
            body = {"category": "linear", "symbol": symbol, "tpslMode": "Full", "positionIdx": idx}
            if tp:
                body["takeProfit"] = fmt(round_tick(avg * (1 + d * D(tp) / 100), ins["tick"]))
            if sl:
                body["stopLoss"] = fmt(round_tick(avg * (1 - d * D(sl) / 100), ins["tick"]))
            r = await c.req("POST", "/v5/position/trading-stop", body)
            if r.get("retCode") in (0, 34040):
                return
            if transient(r):
                continue                   # Bybit loi tam thoi -> vong sau thu lai
            if "zero position" in str(r.get("retMsg", "")).lower():
                log(f"{c.name}: position {symbol} đã đóng trước khi kịp đặt lại TP/SL")
                return
            fill_note(f"⚠️ {c.name}: không đặt lại được TP/SL theo entry cho {coin_of(symbol)} ({str(r.get('retMsg'))[:70]}) "
                      f"— xem TP/SL của acc này ở /status, cần thì chỉnh bằng Edit TP & SL")
            return
        except Exception as e:
            log(f"⚠️ {c.name}: fix TP/SL: {e}")
    log(f"⚠️ {c.name}: không thấy position {symbol} để đặt TP/SL — KIỂM TRA TAY!")


async def execute_signal(text, source="telegram", t0=None):
    t0 = t0 or time.time()
    cmd = parse_command(text)
    if not cmd:
        return "Không phải lệnh hợp lệ"
    plan = plan_from_command(cmd)
    if plan[0] is None:
        log(f"Bỏ qua '{text.strip()}': {plan[1]}")
        return plan[1]
    notional, tp, sl = plan
    return await execute_order(cmd["coin"], notional, tp, sl, source, t0)


async def execute_order(coin, notional, tp, sl, source, t0=None, allin=None, side="Buy"):
    busy["n"] += 1
    try:
        return await _execute_order(coin, notional, tp, sl, source, t0, allin, side)
    except Exception as e:                 # loi bat ngo: khong duoc im lang — bao ngay de biet ma kiem tra / gui lai
        msg = (f"❌ Lỗi bất ngờ khi vào lệnh {str(coin).upper()}: {type(e).__name__}: {str(e)[:120]}\n"
               f"💡 Xem /status: acc nào chưa có position thì gửi lại lệnh.")
        log(msg); asyncio.create_task(notify(msg))
        return msg
    finally:
        busy["n"] -= 1


async def _execute_order(coin, notional, tp, sl, source, t0=None, allin=None, side="Buy"):
    """Mo Long coin voi gia tri position = notional USDT tren tat ca sub account."""
    t0 = t0 or time.time()
    if (cfg.get("realized") or {}).get("n") and not any((status.get(c.name) or {}).get("positions") for c in clients):
        cfg["realized"] = {"pnl": 0.0, "fee": 0.0, "n": 0}     # dot position moi -> tinh lai tu dau
    cmd = {"coin": coin.upper()}
    if not clients:
        msg = "❌ Chưa cài sub account nào\n💡 Mở tool trên máy, dán apikey=apisecret của từng sub vào ô Sub account rồi bấm Lưu."
        log(msg); asyncio.create_task(notify(msg))
        return msg
    symbol = await resolve_symbol(cmd["coin"])
    if not symbol and resolve_err["msg"]:
        msg = (f"❌ Chưa vào được lệnh {cmd['coin']}: không hỏi được Bybit về hợp đồng này ({resolve_err['msg'][:80]})\n"
               f"💡 Mạng tới Bybit đang lỗi: gửi lại lệnh sau vài giây.")
        log(msg); asyncio.create_task(notify(msg))
        return msg
    if not symbol:
        near = near_names(cmd["coin"])
        msg = (f"❌ Không tìm thấy hợp đồng {cmd['coin']}USDT trên Bybit\n"
               + (f"💡 Tên gần giống đang có trên Bybit: {', '.join(near)}. Gõ lại đúng tên — tool không tự chọn thay bạn."
                  if near else
                  "💡 Kiểm tra lại tên coin: phải là hợp đồng USDT Perpetual đang giao dịch trên Bybit. "
                  "Coin giá rất nhỏ thường có tiền tố, vd #1000pepe."))
        log(msg); asyncio.create_task(notify(msg))
        return msg
    price, perr = await get_price(symbol)
    if price is None:
        msg = f"❌ Không lấy được giá {symbol}: {perr}\n💡 Thường do mạng tới Bybit chập chờn: gửi lại lệnh sau vài giây."
        log(msg); asyncio.create_task(notify(msg))
        return msg
    cfg.setdefault("tpsl_src", {})[symbol] = source.split()[0] if source else "Lệnh"      # nguon TP / SL (cho Position History)
    if not acc_positions(symbol):              # mo position MOI cua coin nay -> Realized cua lan truoc khong con lien quan
        by = (cfg.get("realized") or {}).get("by") or {}
        if by.pop(symbol, None) is not None:
            log(f"Realized {coin_of(symbol)}: xoá số của position cũ (đã đóng) — position mới tính từ 0")
        cfg.setdefault("rz_new", {})[symbol] = time.time()   # khong tinh lai tu lich su (lich su la cua position cu)
    order_ack["t"] = 0.0
    order_stat.clear()
    order_stat.update(t=time.time(), sym=symbol, rt=[], resend=0, new=0, ws=0)
    res = await asyncio.gather(*(open_one(c, symbol, notional, tp, sl, price, allin, side) for c in clients))
    ms = int(((order_ack["t"] or time.time()) - t0) * 1000)
    if allin:
        mx = instruments[symbol]["maxlev"]
        lv = mx if allin[0] == "max" else min(allin[1], mx)
        sg = ("+", "-") if side == "Buy" else ("-", "+")
        head = (f"{'📥' if side == 'Buy' else '📤'} [{source}] MAX {side_vn(side)} {symbol} | đòn bẩy x{lv:g} (max của coin) | "
                f"TP {sg[0]}{tp:g}% | SL {sg[1]}{sl:g}% | {ms}ms")
        if sl and sl >= 90 / lv:
            head += (f"\n⚠️ SL {sg[1]}{sl:g}% xa hơn mức thanh lý ước tính (~{sg[1]}{100 / lv:.1f}%) — "
                     "có thể bị thanh lý trước khi chạm SL")
    else:
        sg = ("+", "-") if side == "Buy" else ("-", "+")
        head = (f"{'📥' if side == 'Buy' else '📤'} [{source}] {side_vn(side)} {symbol} | size {round(notional, 2):g} USDT | "
                f"TP {sg[0]}{tp:g}% | SL {sg[1]}{sl:g}% | {ms}ms")
    res = list(res) + order_hints(res, cmd["coin"], symbol, price, tp, sl, source, allin, notional)
    log(head)
    for line in res:
        log(line)
    opened = any(str(x).startswith("✅") for x in res)
    kb = None
    bad = " ".join(str(x) for x in res if str(x).startswith("❌")).lower()
    if not opened and not allin and ("size quá nhỏ" in bad or "minimum order value" in bad or "below the lower limit" in bad):
        mu = min_usdt(symbol, price)
        data = f"om:{'B' if side == 'Buy' else 'S'}:{cmd['coin']}:{tp:g}:{sl:g}:{int(time.time())}"
        if len(data.encode()) <= 64:
            kb = {"inline_keyboard": [[{"text": f"Open Minimum Order (~{mu:g} USDT)", "callback_data": data}]]}
            res.append(f"👇 Hoặc bấm Open Minimum Order: mở lại lệnh này với size tối thiểu ~{mu:g} USDT, "
                       f"TP {tp:g}% / SL {sl:g}% như lệnh trên (nút dùng được trong {OM_TTL // 60} phút).")
    asyncio.create_task(notify_order(head + "\n" + "\n".join(res), opened, kb))
    return head + "\n" + "\n".join(res)


def min_usdt(symbol, price):
    """Size USDT nho nhat de dat duoc lenh (da cong 2% du phong gia chay)."""
    ins = instruments[symbol]
    px = D(str(price))
    need = max(D(str(ins.get("minval", 0) or 0)) * D("1.03") / px, ins["min"])    # 3% du phong gia chay
    step = ins["step"] or D(1)
    q = (need / step).to_integral_value(rounding="ROUND_CEILING") * step      # so luong coin toi thieu, dung buoc san
    return math.ceil(float(q * px) * 100) / 100


def round_hint(symbol, price, notional):
    """San chi nhan so luong theo boi so cua 'buoc' (BTC: 0.001 BTC). Size USDT dat vao bi lam tron XUONG theo buoc do;
    mat tren 3% thi giai thich ro va goi y size de duoc them 1 buoc. -> dong goi y hoac None"""
    ins = instruments[symbol]
    step, px, base = ins["step"], D(str(price)), symbol[:-4]
    q = floor_step(D(str(notional)) / px, step)
    got = float(q * px)
    if q <= 0 or got >= float(notional) * 0.97:
        return None
    more = math.ceil(float((q + step) * px) * 1.005)       # +0.5% du phong gia nhich
    return (f"💡 {base} chỉ đặt được theo bội số {fmt(step)} {base} (≈ {float(step * px):,.2f} USDT) nên {notional:g} USDT được làm tròn "
            f"xuống {fmt(q)} {base} ≈ {got:,.2f} USDT. Muốn {fmt(q + step)} {base} thì đặt khoảng {more:g} USDT.")


def order_hints(res, coin, symbol, price, tp, sl, source, allin, notional=None):
    """Them dong 💡 huong dan cach sua cho cac loi thuong gap."""
    bad = " ".join(x for x in res if x.startswith("❌")).lower()
    ins, H = instruments[symbol], []
    okl = " ".join(x for x in res if x.startswith("✅"))
    if "giảm size còn" in okl:
        H.append("💡 Size đặt quá lớn so với số dư / mức đòn bẩy Bybit cho phép → tool đã tự hạ xuống size lớn nhất vào được (số thực tế ở từng acc phía trên).")
    elif okl and notional and not allin:
        rh = round_hint(symbol, price, notional)
        if rh:
            H.append(rh)
    if re.search(r"\(chia \d+ lệnh\)", okl):
        H.append(f"💡 Size vượt khối lượng tối đa cho 1 lệnh market của {symbol} (≈ {float(ins['maxmkt']) * price:,.0f} USDT) → tool đã tự chia thành nhiều lệnh nhỏ.")
    if not bad:
        return H
    base = symbol[:-4]
    if "size quá nhỏ" in bad or "minimum order value" in bad or "below the lower limit" in bad:
        mu = min_usdt(symbol, price)
        H.append(f"💡 Size tối thiểu của {symbol} là {fmt(ins['min'])} {base} ≈ {mu:g} USDT (giá {num(price)}).")
        if allin:
            lv = ins["maxlev"] if allin[0] == "max" else min(allin[1], ins["maxlev"])
            H.append(f"   {source} ở x{lv:g} cần ít nhất ~{mu / lv * 1.1:.2f} USDT khả dụng mỗi acc. Nạp thêm vốn vào acc.")
        elif source in ("/buy", "/sell"):
            H.append(f"   Gõ lại: {source} #{coin.lower()} {mu:g} {tp:g} {sl:g}")
        else:
            unit = float(cfg["size_unit"]) or 1
            H.append(f"   Lệnh kênh cần size ≥ {math.ceil(mu / unit * 100) / 100:g} (1 = {unit:g} USDT), hoặc đổi sang chế độ Custom với size ≥ {mu:g} USDT.")
    if "insufficient" in bad or "not enough" in bad:
        caps = []
        for c in clients:
            b = (status.get(c.name) or {}).get("balance")
            if b is not None:
                caps.append((b * SAFETY * ins["maxlev"], c.name, b))
        if caps:
            cap, name, b = min(caps)
            H.append(f"💡 Không đủ ký quỹ. Size tối đa mở được ở mọi acc: ~{cap:.0f} USDT "
                     f"({name} còn {b:.2f} USDT khả dụng, {symbol} max x{ins['maxlev']:g}).")
        else:
            H.append("💡 Không đủ ký quỹ: giảm size hoặc nạp thêm USDT vào Unified Trading Account của sub.")
    if "số dư = 0" in bad:
        H.append("💡 Acc chưa có USDT khả dụng: chuyển USDT vào Unified Trading Account của sub đó.")
    if "số dư không đủ để mở size tối thiểu" in bad:
        H.append("💡 Acc đó cần thêm USDT khả dụng (nạp thêm hoặc đóng bớt position khác) mới mở được lệnh nhỏ nhất của coin này.")
    if any(w in bad for w in ("too many visits", "server error", "server timeout", "try again", "http 5")):
        H.append("💡 Bybit đang quá tải / giới hạn tốc độ: tool đã tự gửi lại nhiều lần mà chưa qua. Gửi lại lệnh sau vài giây.")
    if "không chắc lệnh đã vào" in bad:
        H.append("💡 Mạng tới Bybit lỗi đúng lúc gửi lệnh nên tool không dám gửi lệnh mới (sợ vào gấp đôi). Tool sẽ nhắn lại khi hỏi được Bybit; trong lúc chờ xem /status.")
    if "không lấy được số dư" in bad:
        H.append("💡 Không hỏi được Bybit số dư của acc đó (mạng tới Bybit lỗi hoặc API key của acc có vấn đề): gửi lại lệnh sau vài giây.")
    if "api key" in bad or "apikey" in bad or "sign" in bad:
        H.append("💡 API key/secret sai hoặc đã hết hạn: tạo lại API key của sub và dán lại vào tool (dạng apikey=apisecret).")
    if "permission" in bad:
        H.append("💡 API key thiếu quyền: bật Contract → Orders + Positions (Read-Write) cho API key của sub.")
    if "unmatched ip" in bad or " ip " in bad:
        H.append("💡 IP máy bạn không nằm trong danh sách IP của API key: thêm IP hiện tại hoặc bỏ giới hạn IP.")
    if "risk limit" in bad:
        H.append("💡 Vượt giới hạn rủi ro của Bybit ở mức đòn bẩy này: giảm size hoặc hạ /lev.")
    if "lệch giờ" in bad:
        H.append("💡 Tool đã tự đồng bộ lại giờ với Bybit: gửi lại lệnh sau vài giây.")
    if "max" in bad and "qty" in bad:
        H.append(f"💡 Vượt khối lượng tối đa cho 1 lệnh market của {symbol} ({fmt(ins['maxmkt'])} {base} ≈ {float(ins['maxmkt']) * price:,.0f} USDT): giảm size.")
    if not [h for h in H if "tool đã tự" not in h]:
        H.append("💡 Lỗi do Bybit trả về (dòng ❌ ở trên). Kiểm tra position mode là One-Way và acc là Unified Trading Account; nếu vẫn lỗi, chụp lại tin này để nhờ sửa.")
    return H


# ---------------------------------------------------------------------------
# Trinh bay tin nhan bot: ban chu (fallback) + ban Rich Message (Bot API 10.1+)
# Rich message = danh sach "blocks": heading / paragraph / table / footer.
# ---------------------------------------------------------------------------
def B(t):
    return {"type": "bold", "text": t}


def K(t):
    return {"type": "code", "text": t}


def cell(text, header=False, align=None):
    c = {"text": text} if text != "" else {}
    if header:
        c["is_header"] = True
    if align:
        c["align"] = align
    return c


def r_head(text, size=3):
    return {"type": "heading", "text": text, "size": size}


def r_par(text):
    return {"type": "paragraph", "text": text}


def r_table(header, rows, aligns=None, show_header=True):
    aligns = aligns or [None] * len(header)
    cells = [[cell(B(h), True, a) for h, a in zip(header, aligns)]] if show_header else []
    cells += [[cell(v, False, a) for v, a in zip(r, aligns)] for r in rows]
    return {"type": "table", "cells": cells, "is_bordered": True, "is_striped": True, "is_compact": True}


def r_foot(text):
    return {"type": "footer", "text": text}


STATUS_HEAD = ["Acc", "Position", "uPnL"]       # /status: PnL % nam duoi ten acc, tong phi o dong cuoi
STATUS_ALIGN = [None, None, "right"]


def coin_of(symbol):
    return symbol[:-4] if symbol.endswith("USDT") and len(symbol) > 4 else symbol




def num(x):
    """Gia: tu 1 tro len -> 2 so sau dau cham (2003.12); duoi 1 -> 4 chu so co nghia (0.01234)."""
    try:
        v = float(x)
        return f"{v:.2f}" if abs(v) >= 1 else f"{v:.4g}"
    except Exception:
        return str(x)


def dot(x):
    return "🟢" if x >= 0 else "🔴"


def side_vn(side):
    return "Long" if side == "Buy" else "Short"


pos_dirty = {}             # ten acc -> luc tool vua gui lenh (so lieu position dang nho co the da cu)


def cached_positions(c):
    """Position cua acc trong bang status neu con moi (< 4.5s) va da duoc cap nhat SAU lenh gan nhat cua tool.
    -> list, hoac None neu phai hoi lai Bybit."""
    st = status.get(c.name) or {}
    t = st.get("t") or 0
    if st.get("error") or time.time() - t > 4.5 or t - pos_dirty.get(c.name, 0) < 1.5:
        return None
    return st.get("positions")


async def close_one(c, pct=100, plan=None, only=None, ack=None):
    """Dong pct% moi position cua 1 acc (hoac dung so luong trong plan = {symbol: qty}),
    tra ve list dict ket qua (co phi + PnL thuc te neu lay duoc).
    Dung so lieu position tool dang nho (cap nhat 3 giay/lan) de gui lenh NGAY, khong hoi lai Bybit truoc;
    Bybit tu choi (position vua doi) -> hoi lai roi gui lai 1 lan. ack: list nhan thoi diem Bybit tra loi lenh."""
    rows = []
    try:
        t_ms = int(time.time() * 1000) + time_offset - 3000
        plist = cached_positions(c)
        from_cache = plist is not None
        if plist is None:
            plist = await c.positions()

        def close_qty(p):
            """-> (so luong, None) hoac (None, dong bao loi)"""
            if plan is not None:
                return fmt(min(D(str(plan[p["symbol"]])), D(str(p["size"])))), None
            if pct >= 100:
                return p["size"], None
            ins = instruments.get(p["symbol"])
            q = floor_step(D(p["size"]) * D(pct) / 100, ins["step"]) if ins else D(0)
            if not ins or q < ins["min"]:
                need = f"~{float(ins['min']) * p['avg']:.0f} USDT" if ins else "?"
                return None, {"acc": c.name, "symbol": p["symbol"], "ok": False,
                              "err": f"{pct}% của position (~{float(p['size']) * p['avg'] * pct / 100:.0f} USDT) nhỏ hơn mức tối thiểu {need} — chọn % lớn hơn"}
            return fmt(q), None

        async def order(p, qty):
            """Dong qty bang 1 lenh chi-giam (theo tai lieu Bybit, lenh chi-giam lon hon muc toi da 1 lenh duoc san tu chia).
            Neu Bybit van tu choi vi 'qua lon' -> tool tu chia thanh nhieu lenh bang nhau roi gui lai."""
            pos_dirty[c.name] = time.time()

            async def one(q):
                body = {"category": "linear", "symbol": p["symbol"],
                        "side": "Sell" if p["side"] == "Buy" else "Buy",
                        "orderType": "Market", "qty": q,
                        "reduceOnly": True, "positionIdx": p["idx"], "orderLinkId": f"bbc{os.urandom(8).hex()}"}
                return (await send_order(c, body))[0]
            ins_ = instruments.get(p["symbol"])
            r = await one(qty)
            if not ins_ or not qty_reject(r):
                return r
            total, done, cap, bad = D(str(qty)), D(0), ins_["maxmkt"], r
            for k in range(4):
                if k or total <= cap:                      # Bybit bao 1 lenh qua lon -> chia nho hon nua
                    cap = floor_step(min(cap, total - done) / 2, ins_["step"])
                    if cap < ins_["min"]:
                        break
                parts, bad = split_qty(total - done, cap, ins_["step"], ins_["min"]), None
                for i in range(0, len(parts), 5):
                    rs = await asyncio.gather(*(one(fmt(q)) for q in parts[i:i + 5]))
                    for q, x in zip(parts[i:i + 5], rs):
                        if x.get("retCode") == 0:
                            done += q
                        elif bad is None:
                            bad = x
                    if bad:
                        break
                if bad is None or not qty_reject(bad):
                    break
            return bad or {"retCode": 0, "retMsg": "OK"}
        for p in list(plist):
            if only and p["symbol"] != only:
                continue
            if plan is not None and p["symbol"] not in plan:
                continue
            if plan is None and pct < 100 and p["symbol"] not in instruments:
                try:
                    await load_instruments(p["symbol"])
                except Exception:
                    pass
            qty, bad = close_qty(p)
            if bad:
                rows.append(bad)
                continue
            r = await order(p, qty)
            if r.get("retCode") != 0 and from_cache:       # so lieu nho da cu -> hoi lai Bybit, gui lai 1 lan
                fresh = await c.positions()
                p2 = next((x for x in fresh if x["symbol"] == p["symbol"] and x["side"] == p["side"]), None)
                if p2 is None:
                    continue                               # position da dong tu truoc: khong con gi de dong
                p = p2
                qty, bad = close_qty(p)
                if bad:
                    rows.append(bad)
                    continue
                r = await order(p, qty)
            if ack is not None:
                ack.append(time.time())
            ok = r.get("retCode") == 0
            frac = float(qty) / float(p["size"]) if float(p["size"]) else 1
            rows.append({"acc": c.name, "symbol": p["symbol"], "side": p["side"], "size": qty,
                         "usd": float(qty) * p["avg"],
                         "lev": p["lev"], "entry": p["avg"], "exit": None, "fee": None,
                         "pnl": p["pnl"] * frac, "pct": p["pct"], "est": True,
                         "ok": ok, "err": "" if ok else str(r.get("retMsg"))})
        want = {x["symbol"] for x in rows if x["ok"]}
        agg = {}
        for _ in range(5):                 # cho Bybit ghi nhan ket qua dong lenh
            if not want:
                break
            await asyncio.sleep(0.5)
            r = await c.req("GET", "/v5/position/closed-pnl",
                            {"category": "linear", "startTime": str(t_ms), "limit": "100"})
            if r.get("retCode") != 0:      # vd Demo Trading khong ho tro
                break
            agg = {}
            for it in r["result"]["list"]:
                a = agg.setdefault(it["symbol"], {"pnl": 0.0, "fee": 0.0, "ev": 0.0, "xv": 0.0, "q": 0.0})
                a["pnl"] += float(it.get("closedPnl") or 0)
                a["fee"] += float(it.get("openFee") or 0) + float(it.get("closeFee") or 0)
                a["ev"] += float(it.get("cumEntryValue") or 0)
                a["xv"] += float(it.get("cumExitValue") or 0)
                a["q"] += float(it.get("closedSize") or it.get("qty") or 0)
            if want <= set(agg):
                break
        for x in rows:
            a = agg.get(x["symbol"])
            if x["ok"] and a and a["q"]:
                x.update(pnl=a["pnl"], fee=a["fee"], exit=a["xv"] / a["q"], est=False,
                         pct=(a["pnl"] / a["ev"] * 100) if a["ev"] else 0)
    except Exception as e:
        rows.append({"acc": c.name, "symbol": "", "ok": False, "err": str(e)[:120]})
    return rows


def add_realized(rows):
    rz = cfg.setdefault("realized", {"pnl": 0.0, "fee": 0.0, "n": 0})
    done = [x for x in rows if x.get("ok")]
    if not done:
        return
    rz["pnl"] += sum(x["pnl"] for x in done)
    rz["fee"] += sum(x["fee"] for x in done if x.get("fee") is not None)
    rz["n"] += 1
    if any(x.get("est") for x in done):
        rz["est"] = True
    by = rz.setdefault("by", {})                # theo tung coin -> hien ngay trong bang cua coin do
    for x in done:
        b = by.setdefault(x.get("symbol") or "?", {"pnl": 0.0, "fee": 0.0, "accs": [], "est": False})
        b["pnl"] += x["pnl"]
        b["fee"] += x["fee"] if x.get("fee") is not None else 0.0
        if x.get("acc") and x["acc"] not in b["accs"]:
            b["accs"].append(x["acc"])
        b["est"] = b["est"] or bool(x.get("est"))
    save_cfg()


def _pct_txt(lv, e, sd):
    if not lv or not e:
        return None
    v = round((lv / e - 1) * 100 * (1 if sd == "Buy" else -1), 2)
    return "= entry" if v == 0 else f"{v:+g}%"


def tpsl_snap():
    """Moi vong cap nhat: ghi lai TP / SL + nguon (template / Custom / lenh) dang dat cho tung acc.
    Position dong het -> chuyen ban ghi cuoi vao lich su (de Position History biet acc do chay TP / SL nao)."""
    live_s = cfg.setdefault("tpsl_live", {})
    hist = cfg.setdefault("tpsl_hist", {})
    ap, src = cfg.get("tpl_applied") or {}, cfg.get("tpsl_src") or {}
    plans = cfg.get("plans") or {}
    now = int(time.time() * 1000) + time_offset
    seen, changed = set(), False
    for c in clients:
        st = status.get(c.name) or {}
        if st.get("error") or not st.get("t"):
            seen |= {k for k in live_s if k.startswith(c.name + ":")}      # acc loi -> chua ket luan
            continue
        for p in st.get("positions") or []:
            k = f"{c.name}:{p['symbol']}"
            seen.add(k)
            tpl = ap.get(p["symbol"])
            lab = TEMPLATES[tpl][0].replace("🧑🏻‍🤝‍🧑🏻", "") if tpl in TEMPLATES else src.get(p["symbol"], "")
            if float(p.get("ts") or 0) > 0:
                lab = (lab + " + " if lab else "") + "Trailing"
            if plans.get(f"trail:{k}"):
                lab = (lab + " + " if lab else "") + f"Trailing {plans[f'trail:{k}']['rate']:g}%"
            pl = plans.get(k) or {}
            sl_txt = _pct_txt(float(p.get("sl") or 0), p["avg"], p["side"])
            if pl.get("type") == "slwait" and pl.get("sl_pct") is not None:     # TP v2: SL loi dang cho
                sl_txt = f"{sl_txt or '—'} → {pct_lbl(pl['sl_pct'])}"
            v = {"src": lab, "tp": _pct_txt(float(p.get("tp") or 0), p["avg"], p["side"]), "sl": sl_txt}
            if pl.get("type") == "ptp":
                v["tp"] = "chốt dần " + "·".join(f"{x[0]:g}" for x in PTP_STEPS) + "%"
            if {kk: live_s.get(k, {}).get(kk) for kk in v} != v:
                live_s[k] = v; changed = True
            live_s[k]["t"] = now
    for k in [k for k in live_s if k not in seen]:
        h = hist.setdefault(k, [])
        h.append(dict(live_s.pop(k), end=now))
        del h[:-10]
        changed = True
    if changed:
        save_cfg()


def tpsl_of(acc, sym, t_close):
    """TP / SL acc dang chay luc dong (t_close, ms) -> dict hoac None."""
    k = f"{acc}:{sym}"
    for h in (cfg.get("tpsl_hist") or {}).get(k) or []:
        if h["end"] >= t_close - 60000 and h.get("t", h["end"]) >= t_close - 7 * 86400000:
            return h
    lv = (cfg.get("tpsl_live") or {}).get(k)
    return lv if lv and lv.get("t", 0) >= t_close - 60000 else None


_rz_tried = set()


def rz_tidy():
    """Coin da dong het -> xoa Realized cua coin do (lan mo moi tinh lai tu 0).
    Coin dang mo ma chua co so lieu Realized -> tinh lai 1 lan tu lich su Bybit (vd ban cu chua tach theo coin)."""
    by = cfg.setdefault("realized", {"pnl": 0.0, "fee": 0.0, "n": 0}).setdefault("by", {})
    open_syms = {p["symbol"] for c in clients for p in (status.get(c.name) or {}).get("positions") or []}
    if set(cfg.get("status_hide") or []) - open_syms:       # coin da dong -> lan mo lai luon hien
        cfg["status_hide"] = sorted(set(cfg["status_hide"]) & open_syms)
        save_cfg()
    gone = [k for k in by if k not in open_syms]
    for k in gone:
        by.pop(k)
    _rz_tried.intersection_update(open_syms)
    if gone:
        save_cfg()
    fresh = cfg.get("rz_new") or {}
    for sym in open_syms - set(by) - _rz_tried:
        if time.time() - fresh.get(sym, 0) < 2 * 86400:
            continue                           # position mo boi tool sau ban 1.37.3: Realized tu dong ghi, khong can tinh lai
        _rz_tried.add(sym)
        asyncio.create_task(rz_backfill(sym))


async def sym_events(sym):
    """Lenh mo (order history) + lenh dong (closed-pnl) cua 1 coin tren moi acc, 7 ngay gan nhat.
    -> (su kien xep theo thoi gian, luc position gan nhat bat dau = tong size cac acc tu 0 len; ms gio Bybit)"""
    async def one(c):
        ev = []
        r = await c.req("GET", "/v5/order/history", {"category": "linear", "symbol": sym, "limit": "50"})
        for o in ((r.get("result") or {}).get("list") or []):
            q = float(o.get("cumExecQty") or 0)
            if q > 0 and not o.get("reduceOnly") and not o.get("closeOnTrigger"):
                ev.append((int(o.get("updatedTime") or o.get("createdTime") or 0), q, None, c.name))
        r = await c.req("GET", "/v5/position/closed-pnl", {"category": "linear", "symbol": sym, "limit": "100"})
        if r.get("retCode") != 0:
            raise RuntimeError(r.get("retMsg"))
        for x in r["result"]["list"]:
            ev.append((int(x.get("updatedTime") or x.get("createdTime") or 0), -float(x.get("closedSize") or 0),
                       (float(x.get("closedPnl") or 0), float(x.get("openFee") or 0) + float(x.get("closeFee") or 0)),
                       c.name))
        return ev
    res = await asyncio.gather(*(one(c) for c in clients))      # ca acc da dong het coin nay
    ev = sorted(e for sub in res for e in sub)
    if not ev:
        return [], None
    big = max(abs(e[1]) for e in ev)
    tot, start = 0.0, ev[0][0]
    for t, dq, _, _ in ev:
        before, tot = tot, max(0.0, tot + dq)
        if before <= big * 1e-6 and tot > big * 1e-6:
            start = t                          # tong size cac acc tu 0 len -> bat dau position
    return ev, start


async def rz_backfill(sym):
    """Dung lai dong thoi gian lenh mo (order history) + lenh dong (closed-pnl) cua coin tren moi acc (7 ngay),
    tim luc position cua coin bat dau (tong size tu 0 len) -> cong PnL cac lan dong tu luc do."""
    try:
        ev, start = await sym_events(sym)
        if not ev:
            return
        closes = [e for e in ev if e[2] is not None and e[0] >= start]
        by = cfg.setdefault("realized", {"pnl": 0.0, "fee": 0.0, "n": 0}).setdefault("by", {})
        if closes and sym not in by:
            accs = []
            for e in closes:
                if e[3] not in accs:
                    accs.append(e[3])
            by[sym] = {"pnl": sum(e[2][0] for e in closes), "fee": sum(e[2][1] for e in closes),
                       "accs": sorted(accs), "est": False}
            save_cfg()
            log(f"Realized {coin_of(sym)}: tính lại từ lịch sử Bybit {by[sym]['pnl']:+.2f} USDT ({len(accs)} acc)")
            live_refresh_now()
    except Exception as e:
        _rz_tried.discard(sym)                 # thu lai lan sau
        log(f"Realized {coin_of(sym)}: không tính lại được ({type(e).__name__}: {str(e)[:80]})")


def has_pos():
    return any((status.get(c.name) or {}).get("positions") for c in clients)


def realized_lines(always=False):
    """3 dong Realized PnL cua dot position dang mo (hoac [] neu khong co gi de hien)."""
    rz = cfg.get("realized") or {}
    if not rz.get("n") or not (always or has_pos()):
        return []
    lab = "PnL (ước tính, chưa gồm phí)" if rz.get("est") else "PnL (đã gồm phí)"
    return ["Realized PnL", f"{lab} = {dot(rz['pnl'])} {rz['pnl']:+.2f} USDT",
            f"Total fee = {rz['fee']:.2f} USDT"]


def ack_ms(ack, t0):
    return f" · {int((max(ack) - t0) * 1000)}ms" if ack and t0 else ""


async def close_partial(pct, only=None, t0=None):
    """Dong pct% tat ca position (nut bam duoi tin /status). -> cau tom tat ngan"""
    busy["n"] += 1
    ack = []
    try:
        res = await asyncio.gather(*(close_one(c, pct, only=only, ack=ack) for c in clients))
    finally:
        busy["n"] -= 1
    rows = [x for sub in res for x in sub]
    if not rows:
        return "Không có position nào đang mở"
    add_realized(rows)
    done = [x for x in rows if x["ok"]]
    for x in rows:
        if x["ok"]:
            fee = f"{x['fee']:.2f}" if x.get("fee") is not None else "—"
            log(f"✂️ {x['acc']}: đóng {pct}% {x['symbol']} (~{x['usd']:.2f} USDT) | phí {fee} | {x['pnl']:+.2f} USDT")
        else:
            log(f"❌ {x['acc']}: đóng {pct}% {x['symbol']} lỗi: {x['err']}")
    errs = [x for x in rows if not x["ok"]]
    msg = f"Đã đóng {pct}%{' ' + coin_of(only) if only else ''} trên {len(done)}/{len(rows)} acc{ack_ms(ack, t0)}"
    log("✂️ " + msg)
    if errs:
        msg += f". Lỗi: {errs[0]['acc']} — {errs[0]['err']}"
    return msg


async def close_all(only=None, t0=None):
    """-> (ban chu, blocks cua rich message). only = 1 coin (nut Close Order 100%); None = tat ca."""
    busy["n"] += 1
    ack = []
    try:
        res = await asyncio.gather(*(close_one(c, only=only, ack=ack) for c in clients))
    finally:
        busy["n"] -= 1
    rows = [x for sub in res for x in sub]
    prev_n = (cfg.get("realized") or {}).get("n", 0)
    add_realized(rows)
    done = [x for x in rows if x.get("ok")]
    title = f"🛑 Đã đóng {len(done)}/{len(rows)} position{ack_ms(ack, t0)}" if rows else None
    return close_report(rows, prev_n, title=title)


def close_report(rows, prev_n=0, title=None, remain=None):
    """remain = {acc: USDT con lai} khi chi dong mot phan -> moi dong ghi 'Đóng X · còn Y'."""
    """rows tu close_one -> (ban chu, blocks) bang ket qua dong lenh."""
    if not rows:
        log("Không có position nào đang mở")
        return ("🛑 Không có position nào đang mở",
                [r_head("🛑 Market close"), r_par("Không có position nào đang mở.")])
    done = [x for x in rows if x["ok"]]
    tot = sum(x["pnl"] for x in done)
    fees = [x["fee"] for x in done if x["fee"] is not None]
    est = any(x["est"] for x in done)
    title = title or f"🛑 Đã đóng {len(done)}/{len(rows)} position"
    T = [title]
    R, errs = [], []
    for x in rows:
        if not x["ok"]:
            T.append(f"❌ {x['acc']}: {x['symbol']} lỗi: {x['err']}")
            errs.append(f"❌ {x['acc']} {x['symbol']}: {x['err']}")
            log(T[-1])
            continue
        px = f"{num(x['entry'])} → {num(x['exit'])}" if x["exit"] else f"entry {num(x['entry'])}"
        fee = f"{x['fee']:.2f}" if x["fee"] is not None else "—"
        tag = " (ước tính)" if x["est"] else ""
        T.append(f"{x['acc']} · {side_vn(x['side'])} {x['symbol']} x{x['lev']}\n"
                 f"   Size {x['usd']:.2f} USDT | {px}\n"
                 f"   Phí {fee} USDT | {dot(x['pnl'])} {x['pct']:+.2f}% | {x['pnl']:+.2f} USDT{tag}")
        R.append([[B(x["acc"]), f"\n{dot(x['pnl'])}\u00a0{x['pct']:+.2f}%"],
                  [B(f"{side_vn(x['side'])} {coin_of(x['symbol'])}"),
                   (f" x{x['lev']}\nĐóng {x['usd']:.0f} · còn {remain.get(x['acc'], 0):.0f}\n{px}" if remain is not None
                    else f" x{x['lev']}\nSize {x['usd']:.0f}\n{px}")],
                  B(f"{x['pnl']:+.2f}{'*' if x['est'] else ''}")])
        log(f"✅ {x['acc']}: đóng {x['symbol']} | phí {fee} | {x['pct']:+.2f}% | {x['pnl']:+.2f} USDT{tag}")
    blocks = [r_head(title)]
    if done:
        ft = f"{sum(fees):.2f}" if fees else "—"
        note = ("* PnL ước tính theo giá lúc đóng, chưa trừ phí (Bybit chưa trả số liệu)" if est
                else "PnL đã gồm phí · USDT")
        T.append(f"Tổng phí {ft} USDT | Tổng PnL {dot(tot)} {tot:+.2f} USDT\n({note})")
        R.append([B("Tổng"), "", B(f"{dot(tot)}\u00a0{tot:+.2f}")])
        R.append([B("Fee"), "", B(ft)])
        blocks.append(r_table(["Acc", "Position", "PnL"], R, [None, None, "right"]))
        blocks.append(r_foot(note))
    for e in errs:
        blocks.append(r_par(e))
    by = (cfg.get("realized") or {}).get("by") or {}
    RZ = []
    for sym in sorted({x["symbol"] for x in done}):
        b = by.get(sym)
        now = sum(x["pnl"] for x in done if x["symbol"] == sym)
        if b and abs(b["pnl"] - now) > 0.005:          # truoc do coin nay da dong 1 phan -> bao tong ca position
            RZ.append([B(coin_of(sym)), f"{len(b['accs'])} acc · phí {b['fee']:.2f}", B(f"{dot(b['pnl'])}\u00a0{b['pnl']:+.2f}")])
            T.append(f"Cả position {coin_of(sym)} (gồm các lần đóng trước): {b['pnl']:+.2f} USDT | phí {b['fee']:.2f}")
    if RZ:
        blocks.append(r_table(["Cả position", "", "Realized"], RZ, [None, None, "right"]))
    return "\n".join(T), blocks


def status_text():
    lines = [f"Bot: {'🟢 ĐANG CHẠY' if cfg['running'] else '🔴 ĐANG DỪNG'}"]
    for sym, b in ((cfg.get("realized") or {}).get("by") or {}).items():
        lines.append(f"Realized {coin_of(sym)} ({len(b['accs'])} acc đã đóng): {dot(b['pnl'])} {b['pnl']:+.2f} USDT")
    tot = 0.0
    for c in clients:
        st = status.get(c.name) or {}
        bal = f" | Avai {st['balance']:.2f} USDT" if st.get("balance") is not None else ""
        if st.get("error"):
            lines.append(f"{c.name}: ⚠️ {st['error']}")
        elif not st.get("positions"):
            lines.append(f"{c.name}: No Position{bal}")
        else:
            for p in st["positions"]:
                tot += p["pnl"]
                lines.append(f"{c.name}: {side_vn(p['side'])} {p['symbol']} x{p['lev']}\n"
                             f"   Size {float(p['size']) * p['avg']:.2f} USDT | entry {num(p['avg'])} | phí {p.get('fee', 0):.2f}\n"
                             f"   {dot(p['pnl'])} {p['pct']:+.2f}% | {p['pnl']:+.2f} USDT")
    if any((status.get(c.name) or {}).get("positions") for c in clients):
        lines.append(f"Tổng uPnL: {dot(tot)} {tot:+.2f} USDT")
        fee = sum((p.get("fee", 0) or 0) for c in clients for p in (status.get(c.name) or {}).get("positions") or [])
        lines.append(f"Fee: {fee:.2f} USDT")
    return "\n".join(lines)


def status_blocks(title=None, stamp=None, photos=None):
    """photos = {coin: "attach://..."} -> anh Health Bar / nen 1m cua coin nam ngay tren bang cua coin do."""
    run = cfg["running"]
    blocks = [r_head(f"{title} — {'🟢 ĐANG CHẠY' if run else '🔴 ĐANG DỪNG'}")] if title else []
    G = status_groups()
    order = sorted(G, key=lambda k: -G[k]["val"])
    hide = set(cfg.get("status_hide") or []) & {k[0] for k in G}
    if len({k[0] for k in G}) >= 2 and not title:          # nhieu coin: o check chon coin nao hien bang
        if botst.get("rich_buttons") is not False:
            row = []
            for sym in dict.fromkeys(k[0] for k in order):
                row += [{"type": "button", "button": coin_check(sym, sym not in hide)}, " "]
            blocks.append(r_par(row[:-1]))
        if all(k[0] in hide for k in order):
            blocks.append(r_par(f"👆 Đã ẩn cả {len(order)} position — bấm tên coin để hiện."))
    else:
        hide = set()
    if not title and not run:
        blocks.append(r_par("🔴 Bot đang dừng (/start để chạy lại)"))
    det = live.get("detail") or set()
    tgs = {t["symbol"]: t for t in chart_targets()} if G else {}
    for key in order:
        sym, sd = key
        g = G[key]
        if sym in hide:
            continue
        if live_view() in ("hb2", "hb3"):                  # Health Bar bang chu, khong can anh
            blocks.append(r_par(hb_parts(g, tgs.get(sym), sd, live_view())))
        elif photos and photos.get(sym):
            blocks.append({"type": "photo", "photo": {"type": "photo", "media": photos[sym]}})
        blocks.append(r_par(plan_note(sym)))               # template dang chay cua coin nay
        tn = trail_note(sym)
        if tn:
            blocks.append(r_par(tn))
        levs = sorted({float(x) for x in g["lev"]})
        lv = f"x{levs[0]:g}" if len(levs) == 1 else f"x{levs[0]:g}–{levs[-1]:g}"
        pct = g["pnl"] / g["val"] * 100 if g["val"] else 0.0
        first = acc_cell(len(g["accs"]), sym) if botst.get("rich_buttons") is not False else B(f"{len(g['accs'])} acc")
        S = [[[first, f"\n{dot(g['pnl'])}\u00a0{pct:+.2f}%"],
              [B(f"{side_vn(sd)} {coin_of(sym)}"), f" {lv}\nSize {g['val']:.0f}\nEntry {num(g['val'] / g['qty'])}"],
              B(f"{dot(g['pnl'])}\u00a0{g['pnl']:+.2f}")],
             [B("Fee"), "", B(f"{g['fee']:.2f}")]]
        rb = ((cfg.get("realized") or {}).get("by") or {}).get(sym)
        if rb:                                             # phan da dong (TP / SL / dong tay) cua coin nay
            S.insert(1, [B("Realized"), f"{len(rb['accs'])} acc đã đóng" + (" (ước tính)" if rb.get("est") else "\n(đã gồm phí)"),
                         B(f"{dot(rb['pnl'])}\u00a0{rb['pnl']:+.2f}")])
        blocks.append(r_table(STATUS_HEAD, S, STATUS_ALIGN))
        if sym in det:
            R = []
            for c in clients:
                for p in (status.get(c.name) or {}).get("positions") or []:
                    if p["symbol"] == sym:
                        R.append([[B(c.name), f"\n{dot(p['pnl'])}\u00a0{p['pct']:+.2f}%"],
                                  [B(f"{side_vn(p['side'])} {coin_of(p['symbol'])}"),
                                   f" x{p['lev']}\nSize {float(p['size']) * p['avg']:.0f}\nEntry {num(p['avg'])}"],
                                  B(f"{p['pnl']:+.2f}")])
            if R:
                blocks.append(r_table(STATUS_HEAD, R, STATUS_ALIGN))
    # acc khong co position / dang loi
    idle = []
    for c in clients:
        st = status.get(c.name) or {}
        if st.get("error"):
            idle.append([B(c.name), f"⚠️ {st['error']}", ""])
        elif not st.get("positions") and not G:
            bal = f"No Position\nAvai {st['balance']:.2f} USDT" if st.get("balance") is not None else "No Position"
            idle.append([B(c.name), bal, ""])
    if idle:
        blocks.append(r_table(STATUS_HEAD, idle, STATUS_ALIGN))
    elif not G and not clients:
        blocks.append(r_par("Chưa cài sub account nào."))
    if stamp:
        blocks.append(r_foot(stamp))
    return blocks


def coin_check(sym, on):
    return {"text": f"{'✅' if on else '⬜'} {coin_of(sym)}", "callback_data": f"vs:{sym}"}


def acc_button(n, sym):
    on = sym in (live.get("detail") or set())
    return {"text": ("▾ " if on else "▸ ") + (f"{n} acc" if botst.get("rich_buttons") is not False else f"{n} acc {coin_of(sym)}"),
            "callback_data": f"dt:{sym}"}


TAKER_FEE = 0.00055        # phi dong lenh market (taker) cua Bybit, de uoc tinh lai/lo du kien


def chip(text, good):
    """So co mau: vien nut xanh (lai) / do (lo) nam trong dong chu. Telegram khong nhan -> chu kem cham mau."""
    if botst.get("rich_buttons") is False:
        return f"{'🟢' if good else '🔴'} {text}"
    b = {"text": text, "callback_data": "noop"}
    if botst.get("chip_style") is not False:
        b["style"] = "success" if good else "danger"
    return {"type": "button", "button": b}


def hb_bar(frac, good, style):
    """v2: 10 o emoji mau. v3: 20 o unicode manh (khong xuong dong tren dien thoai)."""
    if style == "hb3":
        # Chu monospace (code) + khoi █ ░: moi o rong bang nhau tren moi dien thoai.
        # (▰ ▱ khong co trong font he thong -> iPhone muon font khac, o TP va SL lech kich thuoc)
        n = int(round(frac * 20))
        return [K(f"[{'█' * n}{'░' * (20 - n)}]"), f" {frac * 100:.0f}%"]
    n = int(round(frac * 10))
    return f"{('🟩' if good else '🟥') * n}{'⬜' * (10 - n)} {frac * 100:.0f}%"


def hb_parts(g, tg, sd, style="hb2"):
    """Health Bar bang chu: 2 thanh mau 'Toi TP' / 'Toi SL' + lai/lo du kien (tong cac acc, da tru phi)."""
    qty, entry = g["qty"], g["val"] / g["qty"]
    price = cur_price(tg) if tg else entry
    d = 1 if sd == "Buy" else -1
    pct = (price / entry - 1) * 100 * d if entry else 0.0
    up = g["pnl"]
    clamp = lambda x: min(1.0, max(0.0, x))
    parts = [f"{dot(up)} {coin_of(tg['symbol'] if tg else '')} {side_vn(sd)} · {num(price)} · {pct:+.2f}% · Entry {num(entry)}"]
    for icon, lab, key, full in (("🏁", "TP", "tp", "🟩"), ("💀", "SL", "sl", "🟥")):
        lv = (tg or {}).get(key)
        parts.append("\n")
        if not lv:
            parts += [f"{icon} {lab} chưa đặt"]
            continue
        exp = qty * (lv - entry) * d - g["fee"] - qty * lv * TAKER_FEE
        each = [(float(p["size"]), p["avg"], float(p.get(key) or 0), p.get("fee", 0) or 0)
                for _, p in acc_positions(tg["symbol"]) if p["side"] == sd]
        rng = ""
        if each and all(x[2] > 0 for x in each):           # moi acc 1 muc rieng (vd TP v2) -> cong tung acc
            exp = sum(q * (l - e) * d - f - q * l * TAKER_FEE for q, e, l, f in each)
            lo, hi = min(x[2] for x in each), max(x[2] for x in each)
            if num(lo) != num(hi):
                pc = lambda v: f"{(v / entry - 1) * 100:+.2f}".rstrip("0").rstrip(".")
                a, b = (lo, hi) if d > 0 else (hi, lo)
                rng = f"{icon} {lab} {num(a)}–{num(b)} ({pc(a)}…{pc(b)}%) "
        span = (lv - entry) * d if key == "tp" else (entry - lv) * d
        moved = (price - entry) * d if key == "tp" else (entry - price) * d
        frac = clamp(moved / span) if span > 0 else 0.0
        n = int(round(frac * 10))
        mv = (lv / entry - 1) * 100 if entry else 0.0       # TP / SL cach entry bao nhieu % (theo gia)
        parts += [rng or (f"{icon} {lab} {num(lv)} ({mv + 0:+.2f}%) " if round(mv, 2) else f"{icon} {lab} {num(lv)} (= entry) "), chip(f"{exp:+.2f}", exp >= 0),
                  "\n"] + (lambda b: b if isinstance(b, list) else [b])(hb_bar(frac, key == "tp", style))
    return parts


def acc_cell(n, sym):
    """Chu "5 acc" trong o bang la 1 nut bam (rich text kieu button) -> mo / dong bang tung acc cua coin do."""
    return {"type": "button", "button": acc_button(n, sym)}


def status_groups():
    """Gom position cua moi acc theo (coin, chieu) -> tong size, entry trung binh, tong PnL."""
    G = {}
    for c in clients:
        for p in (status.get(c.name) or {}).get("positions") or []:
            q = float(p["size"])
            g = G.setdefault((p["symbol"], p["side"]), {"qty": 0.0, "val": 0.0, "pnl": 0.0, "fee": 0.0, "lev": [], "accs": set()})
            g["qty"] += q; g["val"] += q * p["avg"]; g["pnl"] += p["pnl"]; g["fee"] += p.get("fee") or 0
            g["lev"].append(p.get("lev") or 1); g["accs"].add(c.name)
    return G


close_events = []         # (acc, coin, chieu, luc) khi position giam / mat ma khong phai tool dong


async def refresh_one(c):
    """Lay lai so du + position cua 1 acc vao bang status."""
    try:
        bal, pos = await asyncio.gather(c.balance(), c.positions())
        prev = status.get(c.name) or {}
        if prev.get("t") and not prev.get("error") and time.time() - prev["t"] < 60:
            now_q = {(p["symbol"], p["side"]): float(p["size"]) for p in pos}
            for p in prev.get("positions") or []:
                if now_q.get((p["symbol"], p["side"]), 0.0) < float(p["size"]) * 0.999:
                    close_events.append({"c": c, "sym": p["symbol"], "side": p["side"], "t": time.time()})
        status[c.name] = {"balance": bal, "positions": pos, "error": "", "t": time.time(),
                          "equity": getattr(c, "equity", None)}
        for p in pos:
            try:
                lev_know(c.name, p["symbol"], p["lev"])
            except Exception:
                pass
    except Exception as e:
        prev = status.get(c.name) or {}
        status[c.name] = {"balance": prev.get("balance"), "positions": prev.get("positions", []),
                          "error": str(e)[:120]}


async def status_loop():
    one = refresh_one
    t_sync = t_ins = time.time()
    while True:
        t_loop = time.time()
        try:
            if clients:
                await asyncio.gather(*(one(c) for c in clients))
            if clients and not busy["n"] and (cfg.get("realized") or {}).get("n") and not has_pos() \
                    and all((status.get(c.name) or {}).get("t", 0) > time.time() - 10 and
                            not (status.get(c.name) or {}).get("error") for c in clients):
                cfg["realized"] = {"pnl": 0.0, "fee": 0.0, "n": 0}   # dot position da dong het
                save_cfg()
            if clients and not busy["n"] and all((status.get(c.name) or {}).get("t", 0) > time.time() - 10 and
                                                 not (status.get(c.name) or {}).get("error") for c in clients):
                rz_tidy()
            if clients:
                tpsl_snap()
            record_balance()
            if time.time() - t_sync > 60:     # ~1 phut: dong ho may co the bi Windows chinh lai bat cu luc nao
                t_sync = time.time()
                await sync_time()
            if time.time() - t_ins > (600 if instruments else 15):     # ~10 phut (chua tai duoc lan nao: thu lai sau 15s)
                t_ins = time.time()
                await load_instruments()
        except Exception as e:
            log(f"status loop: {e}")
        await asyncio.sleep(3 if status_every() == 3 else max(0.2, 1 - (time.time() - t_loop)))


# ----------------------------------------------------------------------------
# Telegram: nghe kenh — KHONG dang nhap tai khoan
#   1) Kenh cong khai (@username): doc trang xem truoc t.me/s/<username>
#   2) Bot cua ban la admin kenh: nhan channel_post qua Bot API (xem bot_loop)
# ----------------------------------------------------------------------------
listen = {"mode": "none", "ok": False, "err": "", "last": 0}
POLL_INTERVAL = 1.0


def chan_norm():
    """Channel ID nguoi dung nhap -> (id so dang -100..., username)."""
    s = str(cfg.get("channel_id") or "").strip()
    s = re.sub(r"^(https?://)?t\.me/(s/)?", "", s).lstrip("@").strip("/")
    if re.fullmatch(r"-?\d+", s):
        return (int(s) if s.startswith("-") else int("-100" + s)), None
    return None, (s.lower() or None)


async def handle_channel_text(msg_id, text, age, source, t0):
    if not parse_command(text):
        return
    if msg_id in seen_msgs:
        return
    seen_msgs.append(msg_id)
    if age > SIGNAL_MAX_AGE:
        log(f"Bỏ qua lệnh cũ ({age:.0f}s): {text.strip()}")
        return
    if not cfg["running"]:
        log(f"Bot đang DỪNG — bỏ qua lệnh: {text.strip()}")
        return
    await execute_signal(text, source, t0)


def parse_preview(page):
    """HTML cua t.me/s/<kenh> -> [(msg_id, text, timestamp)] tang dan theo id."""
    out = []
    for chunk in page.split('data-post="')[1:]:
        m = re.match(r'[^"/]+/(\d+)"', chunk)
        if not m:
            continue
        t = re.search(r'js-message_text"[^>]*>(.*?)</div>', chunk, re.S)
        text = ""
        if t:
            text = re.sub(r"<br\s*/?>", "\n", t.group(1))
            text = htmllib.unescape(re.sub(r"<[^>]+>", "", text))
        ts = time.time()
        d = re.findall(r'<time datetime="([^"]+)"', chunk)
        if d:
            try:
                ts = datetime.fromisoformat(d[-1]).timestamp()
            except Exception:
                pass
        out.append((int(m.group(1)), text, ts))
    return sorted(out)


async def web_listen_loop():
    cur, last_id = None, None
    while True:
        await asyncio.sleep(POLL_INTERVAL)
        num, uname = chan_norm()
        if not uname:
            listen.update(mode="bot" if num else "none", ok=False, err="")
            cur = None
            continue
        if uname != cur:
            cur, last_id = uname, None
        listen["mode"] = "web"
        try:
            t0 = time.time()
            async with http.get(f"https://t.me/s/{uname}",
                                headers={"User-Agent": "Mozilla/5.0", "Cache-Control": "no-cache"},
                                timeout=aiohttp.ClientTimeout(total=6)) as r:
                page = await r.text()
            posts = parse_preview(page)
            if not posts:
                listen.update(ok=False, err="không đọc được kênh (kênh riêng tư, sai tên, hoặc tắt xem trước)")
                continue
            listen.update(ok=True, err="", last=time.time())
            if last_id is None:            # lan dau: chi ghi moc, khong vao lenh cu
                last_id = posts[-1][0]
                log(f"Đang nghe kênh công khai @{uname} (tin mới nhất #{last_id})")
                continue
            for mid, text, ts in posts:
                if mid > last_id:
                    last_id = mid
                    await handle_channel_text(mid, text, time.time() - ts, "kênh", t0)
        except Exception as e:
            listen.update(ok=False, err=str(e)[:100])


# ----------------------------------------------------------------------------
# Telegram: bot dieu khien (Bot API)
# ----------------------------------------------------------------------------
def allin_setting():
    """cfg['allin_lev'] -> None (chua dat) | ("max",) | ("lev", so)."""
    v = str(cfg.get("allin_lev") or "").strip().lower()
    if v == "max":
        return ("max",)
    try:
        f = float(v)
        return ("lev", f) if 1 <= f <= 200 else None
    except ValueError:
        return None


async def margin_mode_note():
    """/lev max: Cross Margin thi don bay max khong lam gia thanh ly gan hon; Isolated thi co -> canh bao."""
    async def one(c):
        try:
            r = await c.req("GET", "/v5/account/info")
            return c.name, str((r.get("result") or {}).get("marginMode") or "?")
        except Exception:
            return c.name, "?"
    res = await asyncio.gather(*(one(c) for c in clients))
    iso = [n for n, m in res if m == "ISOLATED_MARGIN"]
    unk = [n for n, m in res if m == "?"]
    if iso:
        return (f"⚠️ {', '.join(iso)} đang ở Isolated Margin: đòn bẩy max làm giá thanh lý GẦN hơn nhiều. "
                "Nên chuyển các acc này sang Cross Margin trên Bybit, hoặc dùng /lev auto.")
    if unk:
        return f"Chưa kiểm tra được chế độ ký quỹ của {', '.join(unk)} — xem trên Bybit: phải là Cross Margin thì đòn bẩy max mới không làm giá thanh lý gần hơn."
    return ("✅ Cả " + str(len(res)) + " acc đang ở Cross Margin: đòn bẩy max không làm giá thanh lý gần hơn (thanh lý tính theo size và số dư cả tài khoản), "
            "chỉ giúp lệnh đi thẳng 1 lượt, không phải đổi đòn bẩy.")


def lev_label():
    a = allin_setting()
    return "auto (tự chọn theo size)" if not a else ("max của coin" if a[0] == "max" else f"x{a[1]:g}")


def parse_allin(text):
    """/buyall | /sellall DAY DU va chi co 1 cach hieu -> {coin, tp, sl}; con lai None (xem parse_order)."""
    p = parse_order(text)
    if not p or not p["allin"] or p["err"] is not None or p["missing"]:
        return None
    return {"coin": p["coin"], "tp": p["tp"], "sl": p["sl"]}


HELP_ITEMS = [
    ("/start", "Chạy bot — bắt đầu nghe lệnh từ kênh"),
    ("/stop", "Dừng bot — position đang mở giữ nguyên"),
    ("/status", "Xem position, phí và PnL từng acc — tin tự cập nhật liên tục, kèm chart nến 1m khi có position"),
    ("/per", "Performance của các acc: 1 day / This week / This Month, và Position History"),
    ("/resetper", "Reset /per: tính lại PnL và vẽ lại biểu đồ balance từ bây giờ (vd sang tháng mới). Có hỏi xác nhận, không xoá dữ liệu cũ, quay lại được"),
    ("/rename cũ mới", "Đổi tên 1 acc ở mọi nơi trong bot (/keys, /status, /per, Position History, Order Template…). Vd: /rename Acc1 sub1. Có hỏi xác nhận, API key giữ nguyên"),
    ("/buy #coin size tp sl", "Mở Long ngay trên tất cả acc. size = USDT, tp/sl = % so với entry. Vd: /buy #eth 1000 10 2. Coin tên toàn số phải có #: /buy #4 1000 10 2"),
    ("/sell #coin size tp sl", "Mở Short ngay trên tất cả acc (ngược với /buy). TP khi giá giảm tp%, SL khi giá tăng sl%. Vd: /sell #eth 1000 10 2"),
    ("/buyall #coin tp sl", "Mở Long toàn bộ vốn mỗi acc với đòn bẩy max của coin — size lớn nhất có thể. Vd: /buyall #evaa 10 2"),
    ("/sellall #coin tp sl", "Mở Short toàn bộ vốn mỗi acc với đòn bẩy max của coin (ngược với /buyall). Vd: /sellall #evaa 10 2"),
    ("/lev auto", "Tool tự chọn đòn bẩy thấp nhất vừa đủ để vào đúng size (khuyên dùng)"),
    ("/lev N", "Đặt đòn bẩy cố định cho /buy, /sell và lệnh kênh. Vd: /lev 10 — hoặc /lev max = max của coin"),
    ("/close", "Market close toàn bộ position, báo phí và PnL. /close #btc = chỉ đóng BTC"),
    ("/buyb #coin size tp sl", "Như /buy nhưng chạy ở CẢ 2 bot BabyBB (Bybit) và BBB (Binance) cùng lúc. Vd: /buyb #btc 500 5 1"),
    ("/sellb #coin size tp sl", "Như /sell nhưng chạy ở cả 2 bot. Vd: /sellb #eth 1000 10 2"),
    ("/closeb", "Như /close nhưng đóng ở cả 2 bot. /closeb #btc = chỉ đóng BTC ở cả 2 bot"),
    ("/update", "Cập nhật tool lên bản mới nhất và gửi change log"),
    ("/setting", "Cài đặt: kiểu hiển thị /status (1m 📊 / Bar v1 / v2 / v3) và nhịp tự cập nhật /status"),
    ("/help", "Hiện danh sách lệnh này"),
]
CFG_HELP = [
    ("/keys", "Xem các acc đang cài (API key được che) và môi trường đang dùng"),
    ("/addkey Tên apikey=apisecret", "Thêm acc, hoặc thay key của acc trùng tên. Bỏ tên thì tự đặt Acc1, Acc2… Tin chứa key bị xoá ngay sau khi lưu"),
    ("/delkey Tên", "Xoá 1 acc khỏi tool (không đụng gì tới Bybit)"),
    ("/env mainnet | demo | testnet", "Đổi môi trường Bybit. Chỉ đổi được khi không còn position và bot đang dừng"),
    ("/channel @kenh | -100… | off", "Đổi kênh nghe lệnh"),
    ("/mode follow | custom", "follow = theo đúng size/TP/SL của kênh · custom = dùng /custom"),
    ("/unit N", "Size 1 trong lệnh kênh = N USDT"),
    ("/custom size tp sl", "Size (USDT), TP %, SL % cho chế độ custom"),
]
if SERVER:
    HELP_ITEMS[-1:-1] = CFG_HELP
CFG_CMDS = tuple(c.split()[0] for c, _ in CFG_HELP)


def mask_key(k):
    k = str(k or "")
    return (k[:4] + "…" + k[-3:]) if len(k) > 8 else "***"


def keys_text():
    L = [f"🔑 Acc đang cài ({len(cfg['accounts'])}) — môi trường: {cfg['env']}"]
    for a in cfg["accounts"]:
        st = status.get(a.get("name")) or {}
        L.append(f"• {a.get('name')}: {mask_key(a.get('key'))}" + (f" — ⚠️ {str(st['error'])[:60]}" if st.get("error") else ""))
    if not cfg["accounts"]:
        L.append("Chưa có acc nào. Thêm: /addkey Acc1 apikey=apisecret")
    ch = str(cfg.get("channel_id") or "").strip()
    L.append(f"Kênh nghe lệnh: {ch or 'chưa đặt'} · chế độ {cfg['mode']} · unit {num(cfg['size_unit'])} USDT")
    return "\n".join(L)


def key_problem(info):
    """Thong tin key tu Bybit (/v5/user/query-api) -> ly do key khong vao lenh duoc, hoac "" neu on / khong ro."""
    if not info:
        return ""
    if str(info.get("readOnly")) == "1":
        return "API key này đang là Read-Only (chỉ đọc) nên không vào lệnh được. Tạo lại key và chọn Read-Write, quyền Contract → Orders + Positions."
    ct = (info.get("permissions") or {}).get("ContractTrade") or []
    miss = [x for x in ("Order", "Position") if x not in ct]
    if miss:
        return f"API key này thiếu quyền Contract → {' + '.join(m + 's' for m in miss)}. Bật quyền đó (Read-Write) rồi thêm lại."
    return ""


async def reload_env():
    rebuild_clients()
    instruments.clear()
    try:
        await sync_time(True)
        await load_instruments()
    except Exception as e:
        log(f"Tải danh sách hợp đồng lỗi: {e}")


async def cfg_command(cmd, args, chat, umid):
    """Cai dat qua Telegram (thay cho giao dien web khi chay tren server). -> cau tra loi."""
    if cmd == "/keys":
        return keys_text()
    if cmd == "/addkey":
        await tg_delete(chat, [umid])            # tin chua API secret: xoa ngay, du lenh dung hay sai
        pair = next((a for a in args if "=" in a), "")
        names = [a for a in args if "=" not in a]
        key, _, secret = pair.partition("=")
        key, secret = key.strip(), secret.strip()
        if not (re.fullmatch(r"[A-Za-z0-9]{10,}", key) and re.fullmatch(r"[A-Za-z0-9]{20,}", secret)) or len(names) > 1:
            return "⚠️ Chưa lưu gì. Cú pháp: /addkey Acc1 apikey=apisecret (tên acc bỏ được). Tin của bạn đã được xoá."
        used = {a.get("name") for a in cfg["accounts"]}
        name = names[0] if names else next(f"Acc{i}" for i in itertools.count(1) if f"Acc{i}" not in used)
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,16}", name):
            return "⚠️ Chưa lưu gì. Tên acc chỉ gồm chữ, số, _ hoặc - (tối đa 16 ký tự). Tin của bạn đã được xoá."
        if any(a.get("key") == key and a.get("name") != name for a in cfg["accounts"]):
            return "⚠️ Chưa lưu gì. API key này đã được cài cho acc khác. Tin của bạn đã được xoá."
        test = Bybit(name, key, secret, ENVS.get(cfg["env"], ENVS["mainnet"]))
        try:
            r = await test.req("GET", "/v5/account/wallet-balance", {"accountType": "UNIFIED"})
        except Exception as e:
            r = {"retCode": -1, "retMsg": f"{type(e).__name__}: {e}"}
        if r.get("retCode") != 0:
            return (f"⚠️ Chưa lưu gì. Bybit ({cfg['env']}) từ chối key này: {hide_secrets(str(r.get('retMsg'))[:120]).replace(key, '***').replace(secret, '***')}\n"
                    "Kiểm tra: key đúng môi trường, đã thêm IP của server vào key, quyền Contract Orders + Positions. Tin của bạn đã được xoá.")
        warn = ""
        try:                                       # quyen cua key: chi doc / thieu quyen vao lenh -> khong luu
            info = (await test.req("GET", "/v5/user/query-api")).get("result") or {}
        except Exception:
            info = {}
        why = key_problem(info)
        if why:
            return f"⚠️ Chưa lưu gì. {why} Tin của bạn đã được xoá."
        if (info.get("permissions") or {}).get("Wallet"):
            warn = "\n⚠️ Key này có quyền Wallet (chuyển / rút tiền). Tool không cần quyền đó — nên tạo key chỉ có Contract Orders + Positions."
        new = {"name": name, "key": key, "secret": secret}
        old = next((i for i, a in enumerate(cfg["accounts"]) if a.get("name") == name), None)
        if old is None:
            cfg["accounts"].append(new)
        else:
            cfg["accounts"][old] = new
        save_cfg()
        rebuild_clients()
        log(f"🔑 {'Thay key' if old is not None else 'Thêm acc'} {name} (từ Telegram)")
        return f"✅ {'Đã thay key của' if old is not None else 'Đã thêm'} {name} ({mask_key(key)}) — Bybit {cfg['env']} đã nhận key. Tin chứa key đã được xoá.{warn}\n\n" + keys_text()
    if cmd == "/delkey":
        if len(args) != 1 or not any(a.get("name") == args[0] for a in cfg["accounts"]):
            return "⚠️ Chưa xoá gì. Cú pháp: /delkey Tên — tên đúng như trong /keys."
        if any(p for p in (status.get(args[0]) or {}).get("positions") or []):
            return f"⚠️ Chưa xoá gì. {args[0]} đang có position — đóng position trước rồi xoá."
        cfg["accounts"] = [a for a in cfg["accounts"] if a.get("name") != args[0]]
        save_cfg()
        rebuild_clients()
        log(f"🔑 Xoá acc {args[0]} (từ Telegram)")
        return f"✅ Đã xoá {args[0]} khỏi tool.\n\n" + keys_text()
    if cmd == "/env":
        v = args[0].lower() if len(args) == 1 else ""
        if v not in ENVS:
            return f"Môi trường đang dùng: {cfg['env']}. Đổi: /env mainnet | demo | testnet"
        if v == cfg["env"]:
            return f"Đang ở môi trường {v} rồi."
        if cfg["running"] or has_pos() or busy["n"]:
            return "⚠️ Chưa đổi. Chỉ đổi môi trường khi bot đang dừng (/stop) và không còn position nào."
        cfg["env"] = v
        save_cfg()
        await reload_env()
        log(f"🌐 Đổi môi trường sang {v} (từ Telegram)")
        return (f"✅ Đã đổi sang {v} ({len(instruments)} hợp đồng). API key của môi trường cũ không dùng được ở đây — "
                "thay bằng /addkey nếu /keys báo lỗi.")
    if cmd == "/channel":
        if len(args) != 1:
            return f"Kênh đang nghe: {cfg.get('channel_id') or 'chưa đặt'}. Đổi: /channel @tenkenh | -100… | off"
        v = "" if args[0].lower() == "off" else args[0]
        if v and not re.fullmatch(r"(@?[A-Za-z][A-Za-z0-9_]{3,}|-100\d{5,}|(https?://)?t\.me/(s/)?[A-Za-z0-9_]+/?)", v):
            return "⚠️ Chưa đổi. Kênh phải là @tenkenh, link t.me/tenkenh hoặc ID dạng -100…"
        cfg["channel_id"] = v
        save_cfg()
        log(f"📡 Đổi kênh nghe lệnh: {v or '(tắt)'} (từ Telegram)")
        return f"✅ Kênh nghe lệnh: {v or 'đã tắt'}"
    if cmd == "/mode":
        v = args[0].lower() if len(args) == 1 else ""
        if v not in ("follow", "custom"):
            return f"Chế độ đang dùng: {cfg['mode']}. Đổi: /mode follow | custom"
        cfg["mode"] = v
        save_cfg()
        return f"✅ Chế độ: {v}" + (f" — size {num(cfg['custom_size'])} USDT, TP {num(cfg['custom_tp'])}%, SL {num(cfg['custom_sl'])}%" if v == "custom" else "")
    try:
        vals = [float(a.replace(",", ".")) for a in args]
    except ValueError:
        vals = []
    if cmd == "/unit":
        if len(vals) != 1 or vals[0] <= 0:
            return f"Size 1 trong lệnh kênh = {num(cfg['size_unit'])} USDT. Đổi: /unit 1000"
        cfg["size_unit"] = vals[0]
        save_cfg()
        return f"✅ Size 1 trong lệnh kênh = {num(vals[0])} USDT"
    if cmd == "/custom":
        if len(vals) != 3 or min(vals) <= 0:
            return (f"Custom đang là: size {num(cfg['custom_size'])} USDT, TP {num(cfg['custom_tp'])}%, SL {num(cfg['custom_sl'])}%. "
                    "Đổi: /custom 1000 10 2")
        cfg["custom_size"], cfg["custom_tp"], cfg["custom_sl"] = vals
        save_cfg()
        return f"✅ Custom: size {num(vals[0])} USDT, TP {num(vals[1])}%, SL {num(vals[2])}%"
    return "?"


HELP_TEXT = "📖 Các lệnh:\n" + "\n".join(f"{c} — {d}" for c, d in HELP_ITEMS)


def help_blocks():
    return [r_head(f"📖 Các lệnh — v{VERSION}"),
            r_table(["Lệnh", "Tác dụng"], [[K(c), d] for c, d in HELP_ITEMS])]


def parse_buy(text):
    """/buy | /sell DAY DU va chi co 1 cach hieu -> {coin, size, tp, sl}; con lai None (xem parse_order)."""
    p = parse_order(text)
    if not p or p["allin"] or p["err"] is not None or p["missing"]:
        return None
    return {"coin": p["coin"], "size": p["size"], "tp": p["tp"], "sl": p["sl"]}


# ---- Doc lenh vao /buy /sell /buyall /sellall -------------------------------------------------------------------------
# Nguyen tac: KHONG DOAN. Chi vao lenh khi lenh chi co 1 cach hieu; con lai thi hoi lai dung phan chua ro (nut dien) hoac
# bao ro ly do.
#  - Tu chi gom chu so = SO, khong bao gio la coin. Coin ten toan so (Bybit dang co 4USDT) phai go #4.
#  - So: chi chu so 0-9 + 1 dau thap phan. Khong nhan dau +/-, 1e3, 1_000. Kieu 1.000 / 1,000 (1000 hay 1?) -> hoi lai.
#  - Lenh THIEU so: so <= 5 khong the la size (Bybit: lenh toi thieu 5 USDT o MOI hop dong, lam tron xuong theo buoc so
#    luong la duoi muc do), so > 100 khong phai TP/SL.
#    Con dung 1 cach hieu -> hoi phan thieu; con nhieu cach hieu -> hoi lai tat ca cac so, khong tu chon.
FILL_TTL = 120             # giay: lenh dang dien do qua 2 phut thi huy (gia da khac luc go lenh)
FILL_PCT_MAX = 100         # lenh thieu so: so > 100 khong the la TP/SL (tinh bang %)
MIN_SIZE = 5               # lenh thieu so: so <= 5 khong the la size (gia tri lenh toi thieu cua Bybit la 5 USDT)
ORDER_CMDS = ("/buy", "/sell", "/buyall", "/sellall")
PLAIN_NUM = re.compile(r"^[0-9]+(?:[.,][0-9]+)?$")
GROUP_NUM = re.compile(r"^[1-9][0-9]{0,2}(?:[.,][0-9]{3})+$")      # 1.000 · 1,000 · 12.500 · 1.000.000
COIN_TOK = re.compile(r"^[A-Za-z0-9]+$")
NUM_RE, COIN_RE = PLAIN_NUM, re.compile(r"^(?=.*[A-Za-z])[A-Za-z0-9]+$")
FILL_LBL = {"coin": "coin", "size": "size", "tp": "TP", "sl": "SL"}
FILL_EX = {"coin": "btc", "size": "1000", "tp": "5", "sl": "3"}
FILL_CANCEL = ("ko", "k", "no", "khong", "không", "huy", "hủy", "huỷ", "thoi", "thôi", "bo", "bỏ", "cancel", "stop")


def read_num(t):
    """1 so nguoi dung go -> (gia tri, None) | (None, 'group'): kieu 1.000 / 1,000 khong ro 1000 hay 1 | (None, 'bad').
    Chi nhan chu so 0-9 va 1 dau thap phan (. hoac ,) — khong nhan dau +/-, 1e3, inf, nan, 1_000."""
    t = (t or "").strip()
    if GROUP_NUM.match(t):
        return None, "group"
    if not PLAIN_NUM.match(t):
        return None, "bad"
    return float(t.replace(",", ".")), None


def group_reads(raw):
    """So kieu 1.000 -> cac cach doc co the: [1000.0, 1.0] (nhieu dau ngan: chi con cach doc hang nghin)."""
    out = [float(re.sub(r"[.,]", "", raw))]
    if len(re.findall(r"[.,]", raw)) == 1:
        out.append(float(raw.replace(",", ".")))
    return out


def group_note(raw):
    """Cau giai thich vi sao khong nhan so kieu 1.000 / 1,000 / 1.000.000."""
    r = group_reads(raw)
    if len(r) == 2:
        return (f"Số {raw} không rõ là {r[0]:g} hay {r[1]:g} — gõ lại chỉ bằng chữ số, "
                f"không dùng dấu chấm / phẩy ngăn hàng nghìn (vd {r[0]:.0f})")
    return f"Số {raw}: gõ lại chỉ bằng chữ số, không dùng dấu ngăn hàng nghìn (vd {r[0]:.0f})"


def order_tok(t):
    """1 tu trong lenh vao -> ('coin', TEN) | ('num', gia tri, don vi '' / 'pct' / 'usdt', nguyen van) | ('group', nguyen van)
    | ('bad', ly do). Tu chi gom chu so (co the kem % / usdt) LUON la so; coin ten toan so phai go #4 (hoac 4usdt.p)."""
    raw, mark, body = t, t.startswith("#"), t.lstrip("#")
    if body.lower().endswith(".p") and len(body) > 2:       # BTCUSDT.P — cach viet cua TradingView
        body, mark = body[:-2], True
    if not mark:
        core, unit = body, ""
        if body.endswith("%"):
            core, unit = body[:-1], "pct"
        elif body.lower().endswith("usdt") and re.match(r"^[0-9.,]+$", body[:-4]):
            core, unit = body[:-4], "usdt"
        v, why = read_num(core)
        if why == "group":
            return ("group", raw)
        if v is not None:
            return ("num", v, unit, raw)
        if re.match(r"^[+\-−–][0-9]", body):
            return ("bad", f"“{raw}”: không gõ dấu + / −. TP và SL chỉ gõ số (vd 5 3), tool tự hiểu chiều theo Long / Short")
    if COIN_TOK.match(body) and (mark or re.search(r"[A-Za-z]", body)):
        name = body.upper()
        if name.endswith("USDT") and len(name) > 4 and name + "USDT" not in instruments:
            name = name[:-4]                                # go ca ten hop dong: BTCUSDT -> BTC
        return ("coin", name)
    if any(ord(ch) > 127 for ch in body):
        return ("bad", f"“{raw}” có dấu tiếng Việt hoặc ký tự lạ — tắt bộ gõ tiếng Việt (Telex / VNI) rồi gõ lại; "
                       "tool không tự đoán tên coin")
    return ("bad", f"“{raw}” không phải tên coin cũng không phải số")


def num_roles(x, side):
    """Lenh THIEU so: so nay co the la truong nao? (so <= 5 khong the la size; so > 100 khong the la TP/SL)"""
    v, unit, r = x["v"], x["unit"], set()
    if unit in ("", "usdt") and v > MIN_SIZE:
        r.add("size")
    if unit in ("", "pct") and v <= FILL_PCT_MAX:
        if not (side == "Sell" and v >= 100):
            r.add("tp")
        if not (side == "Buy" and v >= 100):
            r.add("sl")
    return r


def order_bad(side, allin, v):
    """Gia tri khong the dat duoc -> [(truong, ly do)]."""
    out, seq = [], ("TP SL" if allin else "size TP SL")
    if not allin and v.get("size") is not None and not v["size"] > 0:
        out.append(("size", "Size phải lớn hơn 0"))
    if side == "Buy" and v.get("sl") is not None and v["sl"] >= 100:
        out.append(("sl", f"Long: SL phải nhỏ hơn 100% (bạn gõ {v['sl']:g}) — SL 100% nghĩa là giá về 0. Thứ tự các số: {seq}"))
    if side == "Sell" and v.get("tp") is not None and v["tp"] >= 100:
        out.append(("tp", f"Short: TP phải nhỏ hơn 100% (bạn gõ {v['tp']:g}) — giá không thể giảm quá 100%. Thứ tự các số: {seq}"))
    return out


def parse_order(text):
    """Doc 1 lenh /buy /sell /buyall /sellall -> None (khong phai lenh vao) hoac dict:
      err is not None -> sai cu phap; err = ly do cu the ('' = khong co gi de noi them)
      missing != []   -> thieu / chua ro: hoi lai dung cac phan do (warn = vi sao phai go lai, hint = goi y them)
      con lai         -> du va chi co 1 cach hieu: vao lenh ngay voi coin / size / tp / sl"""
    parts = (text or "").strip().split()
    cmd = parts[0].split("@")[0].lower() if parts else ""
    if cmd not in ORDER_CMDS:
        return None
    allin, side = cmd.endswith("all"), ("Buy" if cmd in ("/buy", "/buyall") else "Sell")
    fields = ["tp", "sl"] if allin else ["size", "tp", "sl"]
    eg, seq = ("5 3" if allin else "1000 5 3"), " ".join(FILL_LBL[f] for f in (["tp", "sl"] if allin else ["size", "tp", "sl"]))
    p = {"cmd": cmd, "side": side, "allin": allin, "coin": None, "size": None, "tp": None, "sl": None,
         "missing": [], "dropped": None, "warn": None, "hint": None, "err": None, "redo": False}
    raws = [t for t in parts[1:] if t.lower() != "usdt"]             # "100 usdt": don vi go roi -> bo
    toks = [order_tok(t) for t in raws]
    bad = next((t for t in toks if t[0] == "bad"), None)
    if bad:
        p["err"] = bad[1]
        return p
    coins = [(i, t[1]) for i, t in enumerate(toks) if t[0] == "coin"]
    nums = [{"v": t[1], "unit": t[2], "raw": t[3]} if t[0] == "num" else {"v": None, "unit": "group", "raw": t[1]}
            for t in toks if t[0] != "coin"]
    d = re.match(r"^([0-9]+)(?:usdt)?$", raws[0], re.I) if raws and not coins else None
    if d and d.group(1) + "USDT" in instruments:      # so dau tien trung ten 1 hop dong toan so (4USDT): chi cach go coin do
        d = d.group(1)
        p["hint"] = f"Nếu ý bạn là coin {d} ({d}USDT) thì gõ lại cả lệnh với #{d} — vd {cmd} #{d} {eg}"
    if len(coins) > 1:
        p["err"] = (f"Lệnh có {len(coins)} chữ ({', '.join(n for _, n in coins[:3])}) — mỗi lệnh chỉ 1 coin, "
                    "phần còn lại phải là số")
        if not allin and any(n in ("ALL", "MAX") for _, n in coins[1:]):
            p["err"] += f". Muốn vào toàn bộ vốn thì dùng {cmd}all"
        return p
    if coins and coins[0][0] != 0:
        p["err"] = f"Tên coin ({coins[0][1]}) phải đứng ngay sau lệnh — vd {cmd} {coins[0][1].lower()} {eg}"
        return p
    p["coin"] = coins[0][1] if coins else None
    k, n = len(nums), len(fields)
    if k > n:
        other = "/buy" if side == "Buy" else "/sell"
        if allin and coins:
            p["err"] = (f"{cmd} vào toàn bộ vốn nên không có size — chỉ cần 2 số: TP SL (bạn gõ {k} số). "
                        f"Muốn tự đặt size thì dùng {other}")
        elif allin:
            p["err"] = (f"Chưa có tên coin (số thì tool luôn hiểu là số, không phải coin). {cmd} cần: coin TP SL — "
                        f"không có size; muốn tự đặt size thì dùng {other}")
        elif coins:
            p["err"] = f"Thừa số: {cmd} chỉ cần 3 số (size TP SL), bạn gõ {k} số"
        else:
            p["err"] = f"Chưa có tên coin: bạn gõ {k} số, mà số thì tool luôn hiểu là số, không phải coin"
        return p
    known, warn, redo = {}, None, False
    grp = next((x for x in nums if x["unit"] == "group"), None)
    typed, need = " ".join(x["raw"] for x in nums), ("2 số (TP SL)" if allin else "3 số (size TP SL)")
    if k == n:                             # du so -> theo dung thu tu size TP SL
        if any(x["unit"] not in (("", "usdt", "group") if f == "size" else ("", "pct", "group")) for f, x in zip(fields, nums)):
            warn, redo = f"Các số bạn gõ ({typed}) không khớp thứ tự {seq}", True
        else:
            known = {f: x["v"] for f, x in zip(fields, nums) if x["unit"] != "group"}
            if grp:
                warn, redo = group_note(grp["raw"]), True
            for f, why in order_bad(side, allin, known):
                known.pop(f)
                warn, redo = warn or why, True
    elif grp:                              # thieu so + co so kieu 1.000 -> khong suy ra duoc gi
        warn, redo = group_note(grp["raw"]), True
    elif k:                                # thieu so -> xet MOI cach gan cac so vao cac truong (giu thu tu) ma hop le
        ways = [c for c in itertools.combinations(range(n), k) if all(fields[j] in num_roles(x, side) for j, x in zip(c, nums))]
        used = {}
        for j, f in enumerate(fields):
            at = {c.index(j) if j in c else None for c in ways}
            if len(at) == 1 and None not in at:        # moi cach hieu deu gan CUNG 1 so vao truong nay -> chac chan
                used[f] = at.pop()
        known = {f: nums[i]["v"] for f, i in used.items()}
        left = [(i, x) for i, x in enumerate(nums) if i not in used.values()]
        if not ways:
            warn, redo = f"Các số bạn gõ ({typed}) không khớp thứ tự {seq}", True
        elif left:                         # con so chua biet la truong nao -> khong doan
            i0, x = left[0]                # so nay co the roi vao nhung truong nao (xet tren cac cach hieu hop le)
            amb = [f for j, f in enumerate(fields) if f not in known and any(j in c and c.index(j) == i0 for c in ways)]
            if amb == ["tp", "sl"] and (allin or "size" in known):
                p["dropped"] = x["v"]
                warn = f"Mới có 1 số cho TP/SL ({x['raw']}) nên tool không biết đó là TP hay SL — gõ lại cả hai"
            elif k == 1:
                lb = [FILL_LBL[f] for f in amb]
                what = (", ".join(lb[:-1]) + " hay " + lb[-1]) if len(lb) > 1 else lb[0]
                warn, redo = f"Lệnh cần {need} nhưng mới có 1 số ({x['raw']}); tool không chắc đó là {what} nên không đoán", True
            else:
                warn, redo = (f"Lệnh cần {need} nhưng mới có {k} số ({' và '.join(y['raw'] for y in nums)}). Số {x['raw']} "
                              f"có thể là {' hoặc '.join(FILL_LBL[f] for f in amb)} nên tool không đoán"), True
    p.update(known)
    p["missing"] = ([] if p["coin"] else ["coin"]) + [f for f in fields if f not in known]
    if not p["coin"] and not known:        # khong co gi dung duoc
        p["err"] = ("Thiếu tên coin. " + warn) if warn else ""
        return p
    p["warn"], p["redo"] = warn, redo
    return p


def parse_partial(text):
    """Lenh vao go THIEU / chua ro -> dict de hoi lai (co 'missing'); lenh du, sai kieu khac, khong phai lenh vao -> None."""
    p = parse_order(text)
    return p if p and p["err"] is None and p["missing"] else None


def fill_names(miss):
    """['size'] -> 'size' · ['tp','sl'] -> 'TP và SL' · ['size','tp','sl'] -> 'size, TP và SL'"""
    names = [FILL_LBL[k] for k in miss]
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " và " + names[-1]


def fill_format(miss):
    return " ".join(FILL_LBL[k] for k in miss)


def fill_example(p):
    return " ".join(FILL_EX[k] for k in p["missing"])


def fill_line(p, v=None):
    """Mo ta lenh theo nhung gi da co, vd 'Long BTC · 100 USDT · TP +3% · SL -2%' (v = gia tri sau khi dien)."""
    v = v or p
    sg = ("+", "-") if p["side"] == "Buy" else ("-", "+")
    bits = [f"{side_vn(p['side'])}" + (f" {v['coin']}" if v.get("coin") else "")]
    if p["allin"]:
        bits.append("toàn bộ vốn")
    elif v.get("size") is not None:
        bits.append(f"{v['size']:g} USDT")
    if v.get("tp") is not None:
        bits.append(f"TP {sg[0]}{v['tp']:g}%")
    if v.get("sl") is not None:
        bits.append(f"SL {sg[1]}{v['sl']:g}%")
    return " · ".join(bits)


def fill_apply(p, text):
    """Ghep cau tra loi vao lenh dang thieu -> ({coin, size, tp, sl}, None) hoac (None, ly do chua dung)."""
    toks = [t for t in (text or "").split() if t.lower() not in ("usdt", "%")]
    miss = p["missing"]
    if len(toks) != len(miss):
        return None, f"Cần gõ đúng {len(miss)} phần: {fill_format(miss)} — vd {fill_example(p)}"
    out = {k: p[k] for k in ("coin", "size", "tp", "sl")}
    for k, t in zip(miss, toks):
        tk = order_tok(t)
        if tk[0] == "bad":
            return None, tk[1]
        if k == "coin":
            if tk[0] != "coin":
                d = re.match(r"^([0-9]+)(?:usdt)?$", t, re.I)
                if d and d.group(1) + "USDT" in instruments:
                    return None, f"{d.group(1)} là số. Nếu ý bạn là coin {d.group(1)} ({d.group(1)}USDT) thì gõ #{d.group(1)}"
                return None, f"Coin phải là tên coin (có chữ cái) — vd {fill_example(p)}"
            out["coin"] = tk[1]
        elif tk[0] == "group":
            return None, group_note(tk[1])
        elif tk[0] != "num" or tk[2] not in (("", "usdt") if k == "size" else ("", "pct")):
            return None, f"{FILL_LBL[k]} phải là số — vd {fill_example(p)}"
        else:
            out[k] = tk[1]
    bad = order_bad(p["side"], p["allin"], out)
    return (None, bad[0][1]) if bad else (out, None)


def fill_title(p):
    names = fill_names(p["missing"])
    return f"✏️ {p['cmd']}: " + (f"cần gõ lại {names}" if p.get("redo") else f"bạn chưa điền {names}")


def fill_cancel(text):
    """Dang dien do ma go ko / no / huy / thoi / cancel... -> huy, khong coi la ten coin (KO la 1 hop dong that tren Bybit)."""
    w = unicodedata.normalize("NFC", (text or "").strip().lower()).rstrip(".!")
    return w in FILL_CANCEL


def fill_blocks(p, warn=None):
    sg = ("+", "-") if p["side"] == "Buy" else ("-", "+")
    none = "— chưa điền"
    rows = [["Lệnh", B(f"{side_vn(p['side'])} ({p['cmd']})")],
            ["Coin", B(p["coin"]) if p["coin"] else none],
            ["Size", "toàn bộ vốn, đòn bẩy max" if p["allin"] else (B(f"{p['size']:g} USDT") if p["size"] is not None else none)],
            ["TP", f"{sg[0]}{p['tp']:g}%" if p["tp"] is not None else none],
            ["SL", f"{sg[1]}{p['sl']:g}%" if p["sl"] is not None else none]]
    ex = fill_example(p)
    how = [[ex, fill_line(p, fill_apply(p, ex)[0])]]
    note = ((f"💡 {p['hint']}. " if p.get("hint") else "")
            + f"Gõ {fill_format(p['missing'])} vào ô chat, hoặc bấm nút ✏️ bên dưới. "
              f"Hết hạn sau {FILL_TTL // 60} phút; bấm ✖️ Huỷ hoặc gõ lệnh khác để huỷ.")
    return prompt_blocks(fill_title(p), rows, how, note, warn or p.get("warn"))


def fill_drop(chat):
    """Huy lenh dang dien do + xoa cac tin hoi cua no."""
    live.pop("fill", None)
    if (cfg.get("msg_track") or {}).get("fill", {}).get("mids"):
        track_new("fill", chat)


async def fill_ask(chat, p, warn=None):
    """Lenh go thieu / chua ro: bao ly do + nut de dien. Tu luc nay (trong FILL_TTL giay) tin chu ke tiep = phan can dien."""
    drop_inputs(chat)                      # o nhap khac dang cho (Close Custom Size, Custom TP-SL, Trailing): huy, tranh nham so
    warn = warn or p.get("warn")
    kb = {"inline_keyboard": [[{"text": f"✏️ Điền {fill_names(p['missing'])}", "callback_data": "fill"},
                               {"text": "✖️ Huỷ", "callback_data": "fillx"}]]}
    text = ((f"⚠️ {warn}\n" if warn else "") + fill_title(p) + "\n"
            f"Đang có: {fill_line(p)}\n"
            + (f"💡 {p['hint']}\n" if p.get("hint") else "")
            + f"Gõ {fill_format(p['missing'])} vào ô chat (vd {fill_example(p)}) hoặc bấm nút bên dưới. Hết hạn sau {FILL_TTL // 60} phút.")
    mid, _ = await _send_rich(chat, text, fill_blocks(p, warn), kb)
    live["fill"] = {**p, "t": p.get("t") or time.time(), "chat": str(chat), "mids": [mid]}
    track_new("fill", chat, mid)


async def fill_answer(chat, f, text):
    """Nguoi dung go phan con thieu -> du thi vao lenh ngay, chua dung thi hoi lai. Go ko / huy / cancel... -> huy."""
    if fill_cancel(text):
        fill_drop(chat)
        w = (text or "").strip().rstrip(".!").upper()
        more = (f" Muốn vào coin {w} thì gõ lệnh đầy đủ, vd {f['cmd']} {w.lower()} {'5 3' if f['allin'] else '1000 5 3'}."
                if COIN_TOK.match(w) and w + "USDT" in instruments else "")
        send(chat, f"✖️ Đã huỷ lệnh {f['cmd']} đang điền dở.{more}")
        return
    out, err = fill_apply(f, text)
    if err:
        return await fill_ask(chat, f, err)
    fill_drop(chat)
    cmd, side = f["cmd"], f["side"]
    if f["allin"]:
        log(f"🛒 {cmd} {out['coin']} {out['tp']:g} {out['sl']:g} (từ Telegram, điền phần thiếu)")
        await execute_order(out["coin"], 0, out["tp"], out["sl"], cmd, allin=("max",), side=side)
    else:
        log(f"🛒 {cmd} {out['coin']} {out['size']:g} {out['tp']:g} {out['sl']:g} (từ Telegram, điền phần thiếu)")
        await execute_order(out["coin"], out["size"], out["tp"], out["sl"], cmd, side=side)


def order_why(p):
    """Dong dau cua tin bao sai cu phap: 'Sai cú pháp — <ly do>.' + goi y (neu co)."""
    return (("Sai cú pháp — " + p["err"] + ".\n") if p["err"] else "Sai cú pháp. ") + (f"💡 {p['hint']}.\n" if p.get("hint") else "")


def open_symbols():
    """Cac hop dong dang co position (theo so lieu tool dang nho)."""
    return {p["symbol"] for c in clients for p in (status.get(c.name) or {}).get("positions") or []}


def close_target(coin):
    """/close <coin> -> hop dong can dong: uu tien coin dang co position, roi ten co tren Bybit, cuoi cung la dung ten da go."""
    cands = coin_cands(coin)
    for pool in (open_symbols(), instruments):
        for s in cands:
            if s in pool:
                return s
    return cands[0]


botst = {"ok": False, "err": "", "last": 0, "name": "", "token": ""}
BOT_MAX_AGE = 120      # bo qua lenh bot cu hon 120s (vd gui luc tool dang tat)


tg_http = None         # session rieng cho Telegram (giu ket noi san de gui nhanh)


async def bot_api(method, _timeout=8, _quiet=False, **params):
    """Goi Bot API. Timeout ngan de 1 ket noi bi treo khong lam ca bot bi lag."""
    if not cfg["bot_token"]:
        return {}
    url = f"https://api.telegram.org/bot{cfg['bot_token']}/{method}"
    try:
        to = aiohttp.ClientTimeout(total=_timeout, sock_connect=5)
        async with tg_http.post(url, json=params, timeout=to) as r:
            j = await r.json()
    except Exception as e:
        j = {"ok": False, "description": hide_secrets(f"{type(e).__name__}: {str(e)[:160]}").rstrip(": ")}
    if not j.get("ok") and "Too Many Requests" in str(j.get("description")):
        ra = float((j.get("parameters") or {}).get("retry_after") or 5)
        botst["flood"] = (time.time(), ra, method)
    if not j.get("ok") and not _quiet:
        log(f"⚠️ Bot Telegram {method} lỗi: {j.get('description')}")
    return j


def tg_reconnect():
    """Mo lai ket noi toi Telegram (bo cac ket noi cu co the da treo sau loi mang / Bad Gateway)."""
    global tg_http
    old = tg_http
    tg_http = aiohttp.ClientSession(connector=aiohttp.TCPConnector(limit=20, keepalive_timeout=90))

    async def _close():
        await asyncio.sleep(60)                # cho cac lenh dang chay tren ket noi cu xong
        try:
            await old.close()
        except Exception:
            pass
    if old:
        asyncio.create_task(_close())


def flood_wait():
    """So giay con phai cho theo lan 429 gan nhat cua Telegram (0 neu khong bi gioi han)."""
    f = botst.get("flood")
    return max(0.0, f[0] + f[1] - time.time()) if f else 0.0


async def _send(chat, text, kb=None):
    pair_capture(text)
    extra = {"reply_markup": kb} if kb else {}
    for attempt in range(1, 5):
        r = await bot_api("sendMessage", _quiet=True, chat_id=chat, text=text[:4000], **extra)
        if r.get("ok"):
            if attempt > 1:
                log(f"Bot đã gửi được tin sau {attempt} lần thử (mạng tới Telegram chập chờn)")
            return (r.get("result") or {}).get("message_id"), False
        desc = str(r.get("description"))
        if "Timeout" not in desc and "Connect" not in desc and "Disconnected" not in desc:
            break                      # loi tu Telegram (khong phai mang) -> thu lai vo ich
    log(f"⚠️ Bot không gửi được tin trả lời: {desc}")
    return None, False


async def _send_rich(chat, text, blocks, kb=None, rebuild=None):
    """Thu gui Rich Message; khong duoc thi gui ban chu. rebuild(): dung lai blocks khi Telegram chua nhan block details."""
    pair_capture(text)
    extra = {"reply_markup": kb} if kb else {}
    if cfg.get("widgets", True) and botst.get("rich") is not False:
        for _ in range(3):
            r = await bot_api("sendRichMessage", _quiet=True, chat_id=chat, rich_message={"blocks": blocks}, **extra)
            if r.get("ok"):
                botst["rich"] = True
                return (r.get("result") or {}).get("message_id"), True
            desc = str(r.get("description"))
            if "Too Many Requests" in desc:
                log(f"Telegram đang giới hạn tốc độ gửi tin (chờ {flood_wait():.0f}s) — bỏ qua tin này")
                return None, False
            if rebuild and "style" in desc.lower() and botst.get("chip_style") is not False:
                botst["chip_style"] = False
                log(f"Telegram không nhận màu nút ({desc[:100]}) — hiện số không màu")
                blocks, kb2 = rebuild()
                extra = {"reply_markup": kb2} if kb2 else {}
                continue
            if rebuild and "button" in desc.lower() and botst.get("rich_buttons") is not False:
                botst["rich_buttons"] = False
                log(f"Telegram không nhận nút trong tin ({desc[:100]}) — chuyển nút xuống dưới tin")
                blocks, kb2 = rebuild()
                extra = {"reply_markup": kb2} if kb2 else {}
                continue
            if rebuild and "detail" in desc.lower() and botst.get("rich_details") is not False:
                botst["rich_details"] = False
                log(f"Telegram không nhận khối thu gọn ({desc[:100]}) — gửi bảng đầy đủ")
                blocks, kb2 = rebuild()
                extra = {"reply_markup": kb2} if kb2 else {}
                continue
            if "Timeout" in desc or "Connect" in desc or "Disconnected" in desc:
                continue               # loi mang -> thu lai
            if "not found" in desc.lower() or "404" in desc:
                botst["rich"] = False     # Bot API chua co sendRichMessage -> thoi khong thu nua
            log(f"Rich message bị Telegram từ chối ({desc[:120]}) — gửi bản chữ thay thế")
            break
    return await _send(chat, text, kb)


# --- /status tu cap nhat: tool sua thang vao tin /status moi nhat ---
live = {"chat": None, "mid": None, "rich": True, "sig": "", "t": 0.0, "wait": 0.0, "confirm": None}
CLOSE_PCTS = [10, 30, 50, 70, 100]
CONFIRM_SECS = 15


def live_kb():
    """Ban phim duoi tin /status: chon % -> hien nut Xac nhan trong 15 giay."""
    if not has_pos():
        return None
    cf = live.get("confirm")
    if cf and cf[1] > time.time():
        return {"inline_keyboard": [
            [{"text": f"⚠️ Đóng {cf[0]}% TẤT CẢ position?", "callback_data": "noop"}],
            [{"text": f"✅ Xác nhận đóng {cf[0]}%", "callback_data": f"ok:{cf[0]}"},
             {"text": "✖ Huỷ", "callback_data": "no"}]]}
    menu = live.get("menu")
    mark = lambda on, t: ("▾ " if on else "") + t
    rows = []
    if botst.get("rich_buttons") is False:            # Telegram chua nhan nut trong tin -> nut "5 acc" o duoi
        G = status_groups()
        hide = set(cfg.get("status_hide") or [])
        if len(G) >= 2:
            rows.append([coin_check(sym, sym not in hide) for sym in dict.fromkeys(k[0] for k in G)][:4])
        rows.append([acc_button(len(g["accs"]), sym) for (sym, _), g in G.items() if sym not in hide][:4])
    MAIN = [("close", "Close Order"), ("trail", "Trailing Stop"), ("tpsl", "Edit TP & SL"), ("tpl", "Order Template")]
    top = "tpsl" if menu in ("tp", "sl") else menu
    if not top:                                       # dang dong: moi nut chinh 1 dong
        rows += [[{"text": t, "callback_data": f"m:{k}"}] for k, t in MAIN]
        return {"inline_keyboard": rows}
    # dang mo 1 nut chinh: chi hien nut do (▾) + cac nut phu cua no, an cac nut chinh khac
    rows.append([{"text": "▾ " + dict(MAIN)[top], "callback_data": f"m:{top}"}])
    pos = pos_list()
    if len(pos) > 1:                                  # nhieu coin: chon position truoc (moi coin 1 dong)
        sel = sel_sym()
        if not sel:
            for sym, sd, pnl in pos:
                rows.append([{"text": f"{side_vn(sd)} {coin_of(sym)}   {dot(pnl)} {pnl:+.2f}", "callback_data": f"ps:{sym}"}])
            return {"inline_keyboard": rows}
        sd = next((x[1] for x in pos if x[0] == sel), "Buy")
        rows.append([{"text": f"▾ {side_vn(sd)} {coin_of(sel)}  (bấm để chọn coin khác)", "callback_data": "ps:"}])
    if top == "close":
        rows.append([{"text": f"{p}%", "callback_data": f"cp:{p}"} for p in CLOSE_PCTS])
        rows.append([{"text": "Close Custom Size", "callback_data": "cc"}])
    elif top == "tpl":
        rows.append([{"text": "👇 chọn template ở bảng bên dưới", "callback_data": "noop"}])
    elif top == "trail":
        rows.append([{"text": "✏️ Custom Trailing (Callback · Size · Activation)", "callback_data": "ctr"}])
        rows.append([{"text": f"{p}%", "callback_data": f"tr:{p}"} for p in TRAIL_PCTS])
        if trail_has(sel_sym() or pos[0][0]):
            rows.append([{"text": "Remove Trailing", "callback_data": "tr:0"}])
    elif menu == "tpsl":                              # chua chon TP hay SL
        rows.append([{"text": "✏️ Enter custom TP-SL", "callback_data": "ctp"}])
        rows.append([{"text": "Edit TP", "callback_data": "m:tp"}])
        rows.append([{"text": "Edit SL", "callback_data": "m:sl"}])
    else:                                             # dang mo Edit TP hoac Edit SL: an nut con lai
        rows.append([{"text": "▾ Edit " + menu.upper(), "callback_data": f"m:{menu}"}])
        rows.append([{"text": f"{p}%", "callback_data": f"{menu}:{p}"} for p in TPSL_PCTS])
        rows.append([{"text": f"Remove {menu.upper()}", "callback_data": f"{menu}:0"}])     # 0 = go TP/SL
    return {"inline_keyboard": rows}


TPSL_PCTS = (1, 3, 5, 7, 10)       # % tinh tu gia entry cua tung position


def pos_list():
    """[(coin, chieu, tong uPnL)] cac position dang mo, size lon truoc."""
    G = status_groups()
    return [(k[0], k[1], G[k]["pnl"]) for k in sorted(G, key=lambda k: -G[k]["val"])]


def sel_sym():
    """Coin dang chon de Close / Edit TP & SL. Chi 1 coin -> tu chon coin do."""
    pos = pos_list()
    if len(pos) == 1:
        return pos[0][0]
    sel = live.get("sel")
    return sel if any(x[0] == sel for x in pos) else None


async def set_tpsl_all(kind, pct, only=None):
    if only:                                   # sua TP / SL tay -> template cu khong con dung
        (cfg.get("tpl_applied") or {}).pop(only, None)
        cfg.setdefault("tpsl_src", {})[only] = "Edit TP/SL"
        for x in [k for k, pl in (cfg.get("plans") or {}).items() if pl.get("sym") == only and pl.get("type") != "trail"]:
            cfg["plans"].pop(x)
        save_cfg()
    return await _set_tpsl_all(kind, pct, only)


async def _set_tpsl_all(kind, pct, only=None):
    """Dat lai TP (kind='tp') hoac SL (kind='sl') = entry ± pct% cho moi position tren moi acc; pct = 0 -> go bo.
    -> ban tom tat"""
    busy["n"] += 1
    try:
        async def one(c):
            out = []
            try:
                for p in (cached_positions(c) or await c.positions()):     # so lieu dang nho con moi -> khong hoi lai
                    sym = p["symbol"]
                    if only and sym != only:
                        continue
                    if sym not in instruments:
                        try:
                            await load_instruments(sym)
                        except Exception:
                            pass
                    ins = instruments.get(sym)
                    if not ins or not p["avg"]:
                        out.append(f"❌ {c.name}: {coin_of(sym)} — không lấy được thông tin hợp đồng")
                        continue
                    d = 1 if p["side"] == "Buy" else -1          # Long: TP tren, SL duoi. Short: nguoc lai
                    if kind == "sl":
                        d = -d
                    px = fmt(round_tick(D(str(p["avg"])) * (1 + d * D(pct) / 100), ins["tick"])) if pct else "0"
                    body = {"category": "linear", "symbol": sym, "tpslMode": "Full", "positionIdx": p["idx"],
                            "takeProfit" if kind == "tp" else "stopLoss": px}
                    r = await c.req("POST", "/v5/position/trading-stop", body)
                    if r.get("retCode") in (0, 34040):           # 34040 = gia tri khong doi
                        what = f"{kind.upper()} {num(px)}" if pct else f"đã gỡ {kind.upper()}"
                        out.append(f"✅ {c.name}: {side_vn(p['side'])} {coin_of(sym)} — {what}")
                    else:
                        out.append(f"❌ {c.name}: {coin_of(sym)} — {r.get('retMsg')}")
            except Exception as e:
                out.append(f"❌ {c.name}: {str(e)[:100]}")
            return out
        res = [x for xs in await asyncio.gather(*(one(c) for c in clients)) for x in xs]
    finally:
        busy["n"] -= 1
    head = f"🎯 {kind.upper()} = {pct}% từ entry" if pct else f"🧹 Remove {kind.upper()}"
    if not res:
        res = ["Không có position nào đang mở."]
    elif pct and any(x.startswith("❌") for x in res):
        res.append("💡 Bybit từ chối khi giá hiện tại đã vượt qua mức muốn đặt (vd TP Long phải cao hơn giá hiện tại, "
                   "SL Long phải thấp hơn giá hiện tại).")
    for line in [head] + res:
        log(line)
    return head + "\n" + "\n".join(res)


_live_lock = []                 # 1 lan sua tin /status tai 1 thoi diem (vong cap nhat va nut bam khong de len nhau)


def live_lock():
    if not _live_lock:
        _live_lock.append(asyncio.Lock())    # tao trong vong lap dang chay (an toan voi Python cu)
    return _live_lock[0]


async def kb_now():
    """Chi doi hang nut duoi tin /status — goi nho, khong tai lai anh -> nut phan hoi ngay."""
    if not live["mid"]:
        return
    async with live_lock():
        r = await bot_api("editMessageReplyMarkup", _quiet=True, chat_id=live["chat"], message_id=live["mid"],
                          reply_markup=live_kb() or {"inline_keyboard": []})
        desc = str(r.get("description"))
        if r.get("ok") or "not modified" in desc:
            live["sig"] = live_sig()          # vong cap nhat khong can sua lai
        elif "Too Many Requests" in desc:
            ra = float((r.get("parameters") or {}).get("retry_after") or 10)
            live["wait"] = max(live.get("wait", 0), time.time() + ra + 1)
        else:
            live_refresh_now()
        return r


async def kb_answer(answer, text=""):
    """Doi hang nut roi moi tat vong xoay tren nut: Telegram dang gioi han thi bao ro thay vi im lang."""
    r = await kb_now() or {}
    if "Too Many Requests" in str(r.get("description")):
        ra = float((r.get("parameters") or {}).get("retry_after") or 10)
        until = datetime.fromtimestamp(time.time() + ra).strftime("%H:%M")
        return await answer(f"⏳ Telegram đang giới hạn bot tới khoảng {until} — nút chưa đổi được. "
                            "Lệnh vẫn chạy trên Bybit; thử lại sau giờ đó.", True)
    return await answer(text)


def live_note(r, how):
    """Nhat ky 30 lan sua tin /status gan nhat (cho lenh /debug)."""
    d = live.setdefault("log", deque(maxlen=30))
    d.append((time.time(), how, bool(r.get("ok")), str(r.get("description") or "")[:90]))


def server_debug():
    if not SERVER:
        return []
    up = time.time() - START_T
    sha = git("rev-parse", "--short", "HEAD", timeout=5)[1] if GIT_MODE else "-"
    try:
        import resource
        mem = f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024:.0f} MB"
    except Exception:
        mem = "?"
    return [f"🖥 Server: chạy liên tục {int(up // 3600)}h{int(up % 3600 // 60):02d}m · bản git {sha} · RAM {mem} · môi trường {cfg['env']}"]


def debug_text():
    now = time.time()
    L = [f"🔧 Debug /status — v{VERSION}",
         f"Tin đang tự cập nhật: {'có (#' + str(live['mid']) + ')' if live.get('mid') else 'KHÔNG'}",
         f"Lần sửa thành công gần nhất: " + (f"{now - live['t']:.0f}s trước" if live.get('t') else "chưa có"),
         f"Đang chờ do Telegram giới hạn: {max(0, live.get('wait', 0) - now):.0f}s"
         + (f" (tới {datetime.fromtimestamp(live['wait']).strftime('%H:%M')})" if live.get('wait', 0) > now else ""),
         f"Nhịp sửa tin: {(live.get('every', refresh_s()) if now < live.get('every_until', 0) else refresh_s()):.0f}s/lần (cài đặt {refresh_s()}s)",
         f"Ảnh tạm ẩn: {max(0, live.get('photo_off_until', 0) - now):.0f}s (lỗi ảnh liên tiếp: {live.get('photo_fail', 0)})",
         f"Đang vào/đóng lệnh (busy): {busy['n']}",
         *server_debug(),
         "Số liệu Bybit: " + ", ".join(f"{c.name} {now - (status.get(c.name) or {}).get('t', 0):.0f}s" for c in clients)]
    if lane_stat.get("ms"):
        m = lane_stat["ms"]
        host = str(lane_stat.get("host") or "").split("//")[-1]
        L.append(f"⚡ Mạng tới Bybit — {host} ({now - lane_stat['t']:.0f}s trước, {len(m)} kết nối, {lane_stat.get('cold', 0)} phải mở lại, "
                 f"giữ kết nối {_route['every']:g}s/lần): nhanh nhất {m[0]:.0f}ms · "
                 f"giữa {m[len(m) // 2]:.0f}ms · chậm nhất {m[-1]:.0f}ms")
        oth = lane_stat.get("other")
        L.append("⚡ Số kết nối phải mở lại ở 10 vòng gần nhất: " + " ".join(str(x) for x in lane_stat.get("hist") or []))
        for k, v in (lane_stat.get("hdr") or {}).items():
            L.append(f"⚡ Bybit trả về ×{v}: {k}")
        if oth:
            L.append(f"⚡ Địa chỉ còn lại {oth[0].split('//')[-1]}: " + (f"{oth[1]:.0f}ms" if oth[1] is not None else "không tới được")
                     + (f", {oth[2]}/3 phải mở lại" if len(oth) > 2 else ""))
    if ws_trade:
        allrt = sorted(x for w in ws_trade.values() for x in w.rt)
        line = (f"⚡ WebSocket lệnh ({'BẬT' if ws_on() else 'TẮT'}): {sum(1 for w in ws_trade.values() if w.ready())}/{len(clients)} acc đã kết nối")
        if allrt:
            slow = sum(1 for x in allrt if x > allrt[0] * 1.5 + 15)
            line += (f" · {len(allrt)} lần đo: nhanh nhất {allrt[0]:.0f}ms · giữa {allrt[len(allrt) // 2]:.0f}ms · "
                     f"chậm nhất {allrt[-1]:.0f}ms · {slow} lần chậm bất thường")
        L.append(line)
        w0 = sorted(w.warm0 for w in ws_trade.values() if w.warm0 is not None)
        wn = sorted(x for w in ws_trade.values() for x in w.warm)
        if w0:
            L.append(f"⚡ Làm nóng đường lệnh: lần đầu sau khi kết nối {w0[0]:.0f}–{w0[-1]:.0f}ms"
                     + (f" · {len(wn)} lần sau: nhanh nhất {wn[0]:.0f}ms · giữa {wn[len(wn) // 2]:.0f}ms · chậm nhất {wn[-1]:.0f}ms" if wn else ""))
        c0 = sorted(w.warmc0 for w in ws_trade.values() if w.warmc0 is not None)
        cn = sorted(x for w in ws_trade.values() for x in w.warmc)
        if c0:
            L.append(f"⚡ Làm nóng lệnh vào (lệnh thử bị từ chối): lần đầu {c0[0]:.0f}–{c0[-1]:.0f}ms"
                     + (f" · {len(cn)} lần sau: nhanh nhất {cn[0]:.0f}ms · giữa {cn[len(cn) // 2]:.0f}ms · chậm nhất {cn[-1]:.0f}ms" if cn else ""))
        L.append("⚡ WebSocket phải kết nối lại từ khi chạy: " + ", ".join(f"{n} {max(0, w.reconn)}" for n, w in ws_trade.items()))
    if order_stat.get("rt"):
        rt = sorted(order_stat["rt"])
        L.append(f"⚡ Lệnh vào gần nhất ({coin_of(order_stat.get('sym') or '?')}, {datetime.fromtimestamp(order_stat.get('t') or now).strftime('%H:%M:%S')}): "
                 f"{len(rt)} lần gửi, Bybit trả lời sau {rt[0]:.0f}–{rt[-1]:.0f}ms ({' '.join(f'{x:.0f}' for x in rt)}) · "
                 f"{order_stat.get('ws', 0)} lệnh qua WebSocket · {order_stat.get('new', 0)} lệnh phải mở kết nối mới · "
                 f"phải gửi lại {order_stat.get('resend', 0)} lần")
    log_ = list(live.get("log") or [])[-8:]
    if log_:
        L.append("8 lần sửa tin gần nhất:")
        for t, how, ok, desc in log_:
            L.append(f"  {datetime.fromtimestamp(t).strftime('%H:%M:%S')} {how}: {'OK' if ok else 'LỖI ' + desc}")
    return "\n".join(L)


async def edit_now():
    """Sua ca tin /status ngay (dung khi doi Health Bar / 1m Candle), khong cho vong cap nhat."""
    if not live["mid"]:
        return
    async with live_lock():
        sig = live_sig()
        r = await live_edit(live["chat"], live["mid"], live["rich"])
        live_note(r, "nút")
        if r.get("ok") or "not modified" in str(r.get("description")):
            live.update(sig=sig, t=time.time())
        else:
            live_refresh_now()


def live_refresh_now():
    """Sua lai tin /status ngay — nhung KHONG bo qua thoi gian Telegram bat cho (neu dang bi gioi han)."""
    live.update(sig="", t=0.0)
    if live.get("wait", 0) < time.time():
        live["wait"] = 0.0


async def handle_callback(cq):
    """Bam nut duoi tin /status."""
    async def answer(text="", alert=False):
        await bot_api("answerCallbackQuery", _quiet=True, callback_query_id=cq["id"], text=text[:190], show_alert=alert)
    if str((cq.get("from") or {}).get("id")) != str(cfg["bot_owner_id"]).strip():
        return await answer("Bạn không có quyền dùng bot này", True)
    data = cq.get("data") or ""
    mid = (cq.get("message") or {}).get("message_id")
    if mid and mid == live.get("mid"):
        live["seen"] = time.time()             # vua thao tac -> /status tu cap nhat nhanh lai
    if data == "noop":
        return await answer()
    if data.startswith("pr:"):                 # /resetper: xac nhan / huy / quay ve moc cu
        return await per_reset_cb(cq, data, answer)
    if data.startswith("rn:"):                 # /rename: xac nhan / huy
        return await rename_cb(cq, data, answer)
    if data.startswith("hx:"):                 # Position History: mo / dong chi tiet 1 lenh
        info = per_msgs.setdefault(mid, {"mode": "sep", "photo": None})
        op = set(info.get("open") or set())
        op.symmetric_difference_update({data[3:]})
        info["open"] = op
        asyncio.create_task(answer())
        return await per_edit((cq.get("message") or {}).get("chat", {}).get("id") or cfg["bot_owner_id"], mid, "h")
    if data == "ph" or data.startswith("pf:"):
        kind = "h" if data == "ph" else data[3:]
        if kind not in ("d", "w", "m", "h"):
            return await answer()
        await answer("Đang tải…")
        return await per_edit((cq.get("message") or {}).get("chat", {}).get("id") or cfg["bot_owner_id"], mid, kind)
    if data == "fill":                         # lenh go thieu: bam nut -> mo o nhap cho phan con thieu
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        f = live.get("fill")
        if not f or time.time() - f["t"] >= FILL_TTL or mid not in f.get("mids", ()):
            asyncio.create_task(bot_api("editMessageReplyMarkup", _quiet=True, chat_id=chat, message_id=mid))
            return await answer(f"Hết hạn ({FILL_TTL // 60} phút) — gõ lại lệnh đầy đủ", True)
        await answer()
        m2, _ = await _send(chat, f"✏️ Gõ {fill_format(f['missing'])} cho lệnh {fill_line(f)}:",
                            {"force_reply": True, "input_field_placeholder": f"{fill_format(f['missing'])} — vd {fill_example(f)}"})
        f["mids"].append(m2)
        track_add("fill", chat, m2)
        return
    if data == "fillx":                        # lenh go thieu: bam Huy
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        f = live.get("fill")
        if f and mid in f.get("mids", ()):
            fill_drop(chat)
            return await answer(f"Đã huỷ lệnh {f['cmd']} đang điền dở")
        asyncio.create_task(bot_api("editMessageReplyMarkup", _quiet=True, chat_id=chat, message_id=mid))
        return await answer("Lệnh này đã hết hạn hoặc đã huỷ")
    if data.startswith("om:"):
        try:
            _, sd, coin, tp, sl, ts = data.split(":")
            tp, sl, ts = float(tp), float(sl), int(ts)
        except ValueError:
            return await answer()
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        if mid in om_used:
            return await answer("Đã bấm nút này rồi", True)
        if time.time() - ts > OM_TTL:
            return await answer(f"Nút đã hết hạn ({OM_TTL // 60} phút) — gửi lại lệnh nếu vẫn muốn vào", True)
        om_used.add(mid)
        await bot_api("editMessageReplyMarkup", _quiet=True, chat_id=chat, message_id=mid)   # go nut khoi tin
        symbol = await resolve_symbol(coin)
        price = (await get_price(symbol))[0] if symbol else None
        if not price:
            om_used.discard(mid)
            return await answer(f"Không lấy được giá {coin} — thử lại sau vài giây", True)
        side = "Buy" if sd == "B" else "Sell"
        size = min_usdt(symbol, price)       # tinh lai theo gia hien tai
        await answer(f"Đang mở {side_vn(side)} {coin} size tối thiểu {size:g} USDT…")
        log(f"🛒 Open Minimum Order: {side_vn(side)} {coin} {size:g} USDT, TP {tp:g}% SL {sl:g}% (nút dưới tin lỗi)")
        await execute_order(coin, size, tp, sl, "/buy" if side == "Buy" else "/sell", side=side)
        return
    if data in ("trtp:1", "trtp:0"):           # Trailing: go TP hay giu TP
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        pend = live.pop("tr_pending", None)
        track_new("tr_confirm", chat)
        if not pend or pend[4] < time.time():
            return await answer("Hết hạn — bấm lại Trailing Stop", True)
        keep = data == "trtp:0"
        asyncio.create_task(answer("Đang đặt trailing…" if keep else "Đang gỡ TP và đặt trailing…"))
        log(f"🧵 Trailing {pend[0]}: {'giữ TP' if keep else 'gỡ TP'} (nút)")
        return await trail_apply(chat, pend[0], pend[1], pend[2], pend[3], tp_choice=not keep)
    if data in ("ctpok", "ctpno"):             # tra loi canh bao Custom TP-SL
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        pend = live.pop("ctp_pending", None)
        track_new("ctp_confirm", chat)
        if data == "ctpno" or not pend or pend[3] < time.time():
            return await answer("Đã huỷ — gõ lại TP SL khác" if data == "ctpno" else "Hết hạn — bấm lại Enter custom TP-SL",
                                data != "ctpno")
        asyncio.create_task(answer("Đang đặt…"))
        return await ctp_apply(chat, pend[0], pend[1], pend[2], force=True)
    if data in ("tplok", "tplno"):             # tra loi canh bao Order Template
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        pend = live.pop("tpl_pending", None)
        track_new("tpl_confirm", chat)         # xoa tin canh bao
        if data == "tplno" or not pend:
            return await answer("Đã huỷ" if data == "tplno" else "Hết hạn — bấm lại template", data != "tplno")
        k, sym, exp = pend
        if exp < time.time():
            return await answer("Hết hạn — bấm lại template", True)
        asyncio.create_task(answer("Đang áp dụng…"))
        live["menu"] = None
        asyncio.create_task(kb_now())
        asyncio.create_task(tpl_info_show(chat, False))
        msg = await apply_template(k, sym)
        live_refresh_now()
        send(chat, msg)
        return
    if data.startswith("st:"):                 # /setting: mo 1 muc / quay lai
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        asyncio.create_task(answer())
        return await setting_show(chat, mid, page=data[3:] or None)
    if data.startswith("v:"):                  # /setting -> kieu hien thi /status
        want = data[2:]
        if want not in dict(VIEWS):
            return await answer()
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        cfg["view"] = want; save_cfg()
        log(f"⚙️ Hiển thị /status: {dict(VIEWS)[want]} (từ Telegram)")
        asyncio.create_task(answer(dict(VIEWS)[want]))
        await setting_show(chat, mid, f"✅ /status hiển thị {dict(VIEWS)[want]}.")
        tgs = [t for t in chart_targets() if t.get("entry")]
        if live.get("mid"):
            try:
                if tgs:
                    await render_view(tgs)
            except Exception as e:
                log(f"chart /status: {type(e).__name__}: {str(e)[:100]}")
            await edit_now()                   # doi ngay tin /status dang chay
        return
    if data in ("wsx:1", "wsx:0"):             # /setting -> gui lenh qua WebSocket
        cfg["ws_orders"] = data == "wsx:1"; save_cfg()
        log(f"⚙️ Gửi lệnh qua WebSocket: {'Bật' if ws_on() else 'Tắt'} (từ Telegram)")
        asyncio.create_task(answer("Đã lưu"))
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        n_ok = sum(1 for w in ws_trade.values() if w.ready())
        note = (f"✅ Gửi lệnh qua WebSocket: Bật — {n_ok}/{len(clients)} acc đã kết nối." if ws_on()
                else "✅ Gửi lệnh qua WebSocket: Tắt — lệnh đi đường thường.")
        return await setting_show(chat, mid, note)
    if data.startswith("rs:"):                 # /setting -> nhip cham sau 1 gio
        try:
            v = int(data[3:])
        except ValueError:
            return await answer()
        if v not in SLOW_CHOICES:
            return await answer()
        cfg["refresh_slow"] = v; save_cfg()
        log(f"⚙️ /status sau 1 giờ: {v}s/lần (từ Telegram)")
        asyncio.create_task(answer(f"Sau 1 giờ: {v}s"))
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        return await setting_show(chat, mid, f"✅ Sau 1 giờ: {v}s / lần.")
    if data.startswith("rf:"):                 # /setting -> Auto Refresh content
        try:
            v = int(data[3:])
        except ValueError:
            return await answer()
        if v not in REFRESH_CHOICES:
            return await answer()
        cfg["refresh"] = v; save_cfg()
        live.pop("every_until", None)          # ap dung ngay nhip moi
        log(f"⚙️ Auto Refresh content: {v}s (từ Telegram)")
        asyncio.create_task(answer(f"Auto Refresh: {v}s"))
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        return await setting_show(chat, mid, f"✅ 1 giờ đầu sau khi mở lệnh: {v}s / lần.")
    if data in ("cc", "ccm"):
        chat = ((cq.get("message") or {}).get("chat") or {}).get("id") or cfg["bot_owner_id"]
        if data == "cc":
            sym = sel_sym()
            if not sym:
                return await answer("Chọn position trước", True)
            asyncio.create_task(answer())
            live["menu"] = None
            drop_inputs(chat, keep="cc")
            asyncio.create_task(kb_now())
            return await cc_ask(chat, symbol=sym)
        info = cc_info((live.get("cc") or {}).get("symbol"))
        if not info or not live.get("cc"):
            return await answer("Hết hạn — bấm lại Close Custom Size", True)
        asyncio.create_task(answer(f"Đang đóng {info['min']:.2f} USDT…"))
        await bot_api("editMessageReplyMarkup", _quiet=True, chat_id=chat, message_id=mid)
        return await cc_close(chat, info["min"])
    if data.startswith("tpl:"):                # Order Template
        k = data[4:]
        sym = sel_sym()
        if not sym:
            return await answer("Chọn position trước", True)
        if k != "x" and k not in TEMPLATES:
            return await answer()
        chat = live["chat"] or cfg["bot_owner_id"]
        hits = template_hits(k, sym) if k != "x" else []
        if hits:                               # se khop lenh ngay -> hoi truoc
            asyncio.create_task(answer())
            live["tpl_pending"] = (k, sym, time.time() + 60)
            txt = (f"⚠️ Kích hoạt {TEMPLATES[k][0]} cho {coin_of(sym)} sẽ KHỚP LỆNH NGAY:\n" + "\n".join(hits)
                   + "\n\nBạn muốn tiếp tục? (nút hết hạn sau 60 giây)")
            rm, _ = await _send(chat, txt, {"inline_keyboard": [[{"text": "✅ Tiếp tục", "callback_data": "tplok"},
                                                                 {"text": "✖ Cancel", "callback_data": "tplno"}]]})
            track_new("tpl_confirm", chat, rm)
            return
        asyncio.create_task(answer("Đang áp dụng…" if k != "x" else "Đang huỷ…"))
        live["menu"] = None
        asyncio.create_task(kb_now())
        asyncio.create_task(tpl_info_show(chat, False))
        msg = await (cancel_plans(sym) if k == "x" else apply_template(k, sym))
        live_refresh_now()
        send(chat, msg)
        return
    if data == "tplclose":                     # nut Dong o bang Order Template
        live["menu"] = None
        asyncio.create_task(tpl_info_show(live["chat"] or cfg["bot_owner_id"], False))
        return await kb_answer(answer)
    if mid != live["mid"]:
        return await answer("Tin này đã cũ — gõ /status để có tin mới", True)
    if data == "no":
        live["confirm"] = None
        return await kb_answer(answer, "Đã huỷ")
    if data.startswith("vs:"):                 # o check: hien / an bang cua 1 coin tren /status
        sym = data[3:]
        open_syms = {k[0] for k in status_groups()}
        hide = set(cfg.get("status_hide") or []) & open_syms
        hide.symmetric_difference_update({sym})
        cfg["status_hide"] = sorted(hide)
        save_cfg()
        asyncio.create_task(answer())
        return await edit_now()
    if data.startswith("dt"):                  # mo / dong bang chi tiet tung acc cua 1 coin
        sym = data[3:]
        det = set(live.get("detail") or set())
        det.symmetric_difference_update({sym})
        live["detail"] = det
        asyncio.create_task(answer())
        return await edit_now()
    if data.startswith("ps:"):                 # chon position cho Close Order / Edit TP & SL / Order Template
        live["sel"] = data[3:] or None
        if live.get("menu") == "tpl":
            asyncio.create_task(tpl_info_show(live["chat"] or cfg["bot_owner_id"], bool(live["sel"])))
        return await kb_answer(answer)
    if data.startswith("m:"):                  # mo / dong cac hang nut phu
        want, cur = data[2:], live.get("menu")
        if want not in ("close", "tpsl", "tp", "sl", "tpl", "trail"):
            return await answer()
        if want == "tpsl":
            live["menu"] = None if cur in ("tpsl", "tp", "sl") else "tpsl"
        elif want in ("close", "tpl", "trail"):
            live["menu"] = None if cur == want else want
        else:                                  # Edit TP / Edit SL trong menu Edit TP & SL
            live["menu"] = "tpsl" if cur == want else want
        if want in ("close", "tpsl", "tpl", "trail") and live["menu"] == want:
            live["sel"] = None                 # mo menu moi -> chon lai position
        if (live["menu"] == "tpl") != (cur == "tpl"):      # mo / dong Order Template -> hien / xoa bang mo ta
            asyncio.create_task(tpl_info_show(live["chat"] or cfg["bot_owner_id"], live["menu"] == "tpl"))
        live["confirm"] = None
        drop_inputs(live["chat"] or cfg["bot_owner_id"])     # roi menu -> xoa tin hoi dang treo
        return await kb_answer(answer)
    if data == "ctr" or data.startswith("tr:"):   # Trailing Stop
        sym = sel_sym()
        if not sym:
            return await answer("Chọn position trước", True)
        chat = live["chat"] or cfg["bot_owner_id"]
        drop_inputs(chat, keep="ctr" if data == "ctr" else None)
        if data == "ctr":
            live["menu"] = None
            asyncio.create_task(kb_answer(answer))
            return await trail_ask(chat, sym)
        try:
            rate = int(data[3:])
        except ValueError:
            return await answer()
        if rate and rate not in TRAIL_PCTS:
            return await answer()
        if not rate:
            asyncio.create_task(answer("Đang gỡ Trailing Stop…"))
            log(f"🧹 Gỡ Trailing Stop {sym} (nút dưới /status)")
            msg = await trail_remove(sym)
            live["menu"] = None
            live_refresh_now()
            send(chat, msg)
            return
        asyncio.create_task(answer(f"Đang đặt Trailing Stop {rate}%…"))
        return await trail_apply(chat, sym, rate)
    if data == "ctp":                          # Edit TP & SL -> Enter custom TP-SL
        sym = sel_sym()
        if not sym:
            return await answer("Chọn position trước", True)
        live["menu"] = None
        drop_inputs(live["chat"] or cfg["bot_owner_id"], keep="ctp")
        asyncio.create_task(kb_answer(answer))
        return await ctp_ask(live["chat"] or cfg["bot_owner_id"], sym)
    if data.startswith(("tp:", "sl:")):
        kind, _, val = data.partition(":")
        if not val.isdigit() or int(val) not in (0,) + tuple(TPSL_PCTS):
            return await answer()
        if not sel_sym():
            return await answer("Chọn position trước", True)
        if int(val):
            await answer(f"Đang đặt {kind.upper()} {val}% từ entry…")
            log(f"🎯 Đặt {kind.upper()} {val}% từ entry (nút dưới /status)")
        else:
            await answer(f"Đang gỡ {kind.upper()}…")
            log(f"🧹 Gỡ {kind.upper()} (nút dưới /status)")
        sym = sel_sym()
        if not sym:
            return await answer("Chọn position trước", True)
        msg = await set_tpsl_all(kind, int(val), sym)
        live["menu"] = "tpsl"
        live.update(png_sym=None)              # ve lai chart voi vach TP/SL moi
        live_refresh_now()
        send(live["chat"] or cfg["bot_owner_id"], msg)
        return
    kind, _, val = data.partition(":")
    try:
        pct = int(val)
    except ValueError:
        return await answer()
    if pct not in CLOSE_PCTS:
        return await answer()
    if kind in ("cp", "ok"):                   # bam % la dong ngay, khong hoi xac nhan (gia chay nhanh)
        sym = sel_sym()
        if not sym:
            return await answer("Chọn position trước", True)
        live["confirm"] = None
        live["menu"] = None
        t0 = time.time()
        log(f"✂️ Đóng {pct}% {sym} (nút dưới /status)")
        asyncio.create_task(answer(f"Đang đóng {pct}% {coin_of(sym)}…"))
        if pct == 100:
            send_rich(live["chat"] or cfg["bot_owner_id"], *(await close_all(sym, t0)))
            live_refresh_now()
            return
        msg = await close_partial(pct, sym, t0)
        live_refresh_now()
        send(live["chat"] or cfg["bot_owner_id"], "✂️ " + msg)

REFRESH_CHOICES = (1, 3, 5, 10)
SLOW_CHOICES = (10, 30, 60)
FAST_FOR = 3600            # sua nhanh trong 1 gio sau lan mo lenh gan nhat


def slow_s():
    try:
        v = int(float(cfg.get("refresh_slow") or 10))
    except (TypeError, ValueError):
        v = 10
    return v if v in SLOW_CHOICES else 10


def refresh_s():
    """Nhip tu cap nhat chung cho moi noi dung tu sua (/status, Bar v1, chart 1m) — chon trong /setting."""
    try:
        v = int(float(cfg.get("refresh") or 3))
    except (TypeError, ValueError):
        v = 3
    return v if v in REFRESH_CHOICES else 3
LIVE_BEAT = 60         # so lieu khong doi van sua moi 60s de thay gio cap nhat


def live_sig():
    return (json.dumps([status_blocks(), live_kb()], ensure_ascii=False)
            + f"|{live.get('png_v', 0) if live.get('pngs') else 0}|{live_view()}|{photo_paused()}|{sorted(live.get('detail') or [])}|{live.get('sel')}")


def view_buttons():
    """3 nut chon kieu hien thi tren 1 dong, kieu dang chon co dau ✅."""
    v = live_view()
    return [{"text": ("✅ " if v == k else "⬜ ") + t, "callback_data": f"v:{k}"}
            for k, t in (("c1", "1m 📊"), ("hb", "Bar v1"), ("hb2", "Bar v2"))]




def live_every():
    """Nhip sua tin /status: theo /setting khi dang dung; tu cham lai khi lau khong thao tac
    (sua tin lien tuc ca ngay de bi Telegram khoa bot hang gio)."""
    if not has_pos():
        return None                            # khong co position -> khong tu sua (chi sua khi so lieu doi)
    base = live_base()
    if time.time() < live.get("every_until", 0):
        base = max(base, live.get("every", base))
    return base


def live_base():
    """Nhip theo /setting: nhip nhanh trong 1 gio sau lan mo lenh gan nhat, sau do nhip cham."""
    fast = time.time() - float(cfg.get("live_opened") or 0) < FAST_FOR
    return refresh_s() if fast else slow_s()


def live_limited():
    """Dang phai sua cham hon cai dat vi Telegram vua gioi han toc do sua tin (429)?"""
    return time.time() < live.get("every_until", 0) and live.get("every", 0) > live_base()


def status_every():
    """Nhip hoi Bybit so du + position: 3s; 1s khi tin /status dang tu sua 1s/lan (de so lieu doi kip moi giay)."""
    return 1 if (live.get("mid") and live_every() == 1) else 3


def live_stamp():
    e = live_every() if live.get("mid") else refresh_s()
    tail = f" · {e}s/lần" if e and live.get("mid") else ""
    if tail and live_limited():
        tail += f" (Telegram giới hạn tới {datetime.fromtimestamp(live['every_until']).strftime('%H:%M')})"
    return f"Last Update: {datetime.now().strftime('%H:%M:%S')}{tail}"


def live_stop(why=""):
    if live["mid"] and why:
        log(f"Dừng tự cập nhật tin /status: {why}")
    live.update(chat=None, mid=None)
    if cfg.get("live_msg"):
        cfg["live_msg"] = None
        save_cfg()


async def tg_delete(chat, mids):
    """Xoa cac tin trong chat (tin cua bot va tin lenh ban go). -> True neu xoa duoc het."""
    mids = sorted({int(x) for x in mids if x})
    if not mids or not chat:
        return True
    r = await bot_api("deleteMessages", _quiet=True, chat_id=chat, message_ids=mids[:100])
    if r.get("ok"):
        return True
    ok = True
    for x in mids:                     # Bot API cu chua co deleteMessages -> xoa tung tin
        r = await bot_api("deleteMessage", _quiet=True, chat_id=chat, message_id=x)
        ok = ok and bool(r.get("ok"))
    return ok


def track_new(key, chat, *mids, also_old=()):
    """Bat dau nhom tin moi cho lenh key (/status, /per, /update, /start...) va xoa nhom tin cu cua lenh do."""
    tr = cfg.setdefault("msg_track", {})
    old = tr.get(key) or {}
    tr[key] = {"chat": str(chat), "mids": [int(m) for m in mids if m]}
    save_cfg()
    gone = [m for m in (old.get("mids") or []) + list(also_old) if m and int(m) not in tr[key]["mids"]]
    if gone:
        asyncio.create_task(tg_delete(old.get("chat") or str(chat), gone))


def track_add(key, chat, *mids):
    tr = cfg.setdefault("msg_track", {})
    g = tr.setdefault(key, {"chat": str(chat), "mids": []})
    g["mids"] += [int(m) for m in mids if m]
    save_cfg()


def drop_inputs(chat, keep=None):
    """Bam sang nut khac -> xoa tin hoi dang treo (Custom Trailing / Custom TP-SL / Close Custom Size) va huy o nhap."""
    for k, groups in (("ctr", ("ctr",)), ("ctp", ("ctp", "ctp_confirm")), ("cc", ("cc",)),
                      ("tr_pending", ("tr_confirm",))):
        if k == keep:
            continue
        live.pop(k, None)
        if k == "ctp":
            live.pop("ctp_pending", None)
        for g in groups:
            if (cfg.get("msg_track") or {}).get(g, {}).get("mids"):
                track_new(g, chat)


def clear_prompts(chat):
    """Gui /status moi -> xoa cac tin hoi / canh bao / bang template dang treo va huy o nhap dang cho."""
    for k in ("ctp", "cc", "ctr", "ctp_pending", "tpl_pending", "tr_pending"):
        live.pop(k, None)
    for g in ("ctp", "ctp_confirm", "cc", "ctr", "wsc", "tpl_confirm", "tpl_info", "tr_confirm"):
        if (cfg.get("msg_track") or {}).get(g, {}).get("mids"):
            track_new(g, chat)


async def start_live(chat, user_mid=None):
    old = (live["chat"], live["mid"], live["rich"])
    clear_prompts(chat)
    live_stop()
    live["confirm"] = None
    live["menu"] = None
    live["detail"] = set()                     # mac dinh: gon, an bang tung acc
    live["sel"] = None
    live.update(pngs=None, png_sym=None)
    mid, rich = await _send_rich(chat, status_text() + "\n" + live_stamp(), status_blocks(stamp=live_stamp()), live_kb(),
                                 rebuild=lambda: (status_blocks(stamp=live_stamp()), live_kb()))
    if mid:
        live.update(chat=chat, mid=mid, rich=rich, t=time.time(), wait=0.0, photo_fail=0, photo_off_until=0, start=time.time(),
                    sig=json.dumps([status_blocks(), live_kb()], ensure_ascii=False) + "|0")   # "|0": chua kem bieu do
        cfg["live_msg"] = [chat, mid, rich]
        save_cfg()
        track_new("status", chat, mid, user_mid, also_old=[old[1]] if str(old[0]) == str(chat) else [])
    elif old[1]:                       # khong gui duoc tin moi -> giu tin cu, danh dau da ngung
        asyncio.create_task(live_edit(*old, final=True))


async def live_edit(chat, mid, rich, final=False):
    stamp = "⏹ Đã ngừng cập nhật — xem tin /status mới hơn" if final else live_stamp()
    p = {"chat_id": chat, "message_id": mid}
    kb = None if final else live_kb()
    if kb:
        p["reply_markup"] = kb             # sua tin ma khong gui kem thi Telegram xoa mat nut
    pngs = None if final else live.get("pngs")
    if rich and pngs and not photo_paused():        # kem Health Bar / nen 1m tren bang cua tung coin
        names = {sym: f"c{i}" for i, sym in enumerate(pngs)}
        files = {names[sym]: im for sym, im in pngs.items()}
        photos = {sym: f"attach://{n}" for sym, n in names.items()}
        blocks = status_blocks(stamp=stamp, photos=photos)
        btn = botst.get("rich_buttons") is not False
        f = {"chat_id": str(chat), "message_id": str(mid), "rich_message": {"blocks": blocks}}
        if kb:
            f["reply_markup"] = kb
        r = await bot_form("editMessageText", f, files)
        desc = str(r.get("description") or "")
        if not r.get("ok") and "detail" in desc.lower() and botst.get("rich_details") is not False:
            botst["rich_details"] = False      # Telegram chua co block details -> quay ve bang day du
            log(f"/status: Telegram không nhận khối thu gọn ({desc[:100]}) — hiện bảng đầy đủ")
            blocks, kb = status_blocks(stamp=stamp, photos=photos), live_kb()
            f["rich_message"] = {"blocks": blocks}
            if kb:
                f["reply_markup"] = kb
            r = await bot_form("editMessageText", f, files)
            desc = str(r.get("description") or "")
        if btn and not r.get("ok") and "button" in desc.lower():
            botst["rich_buttons"] = False      # Telegram chua nhan nut trong rich message -> dua 2 nut xuong ban phim
            log(f"/status: Telegram không nhận nút trong tin ({desc[:100]}) — chuyển 2 nút xuống dưới tin")
            kb, blocks = live_kb(), status_blocks(stamp=stamp, photos=photos)   # dung lai bang khong co nut trong tin
            f["rich_message"] = {"blocks": blocks}
            if kb:
                f["reply_markup"] = kb
            r = await bot_form("editMessageText", f, files)
            desc = str(r.get("description") or "")
        if r.get("ok") or "not modified" in desc:
            live["photo_fail"] = 0
            return r
        if _net_err(desc) or "Too Many Requests" in desc or "retry after" in desc.lower():
            return r
        # Telegram tu choi anh lan nay: KHONG tat han — tam sua tin khong kem anh, roi thu lai (30s, 60s, ... toi da 5 phut)
        n = live.get("photo_fail", 0) + 1
        live["photo_fail"] = n
        live["photo_off_until"] = time.time() + min(300, 30 * 2 ** (n - 1))
        log(f"/status: Telegram không nhận ảnh trong tin ({desc[:100]}) — tạm ẩn ảnh, thử lại sau {min(300, 30 * 2 ** (n - 1))}s")
    if rich:
        p["rich_message"] = {"blocks": status_blocks(stamp=stamp)}
        r = await bot_api("editMessageText", _quiet=True, **p)
        desc = str(r.get("description") or "")
        if not r.get("ok") and "style" in desc.lower() and botst.get("chip_style") is not False:
            botst["chip_style"] = False
            log(f"/status: Telegram không nhận màu nút ({desc[:100]}) — hiện số không màu")
            p["rich_message"] = {"blocks": status_blocks(stamp=stamp)}
            r = await bot_api("editMessageText", _quiet=True, **p)
            desc = str(r.get("description") or "")
        if not r.get("ok") and "button" in desc.lower() and botst.get("rich_buttons") is not False:
            botst["rich_buttons"] = False
            log(f"/status: Telegram không nhận nút trong tin ({desc[:100]}) — chuyển nút xuống dưới tin")
            p["rich_message"] = {"blocks": status_blocks(stamp=stamp)}
            if not final:
                p["reply_markup"] = live_kb() or {"inline_keyboard": []}
            r = await bot_api("editMessageText", _quiet=True, **p)
            desc = str(r.get("description") or "")
        if not r.get("ok") and "detail" in desc.lower() and botst.get("rich_details") is not False:
            botst["rich_details"] = False
            log(f"/status: Telegram không nhận khối thu gọn ({desc[:100]}) — hiện bảng đầy đủ")
            p["rich_message"] = {"blocks": status_blocks(stamp=stamp)}
            if not final:
                p["reply_markup"] = live_kb() or {"inline_keyboard": []}
            r = await bot_api("editMessageText", _quiet=True, **p)
        return r
    else:
        p["text"] = (status_text() + "\n" + stamp)[:4000]
    return await bot_api("editMessageText", _quiet=True, **p)


async def live_loop():
    lm = cfg.get("live_msg")
    if lm:                             # tiep tuc sau khi tool khoi dong lai / update
        live.update(chat=lm[0], mid=lm[1], rich=bool(lm[2]), start=time.time())
    while True:
        await asyncio.sleep(0.2 if refresh_s() == 1 else 1)
        try:
            if not live["mid"] or not cfg["bot_token"]:
                continue
            now = time.time()
            every = live_every()
            if now < live["wait"] or now - live["t"] < (every or 30):
                continue
            if live.get("confirm") and live["confirm"][1] < now:
                live["confirm"] = None     # het han xac nhan -> tra lai hang nut %
            if busy["n"] and live.get("pngs"):
                continue                   # dang vao/dong lenh: khong tai anh len luc nay
            sig = live_sig()
            if sig == live["sig"] and (every is None or now - live["t"] < LIVE_BEAT):
                continue                       # khong co position: chi sua khi co gi thay doi
            async with live_lock():
                if live_sig() != sig:      # nut vua bam doi tin trong luc cho -> tinh lai
                    sig = live_sig()
                t_edit = time.time()
                r = await live_edit(live["chat"], live["mid"], live["rich"])
            desc = str(r.get("description") or "")
            live_note(r, "auto")
            if r.get("ok") or "not modified" in desc:
                live.update(sig=sig, t=t_edit if every == 1 else time.time())
            elif "Too Many Requests" in desc or "retry after" in desc.lower():
                wait = float((r.get("parameters") or {}).get("retry_after") or 10)
                live["wait"] = time.time() + wait + 1
                live["every"] = min(60, max(live.get("every", refresh_s()) * 2, 15))   # sau do sua cham lai 1 tieng
                live["every_until"] = time.time() + wait + 3600
                log(f"/status: Telegram giới hạn tốc độ sửa tin — chờ {wait:.0f}s, sau đó sửa {live['every']:.0f}s/lần trong 1 tiếng")
            elif _net_err(desc):
                live["wait"] = time.time() + 5
            else:                      # tin da bi xoa / khong sua duoc nua
                live_stop(desc[:100])
        except Exception as e:
            log(f"live status: {type(e).__name__}: {e}")


def send_rich(chat, text, blocks):
    asyncio.create_task(_send_rich(chat, text, blocks))


# --- Nhat ky balance (de ve bieu do trong /per) ---
BAL_LOG = os.path.join(DATA_DIR, "balance_log.csv")
BAL_EVERY = 300            # ghi 5 phut 1 lan
bal_hist = []              # [(unix_ts, total balance trung binh cua cac acc)]


def load_balance_log():
    bal_hist.clear()
    try:
        cutoff = time.time() - 45 * 86400
        dropped = 0
        with open(BAL_LOG, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    t, v = line.strip().split(",")[:2]
                    if float(t) >= cutoff:
                        bal_hist.append((float(t), float(v)))
                    else:
                        dropped += 1
                except Exception:
                    continue
        if dropped > 2000:             # don dong cu hon 45 ngay (file khong phinh mai khi chay 24/7)
            tmp = BAL_LOG + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                f.writelines(f"{t:.0f},{v:.4f}\n" for t, v in bal_hist)
            os.replace(tmp, BAL_LOG)
    except FileNotFoundError:
        pass
    except Exception as e:
        log(f"Không đọc được balance_log.csv: {e}")


def record_balance():
    """Goi moi vong status: ghi trung binh total balance neu MOI acc deu vua co so lieu tot."""
    if not clients or (bal_hist and time.time() - bal_hist[-1][0] < BAL_EVERY):
        return
    vals = []
    for c in clients:
        st = status.get(c.name) or {}
        if st.get("error") or st.get("equity") is None or time.time() - st.get("t", 0) > 15:
            return                     # thieu 1 acc -> bo qua de duong bieu do khong bi tut gia
        vals.append(st["equity"])
    pt = (time.time(), sum(vals) / len(vals))
    bal_hist.append(pt)
    try:
        with open(BAL_LOG, "a", encoding="utf-8") as f:
            f.write(f"{pt[0]:.0f},{pt[1]:.4f}\n")
    except Exception as e:
        log(f"Không ghi được balance_log.csv: {e}")


CHART_RESET = {"id": 1, "sym": "BLESSUSDT"}      # 1.38.0: bieu do /per tinh lai tu truoc lenh BLESS (01/12/2026)


async def chart_reset_once():
    """Chay 1 lan sau khi len 1.38.0: dat moc bieu do = 10 phut truoc luc position BLESS gan nhat bat dau
    (khong tim thay lenh BLESS trong 36 gio qua -> 0h hom nay)."""
    if cfg.get("chart_reset_id") == CHART_RESET["id"]:
        return
    start = None
    for _ in range(6):
        await asyncio.sleep(8)
        if not clients:
            continue
        try:
            _, st = await sym_events(CHART_RESET["sym"])
            start = (st - time_offset) / 1000 if st else None
            break
        except Exception as e:
            log(f"Biểu đồ /per: chưa lấy được lịch sử {coin_of(CHART_RESET['sym'])} ({type(e).__name__}: {str(e)[:60]}) — thử lại")
    if start and time.time() - start < 36 * 3600:
        cf, why = start - 600, f"10 phút trước lệnh {coin_of(CHART_RESET['sym'])} lúc {datetime.fromtimestamp(start).strftime('%H:%M %d/%m')}"
    else:
        cf = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
        why = f"không thấy lệnh {coin_of(CHART_RESET['sym'])} trong 36 giờ qua — lấy 0h hôm nay"
    cfg["chart_from"], cfg["chart_reset_id"] = cf, CHART_RESET["id"]
    save_cfg()
    msg = f"📈 Biểu đồ /per đã tính lại từ {datetime.fromtimestamp(cf).strftime('%H:%M %d/%m')} ({why})"
    log(msg)
    await notify(msg)


# --- /resetper: tinh lai /per tu 1 moc moi (vd sang thang moi). KHONG xoa du lieu cu: chi doi moc, co the khoi phuc ---
PER_RESET_TTL = 600        # nut xac nhan het han sau 10 phut


def per_from():
    """Moc reset /per (unix giay) | 0 = chua reset."""
    try:
        return float(cfg.get("per_from") or 0)
    except (TypeError, ValueError):
        return 0.0


def per_from_txt(t=None):
    return datetime.fromtimestamp(t if t is not None else per_from()).strftime("%H:%M %d/%m/%Y")


def per_reset_backup():
    """Chep balance_log.csv -> balance_log-YYYYmmdd-HHMMSS.csv (giu nguyen lich su balance truoc reset). -> ten file | ''"""
    if not os.path.exists(BAL_LOG):
        return ""
    dst = BAL_LOG[:-4] + datetime.now().strftime("-%Y%m%d-%H%M%S") + ".csv"
    with open(BAL_LOG, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    return os.path.basename(dst)


def per_reset_snapshot():
    """Ghi ngay 1 diem balance tai moc reset (neu moi acc vua co so lieu) -> bieu do bat dau dung tu moc. -> balance | None"""
    vals = []
    for c in clients:
        st = status.get(c.name) or {}
        if st.get("error") or st.get("equity") is None or time.time() - st.get("t", 0) > 15:
            return None
        vals.append(st["equity"])
    if not vals:
        return None
    pt = (time.time(), sum(vals) / len(vals))
    bal_hist.append(pt)
    try:
        with open(BAL_LOG, "a", encoding="utf-8") as f:
            f.write(f"{pt[0]:.0f},{pt[1]:.4f}\n")
    except Exception as e:
        log(f"Không ghi được balance_log.csv: {e}")
    return pt[1]


def per_reset_do():
    """-> (moc moi, ten file sao luu, balance TB luc reset | None)"""
    try:
        bk = per_reset_backup()
    except Exception as e:
        bk = ""
        log(f"⚠️ Reset /per: không sao lưu được balance_log.csv ({type(e).__name__}: {str(e)[:80]})")
    now = time.time()
    hist = list(cfg.get("per_resets") or [])
    hist.append({"from": per_from(), "t": now, "backup": bk})
    cfg["per_resets"] = hist[-20:]
    cfg["per_from"] = now
    save_cfg()
    _per_cache.clear()
    return now, bk, per_reset_snapshot()


def per_reset_undo():
    """Bo lan reset gan nhat, quay ve moc truoc do. -> ban ghi lan reset vua bo | None"""
    hist = list(cfg.get("per_resets") or [])
    if not hist:
        return None
    last = hist.pop()
    cfg["per_from"] = float(last.get("from") or 0)
    cfg["per_resets"] = hist
    save_cfg()
    _per_cache.clear()
    return last


def per_reset_balance():
    """Balance TB mỗi acc lúc reset -> bây giờ (lấy từ nhật ký balance). -> chuỗi | ''"""
    pf = per_from()
    pts = [(t, v) for t, v in bal_hist if t >= pf]
    if not pf or not pts:
        return ""
    a, b = pts[0][1], pts[-1][1]
    pct = f" ({(b - a) / a * 100:+.2f}%)" if a else ""
    return f"Balance TB mỗi acc từ reset: {a:.2f} → {b:.2f} = {dot(b - a)} {b - a:+.2f} USDT{pct}"


def per_reset_ask():
    """/resetper -> (tin hoi xac nhan, ban phim)"""
    L = ["♻️ Reset /per — bắt đầu tính lại từ đầu"]
    if per_from():
        L.append(f"Hiện /per đang tính từ lần reset trước: {per_from_txt()}.")
    L += [f"Mốc mới sẽ là lúc bạn bấm nút (bây giờ là {datetime.now().strftime('%H:%M %d/%m/%Y')}).",
          "Sau khi reset, /per (1 day, This week, This Month, Position History) chỉ tính các lệnh đóng SAU mốc này, "
          "và biểu đồ balance vẽ lại từ mốc này.",
          "Không xoá gì: lịch sử lệnh vẫn nằm trên sàn, balance_log.csv được sao lưu trước khi reset, "
          "và bấm /resetper → ↩️ để quay về mốc cũ bất cứ lúc nào."]
    rows = [[{"text": "✅ Reset từ bây giờ", "callback_data": f"pr:go:{int(time.time())}"},
             {"text": "✖️ Huỷ", "callback_data": "pr:x"}]]
    if cfg.get("per_resets"):
        prev = float(cfg["per_resets"][-1].get("from") or 0)
        rows.append([{"text": "↩️ Quay về mốc cũ (" + (per_from_txt(prev)[:11] if prev else "chưa reset") + ")",
                      "callback_data": "pr:undo"}])
    return "\n".join(L), {"inline_keyboard": rows}


async def per_reset_send(chat, umid=None):
    text, kb = per_reset_ask()
    rm, _ = await _send(chat, text, kb)
    track_new("resetper", chat, rm, umid)


async def per_reset_cb(cq, data, answer):
    """Nut duoi tin /resetper: pr:go:<luc hoi> | pr:x | pr:undo"""
    msg = cq.get("message") or {}
    chat = (msg.get("chat") or {}).get("id") or cfg["bot_owner_id"]
    mid = msg.get("message_id")

    async def show(text):
        await bot_api("editMessageText", _quiet=True, chat_id=chat, message_id=mid, text=text)
    if data == "pr:x":
        await answer("Đã huỷ")
        return await show("✖️ Đã huỷ reset /per — không có gì thay đổi.")
    if data.startswith("pr:go:"):
        try:
            asked = int(data[6:])
        except ValueError:
            asked = 0
        if per_from() >= asked:                # da reset tu tin nay roi (bam 2 lan)
            return await answer("Đã reset rồi")
        if time.time() - asked > PER_RESET_TTL:
            await answer("Hết hạn — gõ lại /resetper", True)
            return await show(f"⌛ Tin xác nhận đã hết hạn ({PER_RESET_TTL // 60} phút) — gõ lại /resetper nếu vẫn muốn reset.")
        t, bk, v = per_reset_do()
        log(f"♻️ Reset /per: tính lại từ {per_from_txt(t)}" + (f" (sao lưu {bk})" if bk else ""))
        await answer("Đã reset /per")
        L = [f"✅ Đã reset /per — tính lại từ {per_from_txt(t)}."]
        if v is not None:
            L.append(f"Balance TB mỗi acc lúc reset: {v:.2f} USDT.")
        L.append("Biểu đồ sẽ có thêm điểm mới 5 phút/lần.")
        if bk:
            L.append(f"Lịch sử balance cũ đã sao lưu: {bk}")
        L.append("Muốn quay lại như trước: /resetper → ↩️")
        await show("\n".join(L))
        asyncio.create_task(per_send(chat, "m"))
        return
    if data == "pr:undo":
        last = per_reset_undo()
        if not last:
            await answer("Không còn lần reset nào để quay lại", True)
            return await show("ℹ️ Không còn lần reset nào để quay lại.")
        log(f"↩️ Reset /per: bỏ lần reset {per_from_txt(float(last.get('t') or 0))}")
        await answer("Đã quay về mốc cũ")
        now_txt = f"tính từ {per_from_txt()}" if per_from() else "tính như chưa từng reset"
        await show(f"↩️ Đã bỏ lần reset lúc {per_from_txt(float(last.get('t') or 0))} — /per giờ {now_txt}.")
        asyncio.create_task(per_send(chat, "m"))
        return
    return await answer()


# --- /rename: doi ten 1 acc o MOI noi tool luu ten acc. API key, lich su tren san, balance_log.csv giu nguyen ---
RENAME_TTL = 600           # nut xac nhan het han sau 10 phut
ACC_NAME_RE = r"[A-Za-z0-9_-]{1,16}"
rename_wait = {}           # id nut -> (ten cu, ten moi, luc hoi): ten cu co the dai / co ky tu la (dat tu web) nen khong nhet vao nut


def acc_find(name):
    """Ten go tu Telegram -> ten dung trong config (khop dung, hoac khong phan biet hoa / thuong neu chi khop 1 acc) | None"""
    names = [str(a.get("name") or "") for a in cfg["accounts"]]
    if name in names:
        return name
    m = [n for n in names if n.lower() == str(name).lower()]
    return m[0] if len(m) == 1 else None


def rename_problem(old, new):
    """-> (ten acc dung | None, ly do khong doi duoc | '')"""
    real = acc_find(old)
    if real is None:
        return None, f"Không có acc tên '{old}'. Xem tên các acc bằng /keys."
    if not re.fullmatch(ACC_NAME_RE, new or ""):
        return real, "Tên mới chỉ gồm chữ, số, _ hoặc - (tối đa 16 ký tự, không dấu cách)."
    if new == real:
        return real, f"Acc này đã tên là {real} rồi."
    if any(str(a.get("name") or "").lower() == new.lower() and a.get("name") != real for a in cfg["accounts"]):
        return real, f"Tên {new} đã có acc khác dùng — chọn tên khác."
    if busy["n"]:
        return real, "Đang có lệnh vào / đóng — đợi xong rồi đổi tên."
    return real, ""


def _rename_refs(old, new):
    """Doi ten acc trong moi du lieu tool luu theo ten acc (tru danh sach acc + client). -> so muc da doi"""
    n = 0
    plans = cfg.get("plans") or {}                 # Order Template / Trailing: "acc:SYM", "trail:acc:SYM", {"acc": ...}
    for k in list(plans):
        pl = plans[k]
        nk = k
        if k.startswith(old + ":"):
            nk = new + k[len(old):]
        elif k.startswith("trail:" + old + ":"):
            nk = "trail:" + new + k[len("trail:" + old):]
        hit = isinstance(pl, dict) and pl.get("acc") == old
        if hit:
            pl["acc"] = new
        if nk != k:
            plans[nk] = plans.pop(k)
        n += bool(hit or nk != k)
    for key in ("tpsl_live", "tpsl_hist"):         # TP / SL tung acc (cho Position History): "acc:SYM"
        d = cfg.get(key) or {}
        for k in [k for k in d if k.startswith(old + ":")]:
            d[new + k[len(old):]] = d.pop(k)
            n += 1
    lk = cfg.get("lev_known") or {}                # don bay da biet: "acc|SYM"
    for k in [k for k in lk if k.startswith(old + "|")]:
        lk[new + k[len(old):]] = lk.pop(k)
        n += 1
    for b in ((cfg.get("realized") or {}).get("by") or {}).values():   # Realized theo coin: danh sach acc
        if old in (b.get("accs") or []):
            b["accs"] = [new if a == old else a for a in b["accs"]]
            n += 1
    for d in (status, margin_mode, ws_trade, pos_dirty):    # bo nho dang chay: ten acc -> ...
        if old in d:
            d[new] = d.pop(old)
    if old in hedge_accs:
        hedge_accs.discard(old)
        hedge_accs.add(new)
    for d in (lev_cache, _per_cache):                       # (ten acc, ...) -> ...
        for k in [k for k in d if isinstance(k, tuple) and k and k[0] == old]:
            d[(new,) + k[1:]] = d.pop(k)
    for k in [k for k in _watch_seen if k[0] == old]:      # lenh dong da bao (khong bao lai)
        _watch_seen.discard(k)
        _watch_seen.add((new,) + k[1:])
    return n


def rename_many(pairs, accounts=True):
    """Doi ten nhieu acc 1 luc [(cu, moi)] (qua ten tam -> doi cheo A<->B van dung). -> so muc du lieu da doi"""
    pairs = [(o, w) for o, w in pairs if o and w and o != w]
    tmp = [(o, f"\x00rn{i}", w) for i, (o, w) in enumerate(pairs)]
    n = 0
    for step in ((o, t) for o, t, _ in tmp), ((t, w) for _, t, w in tmp):
        for a, b in list(step):
            if accounts:
                for x in cfg["accounts"]:
                    if x.get("name") == a:
                        x["name"] = b
            for c in clients:                  # doi ngay tren client dang chay (giu ket noi, lenh dang theo doi)
                if c.name == a:
                    c.name = b
            n += _rename_refs(a, b)
    return n


def acc_rename(old, new):
    n = rename_many([(old, new)])
    save_cfg()
    live_refresh_now()
    return n


def rename_ask(old, new):
    """/rename cu moi (da kiem tra) -> (tin hoi xac nhan, ban phim)"""
    text = (f"✏️ Đổi tên acc {old} → {new}?\n"
            f"Sau khi đổi, mọi chỗ trong bot dùng tên {new}: /keys, /status, /per (cả số liệu và Position History đã có), "
            "Order Template / Trailing đang chạy, TP/SL đã ghi cho Position History, báo cáo đóng lệnh.\n"
            "Không đổi gì trên sàn: API key, position, lệnh đang chờ giữ nguyên.")
    rid = f"{int(time.time())}{len(rename_wait) % 100:02d}"
    for k in [k for k, v in rename_wait.items() if time.time() - v[2] > RENAME_TTL * 3]:
        rename_wait.pop(k)
    rename_wait[rid] = (old, new, time.time())
    kb = {"inline_keyboard": [[{"text": f"✅ Đổi thành {new}", "callback_data": f"rn:go:{rid}"},
                               {"text": "✖️ Huỷ", "callback_data": "rn:x"}]]}
    return text, kb


def rename_usage():
    names = ", ".join(str(a.get("name")) for a in cfg["accounts"]) or "chưa có acc nào"
    return f"Cách dùng: /rename tên-cũ tên-mới — vd /rename Acc1 sub1\nAcc hiện có: {names}"


async def rename_send(chat, args, umid=None):
    if len(args) != 2:
        return send(chat, rename_usage())
    real, why = rename_problem(args[0], args[1])
    if why:
        return send(chat, f"⚠️ Chưa đổi. {why}")
    text, kb = rename_ask(real, args[1])
    rm, _ = await _send(chat, text, kb)
    track_new("rename", chat, rm, umid)


async def rename_cb(cq, data, answer):
    """Nut duoi tin /rename: rn:go:<id> | rn:x"""
    msg = cq.get("message") or {}
    chat = (msg.get("chat") or {}).get("id") or cfg["bot_owner_id"]
    mid = msg.get("message_id")

    async def show(text):
        await bot_api("editMessageText", _quiet=True, chat_id=chat, message_id=mid, text=text)
    if data == "rn:x":
        await answer("Đã huỷ")
        return await show("✖️ Đã huỷ đổi tên — không có gì thay đổi.")
    w = rename_wait.get(data[6:]) if data.startswith("rn:go:") else None
    if not w:
        await answer("Hết hạn — gõ lại /rename", True)
        return await show("⌛ Tin xác nhận đã hết hạn (bot vừa khởi động lại hoặc quá 10 phút) — gõ lại /rename nếu vẫn muốn đổi.")
    old, new, asked = w
    names = [a.get("name") for a in cfg["accounts"]]
    if new in names and old not in names:
        await answer("Đã đổi rồi")
        return await show(f"✅ Đã đổi tên {old} → {new}.")
    if time.time() - asked > RENAME_TTL:
        await answer("Hết hạn — gõ lại /rename", True)
        return await show(f"⌛ Tin xác nhận đã hết hạn ({RENAME_TTL // 60} phút) — gõ lại /rename {old} {new} nếu vẫn muốn đổi.")
    if old not in names:
        await answer("Không còn acc này", True)
        return await show(f"⚠️ Chưa đổi. Không còn acc tên '{old}'.")
    real, why = rename_problem(old, new)
    if why:
        await answer("Chưa đổi", True)
        return await show(f"⚠️ Chưa đổi. {why}")
    n = acc_rename(old, new)
    log(f"✏️ Đổi tên acc {old} → {new} ({n} mục dữ liệu) (từ Telegram)")
    await answer(f"Đã đổi thành {new}")
    await show(f"✅ Đã đổi tên {old} → {new}.\n\n" + keys_text())


# Font 5x7 cho chu so va vai ky tu, de ve nhan truc ma khong can thu vien ngoai
_FONT = {
    "0": "01110 10001 10011 10101 11001 10001 01110", "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00010 00100 01000 11111", "3": "11110 00001 00001 01110 00001 00001 11110",
    "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "00110 01000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00010 01100",
    ".": "00000 00000 00000 00000 00000 01100 01100", ":": "00000 01100 01100 00000 01100 01100 00000",
    "/": "00001 00001 00010 00100 01000 10000 10000", "-": "00000 00000 00000 11111 00000 00000 00000",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}


def nice_axis(lo, hi, n=4):
    """Truc doc so tron: -> (duoi, tren, buoc) voi buoc thuoc 1 / 2 / 2.5 / 5 x 10^k, ~n khoang (vd 205..384 -> 200, 400, 50)."""
    span = max(abs(hi) * 0.01, 0.4)          # bien do toi thieu: balance gan nhu dung yen -> duong nam ngang
    if hi - lo < span:
        mid = (hi + lo) / 2
        lo, hi = mid - span / 2, mid + span / 2
    hi += (hi - lo) * 0.06                   # chua cho phia tren cho nhan gia tri hien tai
    best = None
    for k in (n, n + 1, n + 2):              # chon buoc de duong bieu do chiem nhieu chieu cao nhat
        raw = (hi - lo) / k
        mag = 10 ** math.floor(math.log10(raw))
        step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw * 0.999)
        a, b = math.floor(lo / step + 1e-9) * step, math.ceil(hi / step - 1e-9) * step
        if best is None or b - a < (best[1] - best[0]) * 0.999:
            best = (a, b, step)
    return best


def render_chart(points, ticks, W=900, H=420):
    """points = [(ts, value)] tang dan theo ts; ticks = [(ts, nhan)] cho truc ngang. -> bytes PNG"""
    L, R, T, Bm = 104, 24, 22, 46            # le trai/phai/tren/duoi
    buf = bytearray(b"\xff" * (W * H * 3))

    def px(x, y, col):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            buf[i:i + 3] = col

    def hline(x0, x1, y, col):
        for x in range(x0, x1 + 1):
            px(x, y, col)

    def vline(x, y0, y1, col):
        for y in range(y0, y1 + 1):
            px(x, y, col)

    def text(x, y, s, col, sc=2):
        for ch in s:
            g = _FONT.get(ch, _FONT[" "]).split()
            for r, row in enumerate(g):
                for c, bit in enumerate(row):
                    if bit == "1":
                        for dy in range(sc):
                            for dx in range(sc):
                                px(x + c * sc + dx, y + r * sc + dy, col)
            x += 6 * sc

    def tw(s, sc=2):
        return len(s) * 6 * sc

    GRID, AXIS, TXT, LINE, FILL = b"\xe6\xe9\xee", b"\x9a\xa3\xaf", b"\x4a\x52\x5e", b"\x2f\x7f\xe0", b"\xe6\xf0\xfc"
    t0, t1 = ticks[0][0], ticks[-1][0]
    vals = [v for _, v in points]
    lo, hi, step = nice_axis(min(vals), max(vals))       # moc truc doc la so tron (200, 250, 300...)
    X = lambda t: L + int((t - t0) / (t1 - t0) * (W - L - R))
    Y = lambda v: T + int((hi - v) / (hi - lo) * (H - T - Bm))
    dec = 0 if abs(step - round(step)) < 1e-9 else (1 if abs(step * 10 - round(step * 10)) < 1e-9 else 2)
    for k in range(int(round((hi - lo) / step)) + 1):    # luoi ngang + nhan truc doc
        v = lo + step * k
        y = Y(v)
        hline(L, W - R, y, GRID)
        lab = f"{v:.{dec}f}"
        text(L - 10 - tw(lab), y - 7, lab, TXT)
    for ts, lab in ticks:                    # luoi doc + nhan truc ngang
        x = X(ts)
        vline(x, T, H - Bm, GRID)
        text(min(max(x - tw(lab) // 2, 2), W - tw(lab) - 2), H - Bm + 12, lab, TXT)
    hline(L, W - R, H - Bm, AXIS)
    vline(L, T, H - Bm, AXIS)
    pts = [(X(t), Y(v)) for t, v in points if t0 <= t <= t1]
    base = H - Bm - 1
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):         # to nhe phan duoi duong
        for x in range(xa, max(xb, xa + 1)):
            y = ya + (yb - ya) * (x - xa) // max(xb - xa, 1)
            for yy in range(y + 2, base + 1):
                i = (yy * W + x) * 3
                if buf[i:i + 3] == b"\xff\xff\xff":
                    buf[i:i + 3] = FILL
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):         # duong line day 3px
        n = max(abs(xb - xa), abs(yb - ya), 1)
        for k in range(n + 1):
            x, y = xa + (xb - xa) * k // n, ya + (yb - ya) * k // n
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    px(x + dx, y + dy, LINE)
    if pts:                                  # cham tron o diem cuoi + gia tri hien tai
        xe, ye = pts[-1]
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                if dx * dx + dy * dy <= 16:
                    px(xe + dx, ye + dy, LINE)
        lab = f"{points[-1][1]:.2f}"
        text(min(max(xe - tw(lab) - 8, L + 4), W - R - tw(lab)), max(ye - 22, T + 2), lab, LINE)

    raw = b"".join(b"\x00" + bytes(buf[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))


def chart_for(kind):
    """-> (png | None, ghi chu). 1 day / history: 24h, moc 4 gio. Week / month: moc theo ngay."""
    now = datetime.now()
    if kind in ("d", "h"):
        end = now.replace(minute=0, second=0, microsecond=0) + timedelta(hours=1)
        end += timedelta(hours=(-end.hour) % 4)                      # tron len moc 4 gio
        start = end - timedelta(hours=24)
        ticks = [(start + timedelta(hours=4 * i)) for i in range(7)]
        ticks = [(t.timestamp(), t.strftime("%H:%M")) for t in ticks]
    else:
        end = now.replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
        if kind == "w":
            start = end - timedelta(days=now.weekday() + 1)
            step = 1
        else:
            start = end.replace(day=1) if end.day != 1 else (end - timedelta(days=1)).replace(day=1)
            step = 5
        if per_from() > start.timestamp():   # /resetper: truc ngang bat dau tu ngay reset
            start = datetime.fromtimestamp(per_from()).replace(hour=0, minute=0, second=0, microsecond=0)
        days = max((end - start).days, 1)
        ts = [start + timedelta(days=i) for i in range(0, days + 1, step)]
        if ts[-1] != end:
            ts.append(end)
        ticks = [(t.timestamp(), t.strftime("%d/%m")) for t in ts]
    cf = max(float(cfg.get("chart_from") or 0), per_from())   # moc tinh lai bieu do (bo du lieu truoc do; /resetper)
    hist = [(t, v) for t, v in bal_hist if t >= cf]
    pts = [(t, v) for t, v in hist if ticks[0][0] <= t <= ticks[-1][0]]
    if len(pts) > 450:                       # gop bot diem cho nhe
        k = len(pts) // 400 + 1
        pts = [(sum(t for t, _ in pts[i:i + k]) / len(pts[i:i + k]), sum(v for _, v in pts[i:i + k]) / len(pts[i:i + k]))
               for i in range(0, len(pts), k)]
    if len(pts) < 2:
        since = datetime.fromtimestamp(hist[0][0]).strftime("%d/%m %H:%M") if hist else "bây giờ"
        return None, f"Biểu đồ: chưa đủ dữ liệu (ghi 5 phút/lần từ {since})"
    since = datetime.fromtimestamp(hist[0][0]).strftime("%d/%m %H:%M")
    rb = per_reset_balance()
    return render_chart(pts, ticks), f"Biểu đồ: balance TB mỗi acc, từ {since}" + (f" · {rb}" if rb else "")


# --- /status: bieu do nen 1 phut cua coin dang co position ---
_FONT.update({
    "A": "01110 10001 10001 11111 10001 10001 10001", "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110", "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111", "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "01110 00100 00100 00100 00100 00100 01110", "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001", "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001", "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110", "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101", "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110", "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 10101 01010", "X": "10001 10001 01010 00100 01010 10001 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100", "Z": "11111 00001 00010 00100 01000 10000 11111",
})
CHART_EVERY = 15           # giay giua 2 lan lay nen 1m + ve lai
CHART_BARS = 60            # so nen 1 phut tren bieu do
C_UP, C_DOWN, C_ENTRY = b"\x26\xa6\x9a", b"\xef\x53\x50", b"\x2f\x7f\xe0"
C_TP, C_SL = b"\x1b\x8a\x5a", b"\xd6\x3b\x3b"


def price_dec(symbol):
    """So chu so sau dau cham khi in gia: gia >= 1 -> 2; gia nho -> theo buoc gia cua san."""
    try:
        return min(8, max(2, -instruments[symbol]["tick"].as_tuple().exponent))
    except Exception:
        return 4


def render_candles(candles, marks, title, dec=2, W=900, H=480):
    """candles = [(ts, o, h, l, c)] tang dan; marks = [(nhan, gia, mau)] -> bytes PNG"""
    L, R, T, Bm = 14, 124, 44, 40
    buf = bytearray(b"\xff" * (W * H * 3))

    def px(x, y, col):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            buf[i:i + 3] = col

    def rect(x0, y0, x1, y1, col):
        x0, x1 = max(0, x0), min(W - 1, x1)
        for y in range(max(0, y0), min(H - 1, y1) + 1):
            i = (y * W + x0) * 3
            buf[i:i + (x1 - x0 + 1) * 3] = col * (x1 - x0 + 1)

    def text(x, y, s, col, sc=2):
        for ch in s:
            g = _FONT.get(ch, _FONT[" "]).split()
            for r, row in enumerate(g):
                for c, bit in enumerate(row):
                    if bit == "1":
                        rect(x + c * sc, y + r * sc, x + c * sc + sc - 1, y + r * sc + sc - 1, col)
            x += 6 * sc

    tw = lambda s, sc=2: len(s) * 6 * sc
    pl = lambda v: f"{v:.2f}" if abs(v) >= 1 else f"{v:.{dec}f}"
    GRID, AXIS, TXT, WHITE = b"\xee\xf0\xf3", b"\x9a\xa3\xaf", b"\x4a\x52\x5e", b"\xff\xff\xff"
    lo, hi = min(c[3] for c in candles), max(c[2] for c in candles)
    span0 = max(hi - lo, abs(hi) * 0.001)
    for _, v, _ in marks:                    # vach Entry/TP/SL chi keo rong truc khi nam gan vung gia
        if lo - span0 * 1.5 <= v <= hi + span0 * 1.5:
            lo, hi = min(lo, v), max(hi, v)
    pad = max(hi - lo, abs(hi) * 0.001) * 0.08
    lo, hi = lo - pad, hi + pad
    pw, ph = W - L - R, H - T - Bm
    Y = lambda v: T + int((hi - v) / (hi - lo) * ph)
    slot = pw / max(len(candles), 1)
    bw = max(2, int(slot * 0.62))
    X = lambda i: L + int(slot * i + slot / 2)
    for k in range(5):                       # luoi ngang + gia ben phai
        v = lo + (hi - lo) * k / 4
        rect(L, Y(v), W - R, Y(v), GRID)
        text(W - R + 10, Y(v) - 7, pl(v), TXT)
    for i, c in enumerate(candles):          # luoi doc + gio moi 15 phut
        d = datetime.fromtimestamp(c[0])
        if d.minute % 15 == 0:
            rect(X(i), T, X(i), H - Bm, GRID)
            lab = d.strftime("%H:%M")
            text(min(max(X(i) - tw(lab) // 2, 2), W - R - tw(lab)), H - Bm + 12, lab, TXT)
    rect(L, H - Bm, W - R, H - Bm, AXIS)
    rect(W - R, T, W - R, H - Bm, AXIS)
    for i, (_, o, h, l, c) in enumerate(candles):
        col = C_UP if c >= o else C_DOWN
        x = X(i)
        rect(x, Y(h), x + 1, Y(l), col)                                 # rau nen
        ya, yb = sorted((Y(o), Y(c)))
        rect(x - bw // 2 + 1, ya, x - bw // 2 + bw, max(yb, ya + 1), col)   # than nen
    tags = [(lab, v, col) for lab, v, col in marks if lo <= v <= hi]
    last = candles[-1][4]
    tags.append(("", last, C_UP if last >= candles[-1][1] else C_DOWN))
    for lab, v, col in tags:
        y = Y(v)
        if lab:
            for x in range(L, W - R, 10):    # duong gach ngang
                rect(x, y, x + 5, y + 1, col)
            text(L + 6, y - 18 if y - 18 > T else y + 6, lab, col)
        rect(W - R + 1, y - 10, W - 2, y + 10, col)                     # nhan gia tren truc
        text(W - R + 10, y - 7, pl(v), WHITE)
    text(L + 2, 14, title, TXT)
    raw = b"".join(b"\x00" + bytes(buf[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))


_FONT.update({
    "+": "00000 00100 00100 11111 00100 00100 00000", "%": "11001 11010 00010 00100 01000 01011 10011",
    "(": "00010 00100 01000 01000 01000 00100 00010", ")": "01000 00100 00010 00010 00010 00100 01000",
})
_SKULL = ["..XXXXXXX..", ".XXXXXXXXX.", "XXXXXXXXXXX", "XX...X...XX", "XX...X...XX", "XXXXXXXXXXX",
          ".XXXX.XXXX.", "..XXXXXXX..", "..X.X.X.X..", "..XXXXXXX.."]
HB_RED, HB_GREEN, HB_BLUE = b"\xe5\x39\x35", b"\x2e\xb8\x5c", b"\x2f\x7f\xe0"


def render_health(tg, price, W=900, H=210):
    """Thanh mau: trai = SL (dau lau), phai = TP (co dich). Lo -> phan to do tu entry chay ve SL;
    lai -> phan to xanh tu entry chay ve TP. -> bytes PNG"""
    buf = bytearray(b"\xff" * (W * H * 3))

    def rect(x0, y0, x1, y1, col):
        x0, x1 = max(0, int(x0)), min(W - 1, int(x1))
        for y in range(max(0, int(y0)), min(H - 1, int(y1)) + 1):
            if x1 >= x0:
                i = (y * W + x0) * 3
                buf[i:i + (x1 - x0 + 1) * 3] = col * (x1 - x0 + 1)

    def text(x, y, s_, col, sc=3):
        for ch in s_:
            g = _FONT.get(ch, _FONT[" "]).split()
            for r, row in enumerate(g):
                for c, bit in enumerate(row):
                    if bit == "1":
                        rect(x + c * sc, y + r * sc, x + c * sc + sc - 1, y + r * sc + sc - 1, col)
            x += 6 * sc

    tw = lambda s_, sc=3: len(s_) * 6 * sc - sc
    dec = price_dec(tg["symbol"])
    pl = lambda v: f"{v:.2f}" if abs(v) >= 1 else f"{v:.{dec}f}"
    INK, MUTED, OUT = b"\x2b\x31\x3a", b"\x7a\x83\x8f", b"\x3a\x40\x4a"
    side, entry = tg["side"], tg["entry"]
    d = 1 if side == "Buy" else -1
    tp, sl = tg.get("tp"), tg.get("sl")
    far = max(entry * 0.02, abs(price - entry) * 1.25)
    if not tp and not sl:
        tp_v, sl_v = entry + d * far, entry - d * far
    else:
        tp_v = tp or entry + d * abs(entry - sl)
        sl_v = sl or entry - d * abs(tp - entry)
    span = (tp_v - sl_v) or 1e-12
    frac = lambda v: min(1.0, max(0.0, (v - sl_v) / span))      # 0 = SL, 1 = TP (dung cho ca Long va Short)
    BX0, BX1, BY0, BY1 = 92, W - 92, 96, 150
    X = lambda f: BX0 + int(f * (BX1 - BX0))
    xe, xp = X(frac(entry)), X(frac(price))
    up = (price - entry) * d >= 0
    col = HB_GREEN if up else HB_RED
    pct = (price / entry - 1) * 100 * d if entry else 0.0
    # dong tieu de: coin, chieu, gia hien tai, % so voi entry
    title = f"{coin_of(tg['symbol'])} {side_vn(side).upper()}   NOW {pl(price)}   {pct:+.2f}%"
    text((W - tw(title)) // 2, 14, title, col)
    # than thanh: vien + nen trang + phan to mau tu entry toi gia hien tai
    rect(BX0 - 3, BY0 - 3, BX1 + 3, BY1 + 3, OUT)
    rect(BX0, BY0, BX1, BY1, b"\xff\xff\xff")
    rect(min(xe, xp), BY0, max(xe, xp), BY1, col)
    rect(xp - 2, BY0 - 8, xp + 2, BY1 + 8, INK)                  # vach gia hien tai
    for y in range(BY0 - 10, BY1 + 11, 8):                        # vach entry (gach doan)
        rect(xe - 1, y, xe + 1, y + 4, HB_BLUE)
    # bieu tuong 2 dau: dau lau (SL) va co dich (TP)
    sc, sy = 6, (BY0 + BY1) // 2 - 30
    for r, row in enumerate(_SKULL):
        for c, ch in enumerate(row):
            if ch == "X":
                rect(14 + c * sc, sy + r * sc, 14 + c * sc + sc - 1, sy + r * sc + sc - 1, INK)
    fx = BX1 + 18
    rect(fx, sy - 4, fx + 4, sy + 66, INK)                        # can co
    for r in range(4):
        for c in range(4):
            rect(fx + 5 + c * 13, sy - 4 + r * 11, fx + 5 + c * 13 + 12, sy - 4 + r * 11 + 10,
                 INK if (r + c) % 2 == 0 else b"\xff\xff\xff")
    rect(fx + 5, sy - 4, fx + 57, sy - 4, INK); rect(fx + 5, sy + 39, fx + 57, sy + 39, INK); rect(fx + 57, sy - 4, fx + 57, sy + 39, INK)

    # nhan gia (tren) va ten (duoi); nhan entry tranh de len 2 nhan dau
    def labels(y, left, mid, right, cl, cm, cr):
        lw, mw, rw = tw(left), tw(mid), tw(right)
        lx, rx = max(4, BX0 - lw // 2), min(W - 4 - rw, BX1 - rw // 2)
        mx = min(max(xe - mw // 2, lx + lw + 28), rx - mw - 28)
        text(lx, y, left, cl); text(rx, y, right, cr)
        if lx + lw + 28 <= mx and mx + mw + 28 <= rx:
            text(mx, y, mid, cm)
    labels(BY0 - 40, pl(sl) if sl else "NONE", pl(entry), pl(tp) if tp else "NONE", HB_RED, HB_BLUE, HB_GREEN)
    labels(BY1 + 22, "SL", "ENTRY", "TP", MUTED, MUTED, MUTED)
    raw = b"".join(b"\x00" + bytes(buf[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))


def chart_target():
    """Coin co tong size lon nhat (giu cho cac cho chi can 1 coin). -> dict | None"""
    t = chart_targets()
    return t[0] if t else None


def chart_targets():
    """Moi coin dang mo 1 dict (tong cac acc), coin size lon nhat dung truoc."""
    agg = {}
    for c in clients:
        for p in (status.get(c.name) or {}).get("positions") or []:
            try:
                size = float(p["size"])
                a = agg.setdefault(p["symbol"], {"usd": 0.0, "qty": 0.0, "val": 0.0, "side": {}, "tp": [], "sl": [], "pnl": 0.0})
                a["usd"] += size * p["avg"]; a["qty"] += size; a["val"] += size * p["avg"]; a["pnl"] += p.get("pnl") or 0
                a["side"][p["side"]] = a["side"].get(p["side"], 0) + size * p["avg"]
                for k in ("tp", "sl"):
                    v = float(p.get(k) or 0)
                    if v > 0:
                        a[k].append(v)
            except Exception:
                continue
    avg = lambda xs: sum(xs) / len(xs) if xs else None
    out = []
    for sym, a in sorted(agg.items(), key=lambda kv: -kv[1]["usd"]):
        side = max(a["side"], key=a["side"].get)
        entry = a["val"] / a["qty"] if a["qty"] else None
        est = entry + a["pnl"] / a["qty"] * (1 if side == "Buy" else -1) if entry else None
        out.append({"symbol": sym, "side": side, "entry": entry, "tp": avg(a["tp"]), "sl": avg(a["sl"]), "est": est,
                    "usd": a["usd"]})
    return out


def chart_png(tg, candles):
    dec = price_dec(tg["symbol"])
    pl = lambda v: f"{v:.2f}" if abs(v) >= 1 else f"{v:.{dec}f}"
    marks, title = [], f"{tg['symbol']} 1M  {side_vn(tg['side']).upper()}"
    for lab, key, col in (("ENTRY", "entry", C_ENTRY), ("TP", "tp", C_TP), ("SL", "sl", C_SL)):
        if tg.get(key):
            marks.append((lab, tg[key], col))
            title += f"  {lab} {pl(tg[key])}"
    return render_candles(candles, marks, title, dec)


async def fetch_candles(symbol):
    r = await asyncio.wait_for(public_client().req("GET", "/v5/market/kline", {
        "category": "linear", "symbol": symbol, "interval": "1", "limit": str(CHART_BARS)}, auth=False), 8)
    rows = sorted((r.get("result") or {}).get("list") or [], key=lambda x: int(x[0]))
    return [(int(x[0]) / 1000, float(x[1]), float(x[2]), float(x[3]), float(x[4])) for x in rows]


VIEWS = (("c1", "1m 📊"), ("hb", "Bar v1"), ("hb2", "Bar v2"), ("hb3", "Bar v3"))


def live_view():
    v = cfg.get("view") or "hb2"             # chon trong /setting, nho lai sau khi khoi dong lai
    return v if v in dict(VIEWS) else "hb2"


def cur_price(tg):
    if time.time() - prices["t"] <= PRICE_MAX_AGE and tg["symbol"] in prices["map"]:
        return float(prices["map"][tg["symbol"]])
    return tg.get("est") or tg["entry"]


def set_pngs(pngs, key):
    if pngs != live.get("pngs"):
        live.update(pngs=pngs, png_v=live.get("png_v", 0) + 1)
    live["png_sym"] = key


async def render_one(tg):
    """1 anh cho 1 coin: Health Bar (anh) hoac chart nen 1m. Health Bar v2 la chu -> khong can anh."""
    if live_view() in ("hb2", "hb3"):
        return None
    if live_view() == "hb":
        return await asyncio.to_thread(render_health, tg, cur_price(tg))
    candles = await fetch_candles(tg["symbol"])
    if len(candles) < 2:
        return (live.get("pngs") or {}).get(tg["symbol"])
    px = cur_price(tg)
    t, o, h, l, _ = candles[-1]              # nen cuoi theo gia moi nhat
    candles[-1] = (t, o, max(h, px), min(l, px), px)
    return await asyncio.to_thread(chart_png, tg, candles)


async def render_view(tgs):
    """Ve anh cho moi coin dang mo (moi coin 1 Health Bar / 1 chart nen)."""
    if isinstance(tgs, dict):
        tgs = [tgs]
    imgs = await asyncio.gather(*(render_one(tg) for tg in tgs), return_exceptions=True)
    old = live.get("pngs") or {}
    pngs = {}
    for tg, im in zip(tgs, imgs):
        if isinstance(im, Exception):
            log(f"chart /status {tg['symbol']}: {type(im).__name__}: {str(im)[:80]}")
            im = old.get(tg["symbol"])
        if im:
            pngs[tg["symbol"]] = im
    set_pngs(pngs, (live_view(), tuple(t["symbol"] for t in tgs)))


async def chart_loop():
    """Giu san anh (Health Bar hoac nen 1m) cho tin /status dang tu cap nhat. Het position -> bo anh."""
    nxt = 0.0
    while True:
        await asyncio.sleep(1)
        try:
            on = live["mid"] and live["rich"] and cfg["bot_token"]
            tgs = [t for t in (chart_targets() if on else []) if t.get("entry")] if live_view() in ("c1", "hb") else []
            if not tgs:
                if live.get("pngs"):
                    live.update(pngs=None, png_sym=None, png_v=live.get("png_v", 0) + 1)
                nxt = 0.0
                continue
            now = time.time()
            key = (live_view(), tuple(t["symbol"] for t in tgs))
            if busy["n"] or (now < nxt and live.get("png_sym") == key):
                continue                     # dang vao/dong lenh -> nhuong duong
            nxt = now + 5                    # loi thi 5 giay sau thu lai
            await render_view(tgs)
            nxt = time.time() + max(3, refresh_s())
        except Exception as e:
            log(f"chart /status: {type(e).__name__}: {str(e)[:100]}")
            nxt = time.time() + 10


# --- /per: performance + lich su position (lay tu lich su dong lenh cua Bybit) ---
PER_LABEL = {"d": "1 day", "w": "This week", "m": "This Month"}
_per_cache = {}            # (ten acc, start_ms) -> (luc lay, records)
WEEK_MS = 7 * 86400 * 1000


def per_start(kind):
    """Moc bat dau (ms, gio Bybit) + mo ta."""
    now = datetime.now()
    if kind == "d":
        t, desc = time.time() - 86400, "24 giờ qua"
    elif kind == "w":
        d0 = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
        t, desc = d0.timestamp(), f"từ thứ Hai {d0.strftime('%d/%m')}"
    else:
        d0 = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        t, desc = d0.timestamp(), f"từ {d0.strftime('%d/%m')}"
    if per_from() > t:                       # /resetper: chi tinh tu moc reset
        t, desc = per_from(), f"từ reset {per_from_txt()}"
    return int(t * 1000) + time_offset, desc


async def fetch_closed(c, start_ms):
    """Moi lan dong lenh cua 1 acc tu start_ms toi gio. Bybit chi cho hoi toi da 7 ngay moi lan."""
    key = (c.name, start_ms // 60000)
    hit = _per_cache.get(key)
    if hit and time.time() - hit[0] < 20:
        return hit[1]
    end = int(time.time() * 1000) + time_offset
    out, t = [], start_ms
    while t < end:
        e, cursor = min(t + WEEK_MS - 1000, end), ""
        for _ in range(10):                # toi da 1000 ban ghi moi tuan
            p = {"category": "linear", "startTime": str(t), "endTime": str(e), "limit": "100"}
            if cursor:
                p["cursor"] = cursor
            r = await c.req("GET", "/v5/position/closed-pnl", p)
            if r.get("retCode") != 0:
                raise RuntimeError(str(r.get("retMsg")))
            out += r["result"]["list"]
            cursor = r["result"].get("nextPageCursor") or ""
            if not cursor:
                break
        t = e + 1
    _per_cache[key] = (time.time(), out)
    return out


_REASON = {"CreateByTakeProfit": "🏁 TP", "CreateByPartialTakeProfit": "🏁 TP", "CreateByTrailingProfit": "🏁 TP",
           "CreateByStopLoss": "💀 SL", "CreateByPartialStopLoss": "💀 SL", "CreateByTrailingStop": "🧵 Trailing Stop",
           "CreateByClosing": "✋ Đóng tay", "CreateByUser": "✋ Đóng tay", "CreateByAdminClosing": "🏛 Sàn đóng",
           "CreateBySettle": "🏛 Sàn đóng"}


def reason_of(create_type, link):
    if str(link or "").startswith("bb"):
        return "🤖 Tool"
    ct = str(create_type or "")
    if ct in _REASON:
        return _REASON[ct]
    if "liq" in ct.lower() or "takeover" in ct.lower():
        return "☠️ Thanh lý"
    if "adl" in ct.lower():
        return "⚠️ ADL"
    return ct.replace("CreateBy", "") or "?"


_reason_cache = {}


async def order_reasons(c, ids, start_ms):
    """{orderId: ly do} — TP / SL / thanh ly / dong tay / tool — tu lich su lenh (toi da 7 ngay)."""
    out = {i: _reason_cache[i] for i in ids if i in _reason_cache}
    want = {i for i in ids if i and i not in out}
    if not want:
        return out
    now = int(time.time() * 1000) + time_offset
    p = {"category": "linear", "startTime": str(max(start_ms, now - WEEK_MS + 60000)), "endTime": str(now), "limit": "50"}
    for _ in range(4):
        r = await c.req("GET", "/v5/order/history", p)
        if r.get("retCode") != 0:
            break
        for o in r["result"]["list"]:
            if o.get("orderId") in want:
                out[o["orderId"]] = reason_of(o.get("createType"), o.get("orderLinkId"))
        cur = r["result"].get("nextPageCursor")
        if want <= set(out) or not cur:
            break
        p["cursor"] = cur
    for oid in list(want - set(out))[:6]:              # lenh cu hon -> hoi tung lenh
        r = await c.req("GET", "/v5/order/history", {"category": "linear", "orderId": oid})
        for o in (r.get("result") or {}).get("list") or []:
            out[oid] = reason_of(o.get("createType"), o.get("orderLinkId"))
    _reason_cache.update(out)
    if len(_reason_cache) > 3000:
        _reason_cache.clear()
    return out


def _rec(it):
    return {"symbol": it["symbol"], "oid": it.get("orderId"),
            "q": float(it.get("closedSize") or it.get("qty") or 0), "ev": float(it.get("cumEntryValue") or 0),
            "xv": float(it.get("cumExitValue") or 0), "lev": float(it.get("leverage") or 0) or 1.0, "side": "Buy" if it.get("side") == "Sell" else "Sell",   # lenh dong Sell = position Long
            "size": float(it.get("cumEntryValue") or 0),     # gia tri USDT cua phan da dong, tinh theo gia entry
            "pnl": float(it.get("closedPnl") or 0),
            "fee": float(it.get("openFee") or 0) + float(it.get("closeFee") or 0),
            "t": int(it.get("updatedTime") or it.get("createdTime") or 0)}


def per_kb(sel):
    row = [{"text": ("• " if sel == k else "") + v, "callback_data": f"pf:{k}"} for k, v in PER_LABEL.items()]
    rows = [row, [{"text": ("• " if sel == "h" else "") + "Position History", "callback_data": "ph"}]]
    return {"inline_keyboard": rows}


def per_view(kind, data, desc):
    """data = [(ten acc, records | Exception)] -> (ban chu, blocks)"""
    title = f"📈 Performance — {PER_LABEL[kind]}"
    T, R = [title + f" ({desc})"], []
    tn = tw = 0
    tp = tf = 0.0
    for name, recs in data:
        if isinstance(recs, Exception):
            T.append(f"{name}: ⚠️ {recs}")
            R.append([B(name), f"⚠️ {str(recs)[:60]}", "", ""])
            continue
        rs = [_rec(x) for x in recs]
        n, w = len(rs), sum(1 for x in rs if x["pnl"] > 0)
        pnl, fee = sum(x["pnl"] for x in rs), sum(x["fee"] for x in rs)
        tn, tw, tp, tf = tn + n, tw + w, tp + pnl, tf + fee
        wr = f"{w / n * 100:.0f}%" if n else "—"
        T.append(f"{name}: {n} lệnh | win {wr} | {dot(pnl)} {pnl:+.2f} USDT | fee {fee:.2f}")
        R.append([B(name), str(n), wr, B(f"{dot(pnl)}\u00a0{pnl:+.2f}")])
    wr = f"{tw / tn * 100:.0f}%" if tn else "—"
    T.append(f"Tổng: {tn} lệnh | win {wr} | {dot(tp)} {tp:+.2f} USDT | fee {tf:.2f}")
    R.append([B("Tổng"), B(str(tn)), B(wr), B(f"{dot(tp)}\u00a0{tp:+.2f}")])
    stamp = f"PnL đã gồm phí · USDT · Last Update: {datetime.now().strftime('%H:%M:%S')}"
    T.append(stamp)
    blocks = [r_head(title),
              r_table(["Acc", "Lệnh", "Win", "PnL"], R, [None, "right", "right", "right"]),
              r_foot(stamp)]
    return "\n".join(T), blocks


def history_view(data, limit=5, reasons=None, opened=None):
    """opened = cac lan dong dang mo chi tiet (bam ten lenh)."""
    """Gop cac lan dong cung coin, cung chieu, cung luc (trong 60s) cua moi acc thanh 1 dong."""
    recs, errs = [], []
    for name, rs in data:
        if isinstance(rs, Exception):
            errs.append(f"{name}: ⚠️ {str(rs)[:60]}")
        else:
            recs += [dict(_rec(x), acc=name) for x in rs]
    recs.sort(key=lambda x: x["t"])
    groups, cur = [], {}
    for x in recs:
        # 1 position = moi lan dong cua cung coin, cung chieu, tu luc mo toi luc dong het (TP / SL / dong tay o cac
        # acc vao cac thoi diem khac nhau). Acc dong tiep voi cung gia entry = dong tiep phan con lai cua position do;
        # acc da dong ma lai dong voi entry khac (hoac cach qua 2 ngay) = position moi.
        e = x["ev"] / x["q"] if x["q"] else 0
        g = cur.get((x["symbol"], x["side"]))
        if g is not None:
            last = g["last"].get(x["acc"])
            if x["t"] - g["t"] > 2 * 86400000 or (last is not None and abs(last - e) > max(last, e) * 1e-6):
                g = None
        if g is None:
            g = {"symbol": x["symbol"], "side": x["side"], "t0": x["t"], "t": x["t"], "size": 0.0, "pnl": 0.0, "fee": 0.0,
                 "accs": set(), "why": set(), "per": {}, "last": {}}
            groups.append(g)
            cur[(x["symbol"], x["side"])] = g
        g["t"] = x["t"]
        g["last"][x["acc"]] = e
        g["size"] += x["size"]; g["pnl"] += x["pnl"]; g["fee"] += x["fee"]; g["accs"].add(x["acc"])
        a = g["per"].setdefault(x["acc"], {"q": 0.0, "ev": 0.0, "xv": 0.0, "pnl": 0.0, "lev": x["lev"], "why": set(), "t": 0})
        a["q"] += x["q"]; a["ev"] += x["ev"]; a["xv"] += x["xv"]; a["pnl"] += x["pnl"]; a["t"] = x["t"]
        if reasons and reasons.get(x.get("oid")):
            g["why"].add(reasons[x["oid"]])
            a["why"].add(reasons[x["oid"]])
    groups = sorted(groups, key=lambda g: -g["t"])[:limit]
    title = "🧾 Position History"
    T, R = [title], []
    opened = opened or set()
    HEAD, AL = ["Position", "Size", "PnL"], [None, "right", "right"]
    blocks, seg = [r_head(title)], []

    def flush(first):
        if seg:
            blocks.append(r_table(HEAD, list(seg), AL, show_header=first))
            seg.clear()
    first = True
    for g in groups:
        when = datetime.fromtimestamp((g["t"] - time_offset) / 1000).strftime("%d/%m %H:%M")
        name = f"{side_vn(g['side'])} {g['symbol'][:-4] if g['symbol'].endswith('USDT') else g['symbol']}"
        who = f"{len(g['accs'])} acc" + (" · " + " / ".join(sorted(g["why"])) if g["why"] else "")
        key = f"{g['symbol']}:{int(g['t0'] // 1000)}"
        is_open = key in opened
        T.append(f"{name} ({when}, {who}) | size {g['size']:.2f} USDT | {dot(g['pnl'])} {g['pnl']:+.2f} USDT | fee {g['fee']:.2f}")
        btn = {"type": "button", "button": {"text": ("▾ " if is_open else "▸ ") + name, "callback_data": f"hx:{key}"}}
        R.append(1)
        seg.append([[btn, f"\n{when} · {who}"], f"{g['size']:.2f}", B(f"{dot(g['pnl'])}\u00a0{g['pnl']:+.2f}")])
        if is_open:                              # bang chi tiet tung acc ngay duoi dong nay
            flush(first); first = False
            D_ = []
            for acc in sorted(g["per"]):
                a = g["per"][acc]
                entry = a["ev"] / a["q"] if a["q"] else 0
                close = a["xv"] / a["q"] if a["q"] else 0
                margin = a["ev"] / a["lev"] if a["lev"] else a["ev"]
                roi = a["pnl"] / margin * 100 if margin else 0
                ts = tpsl_of(acc, g["symbol"], a["t"])
                setup = ""
                if ts:
                    src = str(ts.get("src") or "")
                    src = ("Lệnh " + src[1:]) if src.startswith("/") else src      # "/buy" -> Telegram bien thanh link lenh
                    setup = (f"\n{src}" if src else "") + \
                            f"\nTP {ts.get('tp') or '—'}\nSL {ts.get('sl') or '—'}"
                why = " / ".join(sorted(a["why"]))
                D_.append([[B(acc), f" x{a['lev']:g}{setup}"],
                           f"Entry {num(entry)}\nClose {num(close)}" + (f"\n{why}" if why else ""),
                           [B(f"{dot(a['pnl'])}\u00a0{a['pnl']:+.2f}"), f"\n{roi:+.2f}%"]])
            blocks.append(r_table(["Acc", f"{name} · giá", "PnL · ROI"], D_, [None, None, "right"]))
    flush(first)
    stamp = f"PnL đã gồm phí · ROI = PnL / ký quỹ · USDT · Last Update: {datetime.now().strftime('%H:%M:%S')}"
    empty = (f"Chưa có position nào được đóng từ lúc reset /per ({per_from_txt()})." if per_from()
             else "Chưa có position nào được đóng trong 30 ngày qua.")
    if not R:
        T.append(empty)
        blocks.append(r_par(empty))
    for e in errs:
        T.append(e)
        blocks.append(r_par(e))
    T.append(stamp)
    blocks.append(r_foot(stamp))
    return "\n".join(T), blocks


async def per_build(kind, opened=None):
    """kind: d / w / m / h -> (ban chu, blocks, ban phim, png bieu do | None)"""
    if not clients:
        return "Chưa cài sub account nào.", [r_par("Chưa cài sub account nào.")], per_kb(kind), None

    async def one(c, start):
        try:
            return c.name, await fetch_closed(c, start)
        except Exception as e:
            return c.name, e
    if kind == "h":
        now = int(time.time() * 1000) + time_offset
        pf_ms = int(per_from() * 1000) + time_offset if per_from() else 0     # /resetper: bo lenh dong truoc moc
        data = await asyncio.gather(*(one(c, max(now - WEEK_MS, pf_ms)) for c in clients))
        if sum(len(x[1]) for x in data if not isinstance(x[1], Exception)) < 5:
            data = await asyncio.gather(*(one(c, max(now - 30 * 86400 * 1000, pf_ms)) for c in clients))   # chua du 5 -> nhin xa hon

        async def why(c, recs):
            if isinstance(recs, Exception) or not recs:
                return {}
            recs = sorted(recs, key=lambda it: -int(it.get("updatedTime") or 0))[:12]
            try:
                return await order_reasons(c, [it.get("orderId") for it in recs], int(recs[-1].get("updatedTime") or 0) - 600000)
            except Exception:
                return {}
        rs = await asyncio.gather(*(why(c, recs) for c, (_, recs) in zip(clients, data)))
        text, blocks = history_view(data, reasons={k: v for d in rs for k, v in d.items()}, opened=opened)
    else:
        start, desc = per_start(kind)
        data = await asyncio.gather(*(one(c, start) for c in clients))
        text, blocks = per_view(kind, data, desc)
    png, note = await asyncio.to_thread(chart_for, kind)
    if blocks and blocks[-1].get("type") == "footer":      # gop chu thich bieu do vao cung 1 dong
        blocks[-1] = r_foot(blocks[-1]["text"] + " · " + note)
    else:
        blocks.append(r_foot(note))
    return text + "\n" + note, blocks, per_kb(kind), png


per_msgs = {}              # message_id cua bang -> {"mode": "inline"} | {"mode": "sep", "photo": message_id anh}
PHOTO_BLOCK = {"type": "photo", "photo": {"type": "photo", "media": "attach://chart"}}


async def bot_form(method, fields, files, _timeout=25):
    """Goi Bot API kem file (multipart)."""
    if not cfg["bot_token"]:
        return {}
    form = aiohttp.FormData()
    for k, v in fields.items():
        form.add_field(k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))
    for name, data in files.items():
        form.add_field(name, data, filename=name + ".png", content_type="image/png")
    try:
        async with tg_http.post(f"https://api.telegram.org/bot{cfg['bot_token']}/{method}", data=form,
                                timeout=aiohttp.ClientTimeout(total=_timeout, sock_connect=5)) as r:
            return await r.json()
    except Exception as e:
        return {"ok": False, "description": f"{type(e).__name__}: {str(e)[:100]}".rstrip(": ")}


def _net_err(desc):
    """Loi tam thoi (mang / may chu Telegram qua tai) -> lan sau thu lai, khong tat tinh nang."""
    d = desc.lower()
    return any(k in d for k in ("timeout", "connect", "disconnected", "bad gateway", "internal server error",
                                "service unavailable", "gateway", "server error", "payload", "reset by peer"))


def photo_paused():
    return time.time() < live.get("photo_off_until", 0)


async def per_send(chat, kind, user_mid=None):
    try:
        await _per_send(chat, kind, user_mid)
    except Exception as e:
        log(f"⚠️ /per lỗi: {type(e).__name__}: {str(e)[:150]}")
        send(chat, f"⚠️ /per lỗi: {type(e).__name__}: {str(e)[:150]}\nGửi lại /per sau vài giây; nếu vẫn lỗi, chụp tin này để nhờ sửa.")


async def _per_send(chat, kind, user_mid=None):
    text, blocks, kb, png = await per_build(kind)
    photo_mid = None
    if png and flood_wait() > 0:               # Telegram dang khoa gui anh / sua tin -> gui bang chu, khong kem bieu do
        log(f"/per: Telegram đang giới hạn ({flood_wait():.0f}s) — gửi bảng không kèm biểu đồ")
        png = None
        if blocks and blocks[-1].get("type") == "footer":
            blocks[-1] = r_foot(blocks[-1]["text"] + " · (tạm ẩn biểu đồ vì Telegram đang giới hạn bot)")
    if png:
        rich_on = cfg.get("widgets", True) and botst.get("rich") is not False
        if rich_on and botst.get("rich_photo") is not False:     # cach 1: anh nam ngay trong rich message
            fields = {"chat_id": str(chat), "reply_markup": kb, "rich_message": {"blocks": [blocks[0], PHOTO_BLOCK] + blocks[1:]}}
            r = await bot_form("sendRichMessage", fields, {"chart": png})
            for _ in range(2):                 # mang / Telegram qua tai -> thu lai, khong bo kieu anh trong tin
                d0 = str(r.get("description") or "")
                if r.get("ok") or not (_net_err(d0) or "Too Many Requests" in d0):
                    break
                await asyncio.sleep(min(10, float((r.get("parameters") or {}).get("retry_after") or 1.5)))
                r = await bot_form("sendRichMessage", fields, {"chart": png})
            if r.get("ok"):
                botst["rich_photo"] = True
                pm = (r.get("result") or {}).get("message_id")
                per_msgs[pm] = {"mode": "inline"}
                track_new("per", chat, pm, user_mid)
                return
            desc = str(r.get("description"))
            if "Too Many Requests" in desc:    # bi gioi han -> bo bieu do, gui bang chu ngay (khong gui them anh)
                log("/per: Telegram giới hạn gửi ảnh — gửi bảng không kèm biểu đồ")
                png = None
                await asyncio.sleep(1)
            else:
                log(f"/per: Telegram không nhận ảnh trong tin ({desc[:120]}) — gửi biểu đồ thành ảnh riêng phía trên bảng")
            if "photo" in desc.lower() and "block" in desc.lower():
                botst["rich_photo"] = False    # chi tat han khi Telegram noi ro khong ho tro anh trong rich message
        if png:
            r = await bot_form("sendPhoto", {"chat_id": str(chat)}, {"photo": png})   # cach 2: anh rieng, ngay tren bang
            if r.get("ok"):
                photo_mid = (r.get("result") or {}).get("message_id")
            else:
                log(f"⚠️ Không gửi được biểu đồ: {str(r.get('description'))[:100]}")
    mid, _ = await _send_rich(chat, text, blocks, kb)
    if not mid:
        log("⚠️ /per: không gửi được bảng — thử gửi bản chữ")
        mid, _ = await _send(chat, text[:4000], kb)
    if mid:
        per_msgs[mid] = {"mode": "sep", "photo": photo_mid}
    track_new("per", chat, mid, photo_mid, user_mid)
    while len(per_msgs) > 30:
        per_msgs.pop(next(iter(per_msgs)))


async def per_edit(chat, mid, kind):
    info0 = per_msgs.get(mid) or {}
    if kind != "h":
        info0.pop("open", None)
    text, blocks, kb, png = await per_build(kind, opened=info0.get("open"))
    info = per_msgs.get(mid) or {}
    if png and info.get("mode") == "inline":
        r = await bot_form("editMessageText", {"chat_id": str(chat), "message_id": str(mid), "reply_markup": kb,
                                               "rich_message": {"blocks": [blocks[0], PHOTO_BLOCK] + blocks[1:]}},
                           {"chart": png})
        if r.get("ok") or "not modified" in str(r.get("description")):
            return
        log(f"/per: không sửa được tin có ảnh ({str(r.get('description'))[:100]}) — sửa bảng không kèm biểu đồ")
    if png and info.get("photo"):
        r = await bot_form("editMessageMedia", {"chat_id": str(chat), "message_id": str(info["photo"]),
                                                "media": {"type": "photo", "media": "attach://chart"}}, {"chart": png})
        if not r.get("ok") and "not modified" not in str(r.get("description")):
            log(f"/per: không cập nhật được ảnh biểu đồ ({str(r.get('description'))[:100]})")
    r = {}
    if cfg.get("widgets", True) and botst.get("rich") is not False:
        r = await bot_api("editMessageText", _quiet=True, chat_id=chat, message_id=mid,
                          rich_message={"blocks": blocks}, reply_markup=kb)
    if not r.get("ok") and "not modified" not in str(r.get("description")):
        r = await bot_api("editMessageText", _quiet=True, chat_id=chat, message_id=mid, text=text[:4000], reply_markup=kb)
        if not r.get("ok") and "not modified" not in str(r.get("description")):
            log(f"⚠️ /per: không sửa được tin ({str(r.get('description'))[:100]})")


def send(chat, text):
    """Gui tin o nen: lenh tiep theo khong phai cho tin truoc gui xong."""
    asyncio.create_task(_send(chat, text))


async def notify(text):
    if cfg["bot_token"] and cfg["bot_owner_id"]:
        send(cfg["bot_owner_id"], text)


OM_TTL = 600              # nut Open Minimum Order het han sau 10 phut
om_used = set()            # tin da bam Open Minimum Order (chong bam 2 lan)


async def notify_order(text, opened, kb=None):
    """Tin bao vao lenh; neu co it nhat 1 acc vao duoc lenh -> gui tiep bang /status (tu cap nhat) ngay ben duoi."""
    if not (cfg["bot_token"] and cfg["bot_owner_id"]):
        return
    chat = cfg["bot_owner_id"]
    await _send(chat, text, kb)                # cho tin ket qua gui xong de bang /status nam ngay sau no
    if not opened:
        return
    try:
        await asyncio.sleep(0.8)               # cho Bybit ghi nhan position + TP/SL vua dat
        await asyncio.gather(*(refresh_one(c) for c in clients))
        cfg["live_opened"] = time.time()       # vua mo lenh -> /status sua nhanh trong 1 gio
        save_cfg()
        await start_live(chat)
    except Exception as e:
        log(f"⚠️ Không gửi được bảng /status sau lệnh: {type(e).__name__}: {str(e)[:100]}")


async def send_update_note():
    """Sau khi cap nhat / quay ve ban cu: gui change log, thu lai toi khi gui duoc (toi da ~2 phut)."""
    for _ in range(40):
        await asyncio.sleep(max(3, min(flood_wait(), 900)))
        note = cfg.get("update_note")
        if not note:
            return
        if not (cfg["bot_token"] and cfg["bot_owner_id"]):
            continue
        try:
            m_old = re.search(r"(\d+(?:\.\d+)+) →", note)
            if note.startswith("⬆️") and m_old:
                rm, _ = await _send_rich(cfg["bot_owner_id"],
                                         *changelog_msg(f"⬆️ Đã cập nhật v{m_old.group(1)} → v{VERSION}",
                                                        changelog_since(m_old.group(1))))
            else:
                rm, _ = await _send(cfg["bot_owner_id"], note)
            if rm:
                cfg["update_note"] = ""
                save_cfg()
                track_add("update", cfg["bot_owner_id"], rm)
                log(f"Đã gửi change log v{VERSION} qua bot")
                return
        except Exception as e:
            log(f"Gửi change log lỗi: {type(e).__name__}: {str(e)[:100]}")


def note_version_change():
    """Khoi dong voi ban khac lan chay truoc (vd server tu cap nhat tu GitHub, khong qua /update)
    -> bot gui change log nhu sau /update. Ghi lai ban dang chay vao config (ran_version)."""
    ran = str(cfg.get("ran_version") or "")
    if not ran and GIT_MODE:           # config cu chua co ran_version: lay ban truoc lan git reset gan nhat (auto-deploy)
        ok, src = git("show", "ORIG_HEAD:bybit_copy.py", timeout=15)
        m = re.search(r'^VERSION = "([^"]+)"', src, re.M) if ok else None
        ran = m.group(1) if m else ""
    if ran and ran != VERSION and not cfg.get("update_note"):
        if ver_key(ran) < ver_key(VERSION):
            cfg["update_note"] = f"⬆️ Đã cập nhật {ran} → {VERSION} ({'server tự cập nhật từ GitHub' if GIT_MODE else 'cài bản mới'})"
        else:
            cfg["update_note"] = f"↩️ Tool đang chạy bản {VERSION} (lần trước chạy bản {ran})"
        log(cfg["update_note"])
    cfg["ran_version"] = VERSION
    try:
        save_cfg()
    except Exception as e:
        log(f"⚠️ Không ghi được config.json ở {DATA_DIR}: {e}")


async def tg_keepalive():
    """Giu san 1 ket noi toi Telegram de tin tra loi khong phai mo ket noi moi."""
    while True:
        await asyncio.sleep(20)
        if cfg["bot_token"] and botst["ok"]:
            await bot_api("getMe", _timeout=6, _quiet=True)


FAST_CMDS = ("/buy", "/sell", "/buyall", "/sellall", "/close", "/buyb", "/sellb", "/closeb")
bot_q = None               # cac tin khac: xu ly lan luot theo thu tu nhan
order_gate = None          # cac lenh vao / dong chay lan luot voi nhau, nhung KHONG phai cho cac tin khac xu ly xong
bg_tasks = set()           # giu tham chieu toi cac viec chay nen quan trong (asyncio chi giu tham chieu yeu)


def spawn(coro):
    t = asyncio.create_task(coro)
    bg_tasks.add(t)
    t.add_done_callback(bg_tasks.discard)
    return t


def is_fast_update(u):
    """Tin nay la lenh vao / dong (bot: /buy /sell /buyall /sellall /close; kenh: 'm #coin ...')?"""
    txt = ((u.get("message") or {}).get("text") or "").strip()
    w = txt.split()[0:1]
    if w and w[0].split("@")[0].lower() in FAST_CMDS:
        return True
    if txt and not txt.startswith("/") and live.get("fill") and time.time() - live["fill"]["t"] < FILL_TTL:
        return True                        # phan con thieu cua lenh vao dang dien do
    cp = u.get("channel_post") or {}
    return bool(cp and parse_command(cp.get("text") or ""))


async def run_update(u):
    try:
        await handle_update(u)
    except Exception as e:
        log(f"⚠️ Lỗi xử lý lệnh bot: {type(e).__name__}: {e}")


async def run_fast_update(u):
    async with order_gate:
        await run_update(u)


async def bot_worker():
    while True:
        u = await bot_q.get()
        await run_update(u)


async def bot_loop():
    global bot_q, order_gate
    bot_q, order_gate = asyncio.Queue(), asyncio.Lock()
    spawn(bot_worker())
    offset = None
    fails = 0
    while True:
        try:
            if not cfg["bot_token"]:
                botst.update(ok=False, err="")
                await asyncio.sleep(3)
                continue
            p = {"timeout": 25, "allowed_updates": ["message", "channel_post", "callback_query"]}
            if offset:
                p["offset"] = offset
            r = await bot_api("getUpdates", _timeout=40, _quiet=True, **p)
            if not r.get("ok"):
                err = str(r.get("description") or "không kết nối được Telegram")
                if err != botst["err"]:
                    log(f"⚠️ Bot Telegram không nhận được lệnh: {err}")
                    if "conflict" in err.lower():
                        log("⚠️ Có 2 cửa sổ tool cùng chạy với 1 bot — tắt bớt 1 cửa sổ (chỉ để lại 1).")
                botst.update(ok=False, err=err)
                if any(x in err for x in ("Timeout", "Gateway", "Connect", "Disconnected", "Server", "502", "504")):
                    fails += 1
                    if fails % 3 == 0:         # loi mang lien tiep -> mo ket noi moi toi Telegram
                        log("🔄 Telegram chập chờn — mở lại kết nối tới Telegram")
                        tg_reconnect()
                await asyncio.sleep(3 if fails < 3 else 5)
                continue
            fails = 0
            if not botst["ok"] or botst["token"] != cfg["bot_token"]:
                me = await bot_api("getMe", _quiet=True)
                botst["name"] = "@" + str((me.get("result") or {}).get("username") or "?")
                botst["token"] = cfg["bot_token"]
                log(f"🤖 Bot Telegram đã kết nối: {botst['name']} — hãy nhắn lệnh cho đúng bot này")
                note = None                    # change log gui o send_update_note()
                if note and cfg["bot_owner_id"]:
                    m_old = re.search(r"(\d+(?:\.\d+)+) →", note)
                    if note.startswith("⬆️") and m_old:
                        rm, _ = await _send_rich(cfg["bot_owner_id"],
                                                 *changelog_msg(f"⬆️ Đã cập nhật v{m_old.group(1)} → v{VERSION}",
                                                                changelog_since(m_old.group(1))))
                    else:
                        rm, _ = await _send(cfg["bot_owner_id"], note)
                    track_add("update", cfg["bot_owner_id"], rm)
                    cfg["update_note"] = ""
                    save_cfg()
            botst.update(ok=True, err="", last=time.time())
            for u in r["result"]:
                offset = u["update_id"] + 1
                if is_fast_update(u):          # lenh vao / dong: chay NGAY, khong cho tin truoc do (/status, nut bam...) xu ly xong
                    spawn(run_fast_update(u))
                else:
                    bot_q.put_nowait(u)
        except Exception as e:
            log(f"⚠️ bot loop: {type(e).__name__}: {e}")
            await asyncio.sleep(3)


# ----------------------------------------------------------------------------
# Lenh chay o CA 2 bot (/buyb /sellb /closeb): BabyBB (Bybit) va BBB (Binance) chay tren cung 1 may,
# noi voi nhau qua 127.0.0.1 (khong ra Internet), moi lenh ky HMAC bang PAIR_SECRET chung.
# Bat bang bien moi truong: PAIR_LISTEN=127.0.0.1:cong_cua_bot_nay  PAIR_PEER=127.0.0.1:cong_bot_kia
# PAIR_SECRET=chuoi_bi_mat (>= 16 ky tu, giong nhau o 2 bot) hoac PAIR_SECRET_FILE=duong_dan. Khong dat -> tat.
# ----------------------------------------------------------------------------
PAIR_CMDS = {"/buyb": "/buy", "/sellb": "/sell", "/closeb": "/close"}
PAIR_SELF = "BabyBB"
PAIR_OTHER = "BBB"
PAIR_TIMEOUT = 45          # cho bot kia bao ket qua toi da 45s (lenh van chay tiep ben do neu lau hon)
PAIR_MAX_AGE = 30          # lenh noi 2 bot cu hon 30s -> bo (chong gui lai)
pair_cap = contextvars.ContextVar("pair_cap", default=None)    # bot kia gui lenh -> ghi lai tin ket qua dau tien
pair_seen = {}


def pair_addr(v):
    """'127.0.0.1:47101' -> ('127.0.0.1', 47101). Chi nhan dia chi trong cung may."""
    host, _, port = str(v or "").strip().rpartition(":")
    host = host.strip("[]") or "127.0.0.1"
    if host not in ("127.0.0.1", "localhost", "::1"):
        return None
    try:
        port = int(port)
    except ValueError:
        return None
    return (host, port) if 0 < port < 65536 else None


def pair_secret():
    s = os.environ.get("PAIR_SECRET", "").strip()
    f = os.environ.get("PAIR_SECRET_FILE", "").strip()
    if not s and f:
        try:
            with open(f, encoding="utf-8") as fh:
                s = fh.read().strip()
        except OSError:
            s = ""
    return s.encode() if len(s) >= 16 else b""


def pair_conf():
    return pair_addr(os.environ.get("PAIR_LISTEN")), pair_addr(os.environ.get("PAIR_PEER")), pair_secret()


def pair_sign(secret, *parts):
    return hmac.new(secret, "\n".join(str(p) for p in parts).encode(), hashlib.sha256).hexdigest()


def pair_num(x):
    s = f"{float(x):.8f}".rstrip("0").rstrip(".")
    return s or "0"


def pair_live(env):
    return str(env or "mainnet") == "mainnet"


def pair_local(cmd, args):
    """/buyb ... -> (lenh cho bot nay, lenh gui bot kia, None) | (None, None, ly do). Chi nhan lenh DAY DU, 1 cach hieu:
    thieu / sai -> KHONG chay o bot nao (khong hoi dien tiep nhu /buy, vi phan dien chi o 1 bot)."""
    base = PAIR_CMDS[cmd]
    text = " ".join([base] + list(args))
    if base == "/close":
        if not args or [a.lower() for a in args] == ["all"]:
            return text, "/close", None
        tk = order_tok(args[0]) if len(args) == 1 else ("bad", "")
        if tk[0] == "coin":
            return text, "/close #" + str(tk[1]).upper(), None
        return None, None, ("⚠️ Chưa đóng gì ở cả 2 bot — /closeb chỉ nhận 2 kiểu:\n"
                            "• /closeb → đóng TOÀN BỘ position ở cả 2 bot\n"
                            "• /closeb btc → chỉ đóng BTC ở cả 2 bot")
    b = parse_order(text)
    if b is None or b["err"] is not None or b["missing"]:
        why = order_why(b) if b is not None and b["err"] is not None else \
            (f"Thiếu {fill_names(b['missing'])}.\n" if b is not None else "")
        return None, None, (f"⚠️ Chưa vào lệnh ở bot nào. {why}"
                            f"{cmd} phải gõ đủ cả 4 phần: {cmd} #coin size tp sl. Vd: {cmd} #btc 500 5 1")
    return text, f"{base} #{b['coin']} {pair_num(b['size'])} {pair_num(b['tp'])} {pair_num(b['sl'])}", None


def pair_map(text):
    """Ten coin bot kia gui co the la cach viet cua san kia (Bybit SHIB1000 / Binance 1000SHIB, 1MBABYDOGE / 1000000BABYDOGE...)
    -> san nay khong co ten do thi doi ve ten goc de coin_cands() cua bot nay tu tim dung hop dong."""
    w = text.split()
    if len(w) < 2 or not w[1].startswith("#"):
        return text
    c = w[1][1:].upper()
    pool = set(instruments) | set(open_symbols())
    if any(s in pool for s in coin_cands(c)):
        return text
    m = re.match(r"^(?:1000000|10000|1000|1M)([A-Z][A-Z0-9]*)$", c) or re.match(r"^([A-Z][A-Z0-9]*?)1000$", c)
    if m and any(s in pool for s in coin_cands(m.group(1))):
        w[1] = "#" + m.group(1)
        return " ".join(w)
    return text


def pair_capture(text):
    """Goi tu _send / _send_rich: dang chay lenh bot kia gui -> giu lai tin ket qua dau tien de bao ve bot kia."""
    c = pair_cap.get()
    if c is not None and not c:
        c.append(str(text or ""))


async def pair_call(text):
    """Gui lenh sang bot kia, cho ket qua. Khong bao gio raise.
    -> {ok, name, env, text} | {ok: False, err, sent: True = da gui nhung khong ro ket qua}"""
    _, peer, secret = pair_conf()
    if not peer or not secret:
        return {"ok": False, "err": "bot này chưa được nối với " + PAIR_OTHER}
    ts, nonce = int(time.time()), os.urandom(12).hex()
    env = str(cfg.get("env") or "mainnet")
    req = {"ts": ts, "nonce": nonce, "text": text, "from": PAIR_SELF, "env": env,
           "sig": pair_sign(secret, ts, nonce, text, PAIR_SELF, env)}
    w, sent = None, False
    try:
        r, w = await asyncio.wait_for(asyncio.open_connection(*peer), 3)
        w.write(json.dumps(req).encode() + b"\n")
        await w.drain()
        sent = True
        line = await asyncio.wait_for(r.readline(), PAIR_TIMEOUT + 10)
        if not line:
            return {"ok": False, "err": f"{PAIR_OTHER} ngắt kết nối, không trả lời", "sent": True}
        j = json.loads(line)
        if isinstance(j, dict) and j.get("ok") is False and not j.get("sig"):
            return {"ok": False, "err": str(j.get("err") or "từ chối")}       # bi tu choi truoc khi chay (vd sai PAIR_SECRET)
        if not isinstance(j, dict) or not hmac.compare_digest(
                str(j.get("sig") or ""), pair_sign(secret, nonce, j.get("ok"), j.get("text") or "", j.get("err") or "")):
            return {"ok": False, "err": "câu trả lời không đúng chữ ký", "sent": True}
        return j
    except asyncio.TimeoutError:
        return {"ok": False, "err": "quá thời gian chờ", "sent": sent}
    except (OSError, ValueError) as e:
        return {"ok": False, "err": f"không kết nối được ({type(e).__name__})", "sent": sent}
    finally:
        if w is not None:
            try:
                w.close()
            except Exception:
                pass


async def pair_handle(line):
    """Bot kia gui 1 lenh -> chay nhu chu bot tu go o day (tra loi trong chat cua bot nay), tra ve tin ket qua dau tien."""
    _, _, secret = pair_conf()
    try:
        q = json.loads(line)
        ts, nonce, text = q["ts"], str(q["nonce"]), str(q["text"])
        src, env = str(q.get("from") or PAIR_OTHER)[:20], str(q.get("env") or "mainnet")
    except (ValueError, KeyError, TypeError):
        return {"ok": False, "err": "sai định dạng"}, b"", ""
    if not secret or not hmac.compare_digest(str(q.get("sig") or ""), pair_sign(secret, ts, nonce, text, src, env)):
        log(f"🚫 Nối 2 bot: bỏ lệnh sai chữ ký (PAIR_SECRET 2 bot khác nhau?)")
        return {"ok": False, "err": "sai chữ ký — PAIR_SECRET 2 bot khác nhau"}, b"", ""
    now = time.time()
    for k in [k for k, t in pair_seen.items() if now - t > 2 * PAIR_MAX_AGE]:
        pair_seen.pop(k, None)
    if not isinstance(ts, int) or abs(now - ts) > PAIR_MAX_AGE or nonce in pair_seen:
        return {"ok": False, "err": "lệnh cũ hoặc gửi lại — bỏ qua"}, secret, nonce
    pair_seen[nonce] = now
    w = text.split()
    if not w or w[0] not in ("/buy", "/sell", "/close"):
        return {"ok": False, "err": "chỉ nhận /buy, /sell, /close"}, secret, nonce
    me = str(cfg.get("env") or "mainnet")
    if pair_live(me) != pair_live(env):
        log(f"🚫 Nối 2 bot: bỏ lệnh từ {src} ({env}) vì bot này đang chạy {me}")
        return {"ok": False, "err": f"{PAIR_SELF} đang chạy {me}, bên gửi chạy {env} — không trộn tiền thật với demo"}, secret, nonce
    owner = str(cfg.get("bot_owner_id") or "").strip()
    if not owner or not cfg.get("bot_token"):
        return {"ok": False, "err": f"{PAIR_SELF} chưa có chủ bot / token Telegram"}, secret, nonce
    if order_gate is None:
        return {"ok": False, "err": f"{PAIR_SELF} đang khởi động, chưa nhận lệnh"}, secret, nonce
    text = pair_map(text)
    log(f"🔗 Lệnh từ {src}: {text}")
    await _send(owner, f"🔗 Lệnh từ {src}: {text}")
    oid = int(owner) if re.match(r"^-?[0-9]+$", owner) else owner
    u = {"message": {"message_id": None, "date": int(now), "text": text,
                     "chat": {"id": oid, "type": "private"}, "from": {"id": oid}}}
    cap = []
    tok = pair_cap.set(cap)
    try:
        t = spawn(run_fast_update(u))
    finally:
        pair_cap.reset(tok)
    end, t_done = time.time() + PAIR_TIMEOUT, None
    while not cap and time.time() < end:
        if t.done():
            t_done = t_done or time.time()
            if time.time() - t_done > 3:       # tin ket qua gui o nen: cho them chut
                break
        await asyncio.sleep(0.05)
    return {"ok": True, "name": PAIR_SELF, "env": me, "text": (cap[0] if cap else "")[:3000]}, secret, nonce


async def pair_serve(reader, writer):
    res, secret, nonce = {"ok": False, "err": "lỗi"}, b"", ""
    try:
        line = await asyncio.wait_for(reader.readline(), 5)
        res, secret, nonce = await pair_handle(line)
    except Exception as e:
        res = {"ok": False, "err": f"lỗi {type(e).__name__}"}
        log(f"⚠️ Nối 2 bot: {type(e).__name__}: {str(e)[:120]}")
    try:
        if secret:
            res["sig"] = pair_sign(secret, nonce, res.get("ok"), res.get("text") or "", res.get("err") or "")
        writer.write(json.dumps(res, ensure_ascii=False).encode() + b"\n")
        await writer.drain()
    except Exception:
        pass
    finally:
        try:
            writer.close()
        except Exception:
            pass


async def pair_loop():
    listen, peer, secret = pair_conf()
    if not listen:
        return
    if not secret:
        log("⚠️ Có PAIR_LISTEN nhưng thiếu PAIR_SECRET (ít nhất 16 ký tự) — chưa bật lệnh chạy ở cả 2 bot")
        return
    while True:
        try:
            srv = await asyncio.start_server(pair_serve, *listen, limit=65536)
            log(f"🔗 Nối với {PAIR_OTHER}: /buyb /sellb /closeb chạy ở cả 2 bot (nghe {listen[0]}:{listen[1]})")
            async with srv:
                await srv.serve_forever()
        except asyncio.CancelledError:
            raise
        except Exception as e:
            log(f"⚠️ Không mở được cổng nối 2 bot {listen[0]}:{listen[1]}: {type(e).__name__}: {str(e)[:100]} — thử lại sau 30s")
            await asyncio.sleep(30)


def pair_report(res):
    name = res.get("name") or PAIR_OTHER
    if res.get("ok"):
        t = (res.get("text") or "").strip()
        env = "" if pair_live(res.get("env")) else f" ({res.get('env')})"
        if t:
            return f"🔗 Kết quả bên {name}{env}:\n{t}"
        return f"🔗 {name}{env} đã nhận lệnh nhưng chưa báo kết quả sau {PAIR_TIMEOUT}s — xem trong bot {name}."
    if res.get("sent"):
        return f"⚠️ Không rõ {name} đã chạy lệnh chưa ({res.get('err')}) — kiểm tra ngay bằng /status trong bot {name}."
    return f"⚠️ {name} KHÔNG chạy lệnh: {res.get('err')}. Bên {PAIR_SELF} vẫn chạy bình thường."


async def pair_finish(chat, task):
    try:
        res = await task
    except Exception as e:
        res = {"ok": False, "err": f"lỗi {type(e).__name__}", "sent": True}
    log(f"🔗 {PAIR_OTHER}: " + (("OK — " + (res.get("text") or "").split("\n")[0][:100]) if res.get("ok") else str(res.get("err"))))
    await _send(chat, pair_report(res))


async def pair_command(chat, cmd, args, m):
    """/buyb /sellb /closeb: gui lenh sang bot kia TRUOC (vai ms), roi chay o bot nay; ket qua bot kia bao sau."""
    local, remote, err = pair_local(cmd, args)
    if err:
        log(f"↩️ {cmd}: {err.splitlines()[0][:120]}")
        send(chat, err)
        return
    _, peer, secret = pair_conf()
    if not peer or not secret:
        send(chat, f"⚠️ {cmd} chưa dùng được: {PAIR_SELF} chưa được nối với {PAIR_OTHER} (thiếu PAIR_PEER / PAIR_SECRET). "
                   f"Chưa vào lệnh ở bot nào — gõ {PAIR_CMDS[cmd]} để chạy riêng bot này.")
        return
    log(f"🔗 {cmd}: {local} ở {PAIR_SELF} + {remote} ở {PAIR_OTHER}")
    peer_task = asyncio.create_task(pair_call(remote))
    spawn(pair_finish(chat, peer_task))
    await handle_update({"message": dict(m, text=local)})


async def handle_update(u):
    if True:
        if True:
            if u.get("callback_query"):
                await handle_callback(u["callback_query"])
                return
            cp = u.get("channel_post")
            if cp:   # bot la admin cua kenh phat lenh -> nghe truc tiep, khong can dang nhap
                ch = cp.get("chat") or {}
                num, uname = chan_norm()
                if (num and ch.get("id") == num) or (uname and (ch.get("username") or "").lower() == uname):
                    await handle_channel_text(cp["message_id"], cp.get("text") or "",
                                              time.time() - cp.get("date", time.time()), "kênh-bot", time.time())
                return
            m = u.get("message") or {}
            chat = str((m.get("chat") or {}).get("id", ""))
            _t0 = (m.get('text') or '(không phải tin chữ)')
            log(f"📩 Bot nhận: {'/addkey ***' if _t0.strip().lower().startswith('/addkey') else _t0[:40]} (chat {chat or '?'})")
            cmd = (m.get("text") or "").strip().split()[0:1]
            cmd = cmd[0].split("@")[0].lower() if cmd else ""
            if not chat:
                return
            age = time.time() - m.get("date", time.time())
            if age > BOT_MAX_AGE:
                log(f"Bỏ qua lệnh bot cũ ({age:.0f}s): {(m.get('text') or '')[:40]}")
                return
            if chat != str(cfg["bot_owner_id"]).strip():
                if SERVER:      # server khong co giao dien web: chu bot do nguoi cai dat server dat trong config.json
                    send(chat, f"Chat ID của bạn: {chat}\nBot này chỉ nhận lệnh từ chủ bot."
                         + ("" if str(cfg["bot_owner_id"]).strip() else " Bot chưa có chủ — gửi số trên cho người cài đặt server."))
                else:
                    send(chat, f"Chat ID của bạn: {chat}\nNhập số này vào ô 'Chat ID chủ bot' trên tool.")
                return
            fill = live.get("fill")
            if fill and cmd.startswith("/"):
                fill_drop(chat)                    # go lenh khac (ke ca go lai lenh day du) -> huy lenh dang dien do
            elif fill and time.time() - fill["t"] >= FILL_TTL:
                fill_drop(chat)
                send(chat, f"⌛ Lệnh {fill['cmd']} đang điền dở đã quá {FILL_TTL // 60} phút nên bị huỷ. Gõ lại lệnh đầy đủ.")
                return
            elif fill and (m.get("text") or "").strip():
                await fill_answer(chat, fill, m.get("text"))
                return
            ctr = live.get("ctr")
            if ctr and not cmd.startswith("/") and time.time() - ctr["t"] < CTP_TTL and \
                    all(not live.get(k) or ctr["t"] >= live[k]["t"] for k in ("ctp", "cc")):
                _ci = cc_info(ctr["sym"])
                v = trail_parse(m.get("text"), _ci["price"] if _ci else None)
                asyncio.create_task(tg_delete(chat, [m.get("message_id")]))
                if isinstance(v, tuple):
                    await trail_apply(chat, ctr["sym"], *v)
                else:                              # v = cau ly do (chua ro y) hoac None (sai dinh dang)
                    await trail_ask(chat, ctr["sym"], v or "Sai định dạng. Vd: 3  ·  3 20  ·  3 all 4.10")
                return
            ctp = live.get("ctp")
            if ctp and not cmd.startswith("/") and time.time() - ctp["t"] < CTP_TTL and \
                    (not live.get("cc") or ctp["t"] >= live["cc"]["t"]) and \
                    (not live.get("ctr") or ctp["t"] >= live["ctr"]["t"]):
                v = ctp_parse(m.get("text"))
                asyncio.create_task(tg_delete(chat, [m.get("message_id")]))
                if v:
                    await ctp_apply(chat, ctp["sym"], *v)
                else:
                    await ctp_ask(chat, ctp["sym"], "Sai định dạng. Gõ 2 số cách nhau bởi dấu cách: TP SL (vd 10 5).")
                return
            cc = live.get("cc")
            if cc and not cmd.startswith("/") and time.time() - cc["t"] < CC_TTL:
                txt = re.sub(r"(?i)\s*usdt$", "", (m.get("text") or "").strip())
                amount, why = read_num(txt)        # chi nhan so ro rang: khong nhan 1e3, inf, dau +/-
                if why == "group":                 # 1.000 / 1,000: khong ro 1000 hay 1 -> hoi lai, khong tu chon
                    await cc_ask(chat, group_note(txt) + ".")
                    return
                if amount is not None:
                    if amount <= 0:
                        await cc_ask(chat, "Size phải lớn hơn 0. Nhập lại.")
                    else:
                        await cc_close(chat, amount)
                    return
            umid = m.get("message_id")
            if cmd in PAIR_CMDS:                   # /buyb /sellb /closeb: chay o ca BabyBB va BBB
                await pair_command(chat, cmd, (m.get("text") or "").split()[1:], m)
                return
            if cmd == "/start":
                cfg["running"] = True; save_cfg(); log("▶️ Start (từ Telegram)")
                rm, _ = await _send_rich(chat, "▶️ Bot ĐÃ CHẠY\n" + status_text(), status_blocks("▶️ Bot đã chạy"))
                track_new("start", chat, rm, umid)
                return
            elif cmd == "/stop":
                cfg["running"] = False; save_cfg(); log("⏸ Stop (từ Telegram)")
                rm, _ = await _send_rich(chat, "⏸ Bot ĐÃ DỪNG (các position đang mở vẫn giữ nguyên)\n" + status_text(),
                                         status_blocks("⏸ Bot đã dừng"))
                track_new("start", chat, rm, umid)
                return
            elif cmd == "/close":
                args = (m.get("text") or "").split()[1:]
                if not args or [a.lower() for a in args] == ["all"]:
                    log("🛑 Close all (từ Telegram)")
                    send_rich(chat, *(await close_all(t0=time.time())))
                    return
                tk = order_tok(args[0]) if len(args) == 1 else ("bad", "")
                if tk[0] == "coin":                # /close btc -> CHI dong BTC (truoc day chu phia sau bi bo qua, dong TOAN BO)
                    sym = close_target(tk[1])
                    log(f"🛑 Close {sym} (từ Telegram: /close {tk[1].lower()})")
                    txt_, blocks_ = await close_all(only=sym, t0=time.time())
                    if not txt_.startswith("🛑 Không có position"):
                        send_rich(chat, txt_, blocks_)
                        return
                    others = sorted(coin_of(x) for x in open_symbols())
                    reply = (f"⚠️ Không có position {coin_of(sym)} đang mở — chưa đóng gì."
                             + (f"\nĐang mở: {', '.join(others)}. Gõ /close để đóng tất cả." if others else ""))
                else:                              # so / % / nhieu chu: khong ro y -> KHONG dong gi
                    d = re.match(r"^[0-9]+$", args[0])
                    reply = ("⚠️ Chưa đóng gì cả — /close chỉ nhận 2 kiểu:\n"
                             "• /close → đóng TOÀN BỘ position\n"
                             "• /close btc → chỉ đóng BTC\n"
                             "Đóng một phần (25 / 50 / 75% hoặc theo số USDT): /status → Close Order."
                             + (f"\n💡 Coin tên toàn số thì thêm #: /close #{args[0]}"
                                if len(args) == 1 and d and args[0] + "USDT" in instruments else ""))
            elif cmd == "/status":
                asyncio.create_task(start_live(chat, umid))
                return
            elif cmd == "/lev":
                arg = (m.get("text") or "").split()[1:2]
                arg = arg[0].lower().lstrip("x").replace(",", ".") if arg else ""
                ok = arg in ("max", "auto")
                if not ok:
                    _lv = read_num(arg)[0]
                    ok = _lv is not None and 1 <= _lv <= 200
                if ok and arg == "auto":
                    cfg["allin_lev"] = ""; save_cfg()
                    log("⚙️ Đòn bẩy: auto (từ Telegram)")
                    reply = ("⚙️ Đòn bẩy: AUTO cho tất cả sub account.\n"
                             "Với /buy, /sell và lệnh từ kênh, tool tự chọn đòn bẩy thấp nhất vừa đủ để mở đúng size bạn gõ "
                             "(vd số dư 100 USDT, size 1000 → khoảng x11, vì tool chừa một ít vốn cho phí). Size lớn hơn mức coin cho phép thì tool dùng max của coin và báo size thực tế.\n"
                             "/buyall, /sellall vẫn luôn dùng max của coin.")
                elif ok:
                    cfg["allin_lev"] = arg; save_cfg()
                    log(f"⚙️ Đòn bẩy: {lev_label()} (từ Telegram)")
                    reply = (f"⚙️ Đã đặt đòn bẩy: {lev_label()} cho tất cả sub account.\n"
                             "Áp dụng cho /buy, /sell và lệnh từ kênh (/buyall, /sellall luôn dùng max của coin). Coin nào max thấp hơn thì tool tự hạ xuống max của coin đó; "
                             "size cần đòn bẩy cao hơn thì tool tự nâng lên.")
                    if arg == "max":
                        reply += "\n" + await margin_mode_note()
                else:
                    reply = f"Đòn bẩy hiện tại: {lev_label()}\nDùng: /lev auto (tự chọn theo size), /lev 10 (từ 1 đến 200) hoặc /lev max"
            elif cmd in ("/buyall", "/sellall"):
                a = parse_order(m.get("text") or "")
                if a["err"] is None and a["missing"]:      # thieu / chua ro: bao ly do + nut de dien, KHONG doan
                    await fill_ask(chat, a)
                    return
                why = order_why(a)
                if a["err"] is not None and cmd == "/buyall":
                    reply = (why + "Dùng: /buyall #coin tp sl\n"
                             "Ví dụ: /buyall #evaa 10 2 → Long EVAAUSDT toàn bộ vốn ở đòn bẩy max, TP +10%, SL -2%")
                elif a["err"] is not None:
                    reply = (why + "Dùng: /sellall #coin tp sl\n"
                             "Ví dụ: /sellall #evaa 10 2 → Short EVAAUSDT toàn bộ vốn ở đòn bẩy max, "
                             "TP khi giá giảm 10%, SL khi giá tăng 2%")
                else:
                    log(f"🛒 {cmd} {a['coin']} {a['tp']:g} {a['sl']:g} (từ Telegram)")
                    await execute_order(a["coin"], 0, a["tp"], a["sl"], cmd, allin=("max",),
                                        side="Buy" if cmd == "/buyall" else "Sell")
                    return
            elif cmd == "/setting":
                asyncio.create_task(setting_send(chat, umid))
                return
            elif cmd in CFG_CMDS:
                reply = await cfg_command(cmd, (m.get("text") or "").split()[1:], chat, umid)
                if reply is None:
                    return
            elif cmd == "/debug":
                rm, _ = await _send(chat, debug_text())
                track_new("debug", chat, rm, umid)
                return
            elif cmd == "/per":
                asyncio.create_task(per_send(chat, "d", umid))
                return
            elif cmd == "/resetper":
                asyncio.create_task(per_reset_send(chat, umid))
                return
            elif cmd == "/rename":
                asyncio.create_task(rename_send(chat, (m.get("text") or "").split()[1:], umid))
                return
            elif cmd == "/update":
                log("⬆️ /update (từ Telegram)")
                track_new("update", chat, umid)            # xoa tin /update cu ngay tu dau
                ok, msg, rs = await do_update("lệnh /update")
                if ok and not rs:      # dang la ban moi nhat -> gui change log cua ban hien tai
                    rm, _ = await _send_rich(chat, *changelog_msg(f"✅ Đang là bản mới nhất — v{VERSION}", changelog_since()))
                    track_add("update", chat, rm)
                    return
                reply = ("⬆️ " if ok else "⚠️ ") + msg + ("\nBot sẽ gửi change log sau vài giây." if rs else "")
                rm, _ = await _send(chat, reply)
                track_add("update", chat, rm)
                return
            elif cmd in ("/buy", "/sell"):
                b = parse_order(m.get("text") or "")
                if b["err"] is None and b["missing"]:      # thieu / chua ro: bao ly do + nut de dien, KHONG doan
                    await fill_ask(chat, b)
                    return
                why = order_why(b)
                if b["err"] is not None and cmd == "/buy":
                    reply = (why + "Dùng: /buy #coin size tp sl\n"
                             "Ví dụ: /buy #eth 1000 10 2 → Long ETHUSDT 1000 USDT, TP +10%, SL -2%")
                elif b["err"] is not None:
                    reply = (why + "Dùng: /sell #coin size tp sl\n"
                             "Ví dụ: /sell #eth 1000 10 2 → Short ETHUSDT 1000 USDT, TP khi giá giảm 10%, SL khi giá tăng 2%")
                else:
                    log(f"🛒 {cmd} {b['coin']} {b['size']:g} {b['tp']:g} {b['sl']:g} (từ Telegram)")
                    await execute_order(b["coin"], b["size"], b["tp"], b["sl"], cmd,
                                        side="Buy" if cmd == "/buy" else "Sell")
                    return   # ket qua da duoc gui qua notify()
            else:
                rm, _ = await _send_rich(chat, HELP_TEXT, help_blocks())
                track_new("help", chat, rm, umid)
                return
            send(chat, reply)


# ----------------------------------------------------------------------------
# Web UI
# ----------------------------------------------------------------------------
def public_cfg():
    c = {k: v for k, v in cfg.items() if k not in ("accounts", "bot_token", "live_msg", "update_note", "realized", "msg_track")}
    c["accounts"] = [{"name": a.get("name", ""), "key": a.get("key", ""),
                      "has_secret": bool(a.get("secret"))} for a in cfg["accounts"]]
    c["has_bot_token"] = bool(cfg["bot_token"])
    return c


async def h_index(req):
    return web.Response(text=HTML.replace("__VERSION__", VERSION), content_type="text/html")


async def h_state(req):
    accs = []
    for c in clients:
        st = status.get(c.name) or {}
        accs.append({"name": c.name, "balance": st.get("balance"),
                     "positions": st.get("positions", []), "error": st.get("error", "")})
    return web.json_response({"version": VERSION, "running": cfg["running"], "mode": cfg["mode"],
                              "accounts": accs, "logs": list(logs)[:120], "listen": listen,
                              "channel": cfg["channel_id"], "bot": bool(cfg["bot_token"]), "botst": botst})


async def h_get_cfg(req):
    return web.json_response(public_cfg())


async def h_save_cfg(req):
    d = await req.json()
    old = {a.get("key"): a.get("secret", "") for a in cfg["accounts"]}
    accs = []
    for i, a in enumerate(d.get("accounts", [])):
        key = (a.get("key") or "").strip()
        if not key:
            continue
        secret = (a.get("secret") or "").strip() or old.get(key, "")
        accs.append({"name": (a.get("name") or f"Acc{i+1}").strip(), "key": key, "secret": secret})
    was = {a.get("key"): a.get("name") for a in cfg["accounts"]}
    ren = [(was[a["key"]], a["name"]) for a in accs if was.get(a["key"]) and was[a["key"]] != a["name"]]
    if ren:                                    # doi ten acc tren web (cung key) -> doi ten o moi noi nhu /rename
        rename_many(ren, accounts=False)
        log("✏️ Đổi tên acc (từ web): " + ", ".join(f"{o} → {w}" for o, w in ren))
    cfg["accounts"] = accs
    if "widgets" in d:
        cfg["widgets"] = str(d["widgets"]) != "0"
        botst.pop("rich", None)
    if "allin_lev" in d:
        v = str(d["allin_lev"]).strip().lower().lstrip("x").replace(",", ".")
        cfg["allin_lev"] = v
        if not allin_setting():
            cfg["allin_lev"] = ""
    for k in ("env", "mode", "bot_owner_id", "update_url",
              "channel_id"):
        if k in d:
            cfg[k] = str(d[k]).strip()
    for k in ("size_unit", "custom_size", "custom_tp", "custom_sl"):
        try:
            cfg[k] = max(0.0, float(d[k]))
        except Exception:
            pass
    new_token = (d.get("bot_token") or "").strip()
    if new_token and new_token != cfg["bot_token"]:
        if re.fullmatch(r"\d+:[\w-]{30,}", new_token):
            cfg["bot_token"] = new_token
            log("🔑 Bot Token đã được thay bằng token mới")
        else:
            log("⚠️ Bỏ qua Bot Token vừa nhập vì không đúng dạng token của BotFather — vẫn giữ token cũ")
    save_cfg()
    rebuild_clients()
    instruments.clear()
    try:
        await sync_time()
        await load_instruments()
    except Exception as e:
        log(f"Tải danh sách hợp đồng lỗi: {e}")
    log("💾 Đã lưu cài đặt")
    return web.json_response({"ok": True})


async def h_start(req):
    cfg["running"] = True; save_cfg(); log("▶️ Start bot")
    return web.json_response({"ok": True})


async def h_stop(req):
    cfg["running"] = False; save_cfg(); log("⏸ Stop bot")
    return web.json_response({"ok": True})


async def h_close(req):
    log("🛑 Close all (từ tool)")
    return web.json_response({"ok": True, "msg": (await close_all())[0]})


async def h_manual(req):
    d = await req.json()
    msg = await execute_signal(d.get("text", ""), "tay")
    return web.json_response({"ok": True, "msg": msg})


busy = {"n": 0}            # so lenh dang vao/dong -> khong khoi dong lai giua chung
PENDING = os.path.join(DATA_DIR, "update_pending")   # danh dau "vua update, chua chay on dinh"


def _api_url(url):
    """Link raw.githubusercontent.com bi cache ~5 phut -> doi sang GitHub API (luon moi nhat)."""
    m = re.match(r"https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/([^/]+)/(.+)$", url)
    return f"https://api.github.com/repos/{m.group(1)}/{m.group(2)}/contents/{m.group(4)}?ref={m.group(3)}" if m else None


async def fetch_latest():
    """-> (code, None) hoac (None, ly do loi)"""
    url = cfg["update_url"].strip()
    if not url:
        return None, "Chưa nhập link update (GitHub raw) trong Cài đặt"
    api = _api_url(url)
    tries = ([(api, {"Accept": "application/vnd.github.raw"})] if api else []) + \
            [(f"{url}{'&' if '?' in url else '?'}t={int(time.time())}", {})]
    err = ""
    for u, h in tries:
        try:
            async with http.get(u, headers=h) as r:
                if r.status == 200:
                    return await r.text(), None
                err = f"Tải file lỗi HTTP {r.status}"
        except Exception as e:
            err = f"{type(e).__name__}: {str(e)[:80]}"
    return None, err


def _selftest_file(path):
    import subprocess
    try:
        r = subprocess.run([sys.executable, path, "--selftest"], capture_output=True, timeout=60)
        out = (r.stdout + r.stderr).decode("utf-8", "replace").strip().splitlines()
        return r.returncode == 0, (out[-1] if out else f"exit {r.returncode}")
    except Exception as e:
        return False, str(e)


def ver_key(v):
    return tuple(int(x) for x in re.findall(r"\d+", str(v)))


async def do_update_git(source):
    """Server: lay ban moi tu GitHub bang git (nhanh main), chay thu, doi sang ban moi, khoi dong lai."""
    ok, br = await asyncio.to_thread(git, "rev-parse", "--abbrev-ref", "HEAD")     # cap nhat theo DUNG nhanh dang chay
    if not ok or not br or br == "HEAD":
        br = "main"
    ok, out = await asyncio.to_thread(git, "fetch", "-q", "origin", br)
    if not ok:
        return False, f"Không lấy được bản mới từ GitHub: {out[-150:]}", False
    _, old = await asyncio.to_thread(git, "rev-parse", "HEAD")
    _, new_sha = await asyncio.to_thread(git, "rev-parse", "FETCH_HEAD")
    if old == new_sha:
        return True, f"Đang là bản mới nhất ({VERSION})", False
    ok, code = await asyncio.to_thread(git, "show", "FETCH_HEAD:bybit_copy.py")
    m = re.search(r'^VERSION\s*=\s*"([^"]+)"', code, re.M) if ok else None
    if not m:
        return False, "Bản trên GitHub không đọc được (thiếu VERSION)", False
    new = m.group(1)
    if ver_key(new) < ver_key(VERSION):            # khong bao gio "cap nhat" lui ve ban cu hon
        return False, f"Bản trên GitHub ({new}) cũ hơn bản đang chạy ({VERSION}) — không cập nhật", False
    tmp = os.path.join(DATA_DIR, "bybit_copy_new.py")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(code + "\n")
    ok, why = await asyncio.to_thread(_selftest_file, tmp)
    try:
        os.remove(tmp)
    except Exception:
        pass
    if not ok:
        return False, f"Bản {new} không qua được bước tự kiểm tra, giữ bản {VERSION}: {why[:150]}", False
    for _ in range(60):
        if not busy["n"]:
            break
        await asyncio.sleep(0.5)
    ok, out = await asyncio.to_thread(git, "reset", "-q", "--hard", new_sha)
    if not ok:
        return False, f"Không đổi được sang bản {new}: {out[-150:]}", False
    with open(PENDING, "w") as f:
        f.write(f"git:{old}:{new_sha}")
    cfg["update_note"] = f"⬆️ Đã cập nhật {VERSION} → {new} ({source})"
    save_cfg()
    log(f"⬆️ Update {VERSION} -> {new} ({source}, git {new_sha[:7]}), đang khởi động lại...")
    asyncio.get_event_loop().call_later(1.0, restart)
    return True, f"Đã update lên {new} — tool tự khởi động lại", True


async def do_update(source="tool"):
    """Tai ban moi, kiem tra, thay file va khoi dong lai. -> (ok, msg, restart)"""
    if GIT_MODE:
        return await do_update_git(source)
    code, err = await fetch_latest()
    if code is None:
        return False, err, False
    m = re.search(r'^VERSION\s*=\s*"([^"]+)"', code, re.M)
    if not m:
        return False, "File tải về không phải tool này (thiếu VERSION)", False
    new = m.group(1)
    if new == VERSION:
        return True, f"Đang là bản mới nhất ({VERSION})", False
    try:
        compile(code, "bybit_copy.py", "exec")
    except SyntaxError as e:
        return False, f"Bản {new} bị lỗi code, giữ bản {VERSION}: {e}", False
    me = os.path.abspath(__file__)
    tmp = os.path.join(BASE_DIR, "bybit_copy_new.py")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(code)
    ok, why = await asyncio.to_thread(_selftest_file, tmp)   # chay thu ban moi truoc khi thay
    if not ok:
        try:
            os.remove(tmp)
        except Exception:
            pass
        return False, f"Bản {new} không qua được bước tự kiểm tra, giữ bản {VERSION}: {why[:150]}", False
    for _ in range(60):                # doi lenh dang vao/dong xong
        if not busy["n"]:
            break
        await asyncio.sleep(0.5)
    with open(me, "r", encoding="utf-8") as f:
        old = f.read()
    with open(me + ".bak", "w", encoding="utf-8", newline="\n") as f:
        f.write(old)
    os.replace(tmp, me)
    with open(PENDING, "w") as f:
        f.write(VERSION)
    cfg["update_note"] = f"⬆️ Đã cập nhật {VERSION} → {new} ({source})"
    save_cfg()
    log(f"⬆️ Update {VERSION} -> {new} ({source}), đang khởi động lại...")
    asyncio.get_event_loop().call_later(1.0, restart)
    return True, f"Đã update lên {new} — tool tự khởi động lại", True


async def h_update(req):
    ok, msg, rs = await do_update("bấm nút trên tool")
    return web.json_response({"ok": ok, "msg": msg, "restart": rs})


async def clear_pending_later():
    await asyncio.sleep(45)
    if os.path.exists(PENDING):        # ban moi da chay on dinh 45s -> xoa dau "cho kiem chung"
        try:
            os.remove(PENDING)
        except Exception:
            pass


def selftest():
    """Chay boi ban cu truoc khi thay file: ban moi phai tu chay duoc cac ham chinh."""
    assert parse_command("m #space 1 10 2") == {"coin": "SPACE", "size": 1, "tp": 10, "sl": 2}
    assert parse_buy("/sell #eth 500 5 1")["size"] == 500
    assert parse_buy("/buy #eth 1000 10 2")["size"] == 1000 and parse_allin("/buyall #x 1 2")["coin"] == "X"
    assert parse_allin("/sellall #x 1 2")["sl"] == 2 and parse_allin("/allin #x 1 2") is None
    assert num(2003.126) == "2003.13" and num("0.00432156") == "0.004322"
    assert calc_leverage(1000, 100, 50)[0] == 11 and allin_plan(100, 10, 4.0)[0] == 4
    global clients
    clients = [Bybit("Acc1", "k", "s", "x")]
    _cd = [(1700000000 + 60 * i, 100 + i % 7, 101.5 + i % 7, 99.2 + i % 5, 100.4 + (i * 3) % 7) for i in range(60)]
    assert chart_target() is None
    assert chart_png({"symbol": "ETHUSDT", "side": "Buy", "entry": 101.0, "tp": 104.0, "sl": 90.0}, _cd)[:4] == b"\x89PNG"
    for _tg in ({"symbol": "ETHUSDT", "side": "Buy", "entry": 100.0, "tp": 110.0, "sl": 95.0},
                {"symbol": "ETHUSDT", "side": "Sell", "entry": 100.0, "tp": None, "sl": 103.0},
                {"symbol": "ETHUSDT", "side": "Buy", "entry": 100.0, "tp": None, "sl": None}):
        for _px in (90.0, 99.0, 100.0, 104.0, 120.0):
            assert render_health(_tg, _px)[:4] == b"\x89PNG"
    status["Acc1"] = {"balance": 1.0, "error": "", "t": 0, "positions": [
        {"symbol": "ETHUSDT", "side": "Buy", "size": "0.01", "avg": 1.0, "pnl": -0.1, "pct": -1.0,
         "lev": "1", "idx": 0, "fee": 0.01}]}
    json.dumps([status_blocks(stamp="x"), help_blocks(), changelog_msg("x", changelog_since("1.0.0")), live_kb()])
    fake = [{"symbol": "ETHUSDT", "side": "Sell", "closedSize": "0.01", "cumEntryValue": "18.2", "closedPnl": "-0.01", "openFee": "0.01",
             "closeFee": "0.01", "updatedTime": str(int(time.time() * 1000))}]
    json.dumps([per_view("d", [("Acc1", fake), ("Acc2", RuntimeError("x"))], "x"), history_view([("Acc1", fake)]),
                per_kb("w"), per_start("w"), per_start("m")])
    t_now = time.time()
    png = render_chart([(t_now - 3600 * (24 - i), 100 + i * 0.01) for i in range(24)],
                       [(t_now - 3600 * 24 + 14400 * i, "08:00") for i in range(7)])
    assert png[:8] == b"\x89PNG\r\n\x1a\n" and len(png) > 500
    bal_hist[:] = [(t_now - 600, 100.0), (t_now - 300, 100.2)]
    for k in "dwmh":
        assert chart_for(k)[1]
    cfg["per_from"] = t_now - 650                       # /resetper: chi tinh tu moc reset
    _st, _ds = per_start("m")
    assert _st == int((t_now - 650) * 1000) + time_offset and "reset" in _ds and per_start("d")[0] == _st
    assert "từ reset" in per_reset_balance() and "từ reset" in chart_for("w")[1] and "+0.20" in per_reset_balance()
    assert "reset /per" in history_view([("Acc1", [])])[0] and "pr:undo" not in json.dumps(per_reset_ask()[1])
    cfg["per_resets"] = [{"from": 0, "t": t_now - 650, "backup": ""}]
    assert "pr:undo" in json.dumps(per_reset_ask()[1])
    cfg["per_from"], cfg["per_resets"] = 0, []
    assert per_start("m")[1].startswith("từ ") and "reset" not in per_start("m")[1] and not per_reset_balance()
    bal_hist.clear()
    cfg["realized"] = {"pnl": -0.5, "fee": 0.1, "n": 1}
    assert len(realized_lines()) == 3 and live_kb()
    cfg["realized"] = {"pnl": 0.0, "fee": 0.0, "n": 0}
    # /rename: ten cu khong con o bat ky dau (config + bo nho), ten acc khac khong bi dong toi
    _bk = {k: json.loads(json.dumps(cfg.get(k))) for k in ("accounts", "plans", "tpsl_live", "tpsl_hist", "lev_known", "realized")}
    cfg["accounts"] = [{"name": "Acc1", "key": "k1", "secret": "s1"}, {"name": "Acc10", "key": "k2", "secret": "s2"},
                       {"name": "trail", "key": "k3", "secret": "s3"}]
    cfg["plans"] = {"Acc1:ETHUSDT": {"type": "ptp", "acc": "Acc1", "sym": "ETHUSDT"},
                    "trail:Acc1:ETHUSDT": {"type": "trail", "acc": "Acc1", "sym": "ETHUSDT", "rate": 1},
                    "Acc10:ETHUSDT": {"type": "ptp", "acc": "Acc10", "sym": "ETHUSDT"},
                    "trail:Acc10:ETHUSDT": {"type": "trail", "acc": "Acc10", "sym": "ETHUSDT", "rate": 1}}
    cfg["tpsl_live"] = {"Acc1:ETHUSDT": {"src": "x"}, "Acc10:ETHUSDT": {"src": "y"}}
    cfg["tpsl_hist"] = {"Acc1:BTCUSDT": [{"src": "x", "end": 1}], "Acc10:BTCUSDT": [{"src": "y", "end": 1}]}
    cfg["lev_known"] = {"Acc1|ETHUSDT": 5, "Acc10|ETHUSDT": 7}
    cfg["realized"] = {"pnl": 1.0, "fee": 0.0, "n": 1, "by": {"ETHUSDT": {"pnl": 1.0, "fee": 0.0, "accs": ["Acc1", "Acc10"], "est": False}}}
    _cl = clients[:]
    clients[:] = [Bybit("Acc1", "k1", "s1", ENVS["demo"]), Bybit("Acc10", "k2", "s2", ENVS["demo"])]
    status["Acc10"] = {"balance": 2.0, "error": "", "t": 0, "positions": []}
    lev_cache[("Acc1", "ETHUSDT")], hedge_accs_had = 5, set(hedge_accs)
    hedge_accs.add("Acc1")
    _watch_seen.add(("Acc1", "oid1"))
    assert rename_problem("acc1", "sub1") == ("Acc1", "") and rename_problem("Acc1", "ACC10")[1] and rename_problem("x", "y")[0] is None
    assert rename_problem("Acc1", "a b")[1] and rename_problem("Acc1", "x" * 17)[1] and rename_problem("Acc1", "Acc1")[1]
    assert "rn:go:" in json.dumps(rename_ask("Acc1", "sub1")[1]) and "/rename" in HELP_TEXT
    assert acc_rename("Acc1", "sub1") >= 7
    _all = json.dumps([cfg, list(status), list(lev_cache), sorted(hedge_accs), [c.name for c in clients], sorted(_watch_seen)], default=str)
    assert '"Acc1"' not in _all and "Acc1:" not in _all and "Acc1|" not in _all, _all
    assert cfg["plans"]["trail:sub1:ETHUSDT"]["acc"] == "sub1" and cfg["plans"]["trail:Acc10:ETHUSDT"]["acc"] == "Acc10"
    assert cfg["tpsl_hist"]["sub1:BTCUSDT"][0]["src"] == "x" and cfg["tpsl_hist"]["Acc10:BTCUSDT"][0]["src"] == "y"
    assert cfg["lev_known"] == {"sub1|ETHUSDT": 5, "Acc10|ETHUSDT": 7} and status["sub1"]["balance"] == 1.0
    assert cfg["realized"]["by"]["ETHUSDT"]["accs"] == ["sub1", "Acc10"] and ("sub1", "ETHUSDT") in lev_cache
    rename_many([("sub1", "Acc10"), ("Acc10", "sub1")])           # doi cheo 2 acc
    assert [a["name"] for a in cfg["accounts"]][:2] == ["Acc10", "sub1"] and cfg["lev_known"] == {"Acc10|ETHUSDT": 5, "sub1|ETHUSDT": 7}
    assert cfg["plans"]["trail:Acc10:ETHUSDT"]["rate"] == 1 and cfg["plans"]["Acc10:ETHUSDT"]["acc"] == "Acc10"
    clients[:] = _cl
    for _k in ("Acc1", "Acc10", "sub1"):
        status.pop(_k, None)
    lev_cache.clear(); _watch_seen.clear(); hedge_accs.clear(); hedge_accs.update(hedge_accs_had); live_refresh_now()
    cfg.update(_bk)
    assert CHANGELOG[0][0] == VERSION, "CHANGELOG thieu ban hien tai"
    assert status_text() and HELP_TEXT and "__VERSION__" in HTML and chan_norm() is not None
    risk_tiers["TSTUSDT"] = [(4000.0, 50.0), (20000.0, 20.0), (100000.0, 10.0)]
    assert tier_cap("TSTUSDT", 50) == 4000 and tier_cap("TSTUSDT", 25) == 4000 and tier_cap("TSTUSDT", 20) == 20000
    assert tier_cap("TSTUSDT", 9) == 100000 and tier_cap("NONEUSDT", 9) is None
    assert risk_maxlev("TSTUSDT", 5000, 50) == 20 and risk_maxlev("TSTUSDT", 3000, 50) == 50
    assert risk_plan("TSTUSDT", 5000, 580, 50, 50)[0] <= 20 and risk_plan("TSTUSDT", 5000, 580, 50, 50)[1] == 5000
    assert risk_plan("TSTUSDT", 5000, 580, 10, 50) == (10, 5000)
    _l, _s = risk_plan("TSTUSDT", 30000, 580, 50, 50)          # so du 580: toi da ~ 580*0.95*20 o x20 (tran 20000*0.98)
    assert _l == 20 and 10000 < _s < 11020, (_l, _s)
    risk_tiers.pop("TSTUSDT")
    assert split_qty(D("5000"), D("4000"), D("1"), D("1")) == [D("2500"), D("2500")]
    assert split_qty(D("3000"), D("4000"), D("1"), D("1")) == [D("3000")]
    _p = split_qty(D("10000.3"), D("3000"), D("0.1"), D("0.1"))
    assert len(_p) == 4 and sum(_p) == D("10000.3") and max(_p) <= D("3000") and max(_p) - min(_p) <= D("0.1"), _p
    assert qty_reject({"retCode": 10001, "retMsg": "The number of contracts exceeds maximum limit allowed: too large, order_qty:500 > max_qty:400"})
    assert not qty_reject({"retCode": 110007, "retMsg": "ab not enough for new order"})
    assert not qty_reject({"retCode": 110090, "retMsg": "The combined value of positions and orders has reached the limit of the current risk tier."})
    E = lambda c_, m_="": {"retCode": c_, "retMsg": m_}
    assert short_margin(E(110006, "The assets are estimated to be unable to cover the position margin"))
    assert short_margin(E(110053, "The user's available balance cannot cover the current market price and upper limit price"))
    assert short_margin(E(110040, "The order will trigger a forced liquidation, please re-submit the order."))
    assert not short_margin(E(110090, "Order placement failed as your position may exceed the max limit."))
    assert transient(E(10006, "Too many visits!")) and transient(E(10016, "Server error.")) and transient(E(-1, "HTTP 502: bad"))
    assert transient(E(110079, "The order is processing and can not be operated, please try again later"))
    assert not transient(E(110007, "ab not enough for new order")) and not transient(E(-1, "HTTP 403: access too frequent"))
    assert not transient(E(110040, "The order will trigger a forced liquidation, please re-submit the order."))
    assert permanent(E(10003, "API key is invalid.")) and permanent(E(110023, "Currently you can only reduce your position on this contract."))
    assert not permanent(E(110021, "Not allowed to exceeded position limits due to Open Interest.")) and limit_reject(E(110021, "Not allowed to exceeded position limits due to Open Interest."))
    assert min_reject(E(110094, "Order notional value below the lower limit")) and not limit_reject(E(110094, "Order notional value below the lower limit"))
    assert risk_reject(E(110090, "Order placement failed as your position may exceed the max limit.")) and server_err(E(10000, "Server Timeout"))
    assert unsure(E(-1, "mạng tới Bybit lỗi: TimeoutError")) and unsure(E(10016, "Server error.")) and not unsure(E(10006, "Too many visits!"))
    assert not unsure(E(110007, "ab not enough for new order")) and permanent(E(UNSURE, "x")) and not permanent(E(-1, "mạng tới Bybit lỗi"))
    _p = parse_partial("/buy btc 3 2")
    assert _p and _p["missing"] == ["size"] and (_p["coin"], _p["tp"], _p["sl"]) == ("BTC", 3, 2) and _p["side"] == "Buy"
    assert fill_apply(_p, "100") == ({"coin": "BTC", "size": 100.0, "tp": 3.0, "sl": 2.0}, None)
    assert fill_apply(_p, "100 usdt")[0]["size"] == 100 and fill_apply(_p, "abc")[1] and fill_apply(_p, "100 5")[1] and fill_apply(_p, "0")[1]
    _p = parse_partial("/sell 100 3 2")
    assert _p and _p["missing"] == ["coin"] and (_p["size"], _p["tp"], _p["sl"]) == (100, 3, 2) and _p["side"] == "Sell"
    assert fill_apply(_p, "#eth")[0]["coin"] == "ETH" and fill_apply(_p, "btcusdt")[0]["coin"] == "BTC" and fill_apply(_p, "123")[1]
    _p = parse_partial("/buy #eth 1000 5")
    assert _p["missing"] == ["tp", "sl"] and _p["size"] == 1000 and _p["dropped"] == 5 and fill_apply(_p, "5 3")[0]["sl"] == 3
    assert parse_partial("/buy btc 1000")["missing"] == ["tp", "sl"] and parse_partial("/buy btc")["missing"] == ["size", "tp", "sl"]
    # --- khong doan: so co the la size hoac TP -> hoi lai tat ca cac so
    for _t in ("/buy btc 100", "/buy btc 50 5", "/buy btc 100 3", "/buy btc 20", "/buy btc 3", "/buy btc 50 5%", "/buy btc 3 1000"):
        _p = parse_partial(_t)
        assert _p and _p["missing"] == ["size", "tp", "sl"] and _p["redo"] and _p["warn"] and _p["size"] is None, _t
    assert parse_partial("/buy btc 5 3")["missing"] == ["size"] and parse_partial("/buy btc 5% 3%")["missing"] == ["size"]
    assert parse_partial("/buy btc 5.5 3")["missing"] == ["size", "tp", "sl"] and parse_partial("/buyall btc 5")["missing"] == ["tp", "sl"]
    assert parse_partial("/sell btc 50 100")["missing"] == ["size", "tp"] and parse_partial("/sell btc 50 100")["sl"] == 100
    # --- so chi la so, khong bao gio la coin; coin ten toan so phai co #
    assert parse_buy("/buy 4 1000 5 3") is None and "số" in parse_order("/buy 4 1000 5 3")["err"] and parse_allin("/buyall 4 5 3") is None
    assert parse_buy("/buy #4 1000 5 3") == {"coin": "4", "size": 1000.0, "tp": 5.0, "sl": 3.0} and parse_allin("/buyall #4 5 3")["coin"] == "4"
    assert parse_buy("/buy 4usdt.p 100 3 2")["coin"] == "4" and parse_partial("/buy 69 3 2")["missing"] == ["coin"] and parse_partial("/buy 69 3 2")["size"] == 69
    assert parse_order("/buy 4 3 2")["hint"] is None
    instruments["4USDT"] = {}
    assert "#4" in parse_order("/buy 4 3 2")["hint"] and "#4" in parse_order("/buy 4 1000 5 3")["hint"] and "#4" in parse_order("/buyall 4 5 3")["hint"]
    assert parse_order("/buy 69 3 2")["hint"] is None and "#4" in fill_apply(parse_partial("/buy 100 3 2"), "4")[1]
    assert fill_apply(parse_partial("/buy 100 3 2"), "#4")[0]["coin"] == "4"
    instruments.pop("4USDT")
    # --- so kieu 1.000 / gia tri khong the dat / don vi
    for _t in ("/buy btc 1.000 5 3", "/buy btc 1,000 5 3", "/buy btc 20.000 5 3", "/buy btc 1.000.000 5 3", "/buy btc 0 3 2"):
        _p = parse_partial(_t)
        assert _p and _p["missing"] == ["size"] and _p["redo"] and (_p["tp"], _p["sl"]) == (5, 3) or _t.endswith("0 3 2"), _t
    assert parse_partial("/buy btc 100 3 100")["missing"] == ["sl"] and parse_partial("/sell btc 100 150 2")["missing"] == ["tp"]
    assert parse_buy("/buy btc 100 150 2")["tp"] == 150 and parse_buy("/sell btc 100 3 150")["sl"] == 150
    assert parse_buy("/buy btc 100 3% 2%") == {"coin": "BTC", "size": 100.0, "tp": 3.0, "sl": 2.0} and parse_buy("/buy btc 100usdt 3 2")["size"] == 100
    assert parse_buy("/buy btc 100 usdt 3 2")["size"] == 100 and parse_partial("/buy btc 3% 100 2")["missing"] == ["size", "tp", "sl"]
    assert parse_buy("/buy btcusdt 100 3 2")["coin"] == "BTC" and parse_buy("/buy BTCUSDT.P 100 3 2")["coin"] == "BTC"
    assert parse_buy("/buy 1000pepe 100 3 2")["coin"] == "1000PEPE" and parse_buy("/buy 0g 100 3 2")["coin"] == "0G" and parse_buy("/buy 2z 9 3 2")["coin"] == "2Z"
    for _t, _w in (("/buy ảb 100 3 2", "tiếng Việt"), ("/buy btc 100 +3 -2", "dấu"), ("/buy 100 btc 3 2", "ngay sau lệnh"), ("/buy btc all 5 3", "/buyall"),
                   ("/buyall btc 1000 5 3", "không có size"), ("/buy btc 1e3 5 3", "2 chữ"), ("/buy btc 100 3 2 1", "Thừa số"), ("/buy 1 2 3 4", "Chưa có tên coin")):
        assert _w in parse_order(_t)["err"], (_t, parse_order(_t)["err"])
    assert parse_order("/buy")["err"] == "" and parse_order("/status") is None and parse_order("/buy 50 5")["err"].startswith("Thiếu tên coin")
    for _t, _v in (("1e3", None), ("inf", None), ("nan", None), ("1_000", None), ("-5", None), ("+5", None), ("１００", None), ("", None),
                   ("1,5", 1.5), ("0.500", 0.5), ("1000.000", 1000.0), ("007", 7.0)):
        assert read_num(_t)[0] == _v, _t
    assert read_num("1.000") == (None, "group") and read_num("12,500") == (None, "group") and group_reads("1.000") == [1000.0, 1.0]
    assert all(fill_cancel(x) for x in ("ko", "KO", "Huỷ", "hủy", "thôi", "cancel.", " no ")) and not any(fill_cancel(x) for x in ("btc", "kok", "now", ""))
    assert coin_cands("shib")[-1] == "SHIB1000USDT" and coin_cands("pepe")[1] == "1000PEPEUSDT" and coin_cands("4") == ["4USDT"]
    assert trail_parse("3") == (3, None, None) and trail_parse("3 200 4.10") == (3, 200, 4.1) and trail_parse("3 all 4.10", 4.0) == (3, None, 4.1)
    assert isinstance(trail_parse("3 4.10", 4.0), str) and trail_parse("3 4.10usdt", 4.0) == (3, 4.1, None) and trail_parse("3 20", 4.0) == (3, 20, None)
    assert trail_parse("3 all 96.000", 95500) == (3, None, 96000) and isinstance(trail_parse("3 all 96", 95500), str)
    assert isinstance(trail_parse("3 1.000", 50), str) and trail_parse("1e1") is None and trail_parse("inf") is None and trail_parse("3 nan") is None
    assert ctp_parse("50 -5") == (50, 5) and ctp_parse("50 +5") == (50, -5) and ctp_parse("50 0") == (50, 0) and ctp_parse("50, 5") is None
    assert ctp_parse("inf 5") is None and ctp_parse("1e2 5") is None and ctp_parse("50 nan") is None and ctp_parse("50") is None and ctp_parse("-50 5") is None
    assert parse_partial("/buy 3 2")["missing"] == ["coin", "size"] and fill_apply(parse_partial("/buy 3 2"), "btc 100")[0]["size"] == 100
    assert parse_partial("/buyall 10 2")["missing"] == ["coin"] and parse_partial("/sellall evaa")["missing"] == ["tp", "sl"]
    for _t in ("/buy", "/buy btc 100 3 2", "/buy btc 100 3 2 1", "/buy btc eth 3 2", "/buy 100 btc 3 2", "/buy btc -3 2",
               "/buyall btc 1 2 3", "/buyall", "/status btc 3 2", "/buy b$tc 3 2"):
        assert parse_partial(_t) is None, _t
    assert fill_names(["size"]) == "size" and fill_names(["tp", "sl"]) == "TP và SL" and fill_names(["size", "tp", "sl"]) == "size, TP và SL"
    assert fill_line(parse_partial("/sell btc 3 2")) == "Short BTC · TP -3% · SL +2%"
    assert fill_blocks(parse_partial("/buy btc 3 2")) and fill_blocks(parse_partial("/buyall 10 2")) and fill_blocks(parse_partial("/buy eth 1000 5"))
    instruments["TBTCUSDT"] = {"tick": D("0.1"), "step": D("0.001"), "min": D("0.001"), "maxlev": 100.0, "maxmkt": D("100"), "minval": 5}
    _h = round_hint("TBTCUSDT", 42505.67, 100)
    assert _h and "0.001 TBTC" in _h and "0.002 TBTC" in _h and "85.01" in _h and "0.003 TBTC" in _h and "129 USDT" in _h, _h
    assert round_hint("TBTCUSDT", 42505.67, 5000) is None and round_hint("TBTCUSDT", 42505.67, 85.1) is None
    _r = ["✅ Acc1: Short TBTCUSDT ~85.01 USDT"]
    assert any("bội số" in x for x in order_hints(_r, "TBTC", "TBTCUSDT", 42505.67, 3, 2, "/sell", None, 100))
    assert not any("quá lớn" in x for x in order_hints(_r, "TBTC", "TBTCUSDT", 42505.67, 3, 2, "/sell", None, 100))
    assert order_hints(_r, "TBTC", "TBTCUSDT", 42505.67, 3, 2, "/sell", None, 5000) == []
    instruments.pop("TBTCUSDT")
    assert ver_key("1.41.0") < ver_key("1.42.0") < ver_key("1.42.1") < ver_key("1.100.0")
    assert mask_key("abcd1234efgh5678") == "abcd…678" and "API" not in keys_text() and set(CFG_CMDS) >= {"/keys", "/addkey", "/delkey", "/env"}
    assert "Read-Only" in key_problem({"readOnly": 1}) and "Positions" in key_problem({"readOnly": 0, "permissions": {"ContractTrade": ["Order"]}})
    assert key_problem({"readOnly": 0, "permissions": {"ContractTrade": ["Order", "Position"]}}) == "" and key_problem({}) == ""
    assert asyncio.run(cfg_command("/unit", ["abc"], "1", 1)).startswith("Size 1") and asyncio.run(cfg_command("/env", ["x"], "1", 1)).startswith("Môi trường")
    # /buyb /sellb /closeb
    assert pair_addr("127.0.0.1:47101") == ("127.0.0.1", 47101) and pair_addr("0.0.0.0:47101") is None and pair_addr("") is None
    assert pair_num(500) == "500" and pair_num(1000000) == "1000000" and pair_num(0.5) == "0.5"
    assert pair_local("/buyb", "btc 500 5 1".split())[:2] == ("/buy btc 500 5 1", "/buy #BTC 500 5 1")
    assert pair_local("/sellb", "#4 100 3 2".split())[1] == "/sell #4 100 3 2"
    assert pair_local("/buyb", "btc 500".split())[2] and pair_local("/buyb", "btc 1.000 5 3".split())[2]
    assert pair_local("/closeb", [])[1] == "/close" and pair_local("/closeb", ["pepe"])[1] == "/close #PEPE"
    assert pair_local("/closeb", ["50"])[2] and pair_live("demo") is False and pair_live(None) is True
    _ins = dict(instruments); instruments.clear(); instruments.update({"SHIB1000USDT": {}, "1000PEPEUSDT": {}, "BTCUSDT": {}})
    try:
        assert pair_map("/buy #1000SHIB 100 3 2") == "/buy #SHIB 100 3 2" and pair_map("/buy #1000PEPE 100 3 2") == "/buy #1000PEPE 100 3 2"
        assert pair_map("/close #PEPE") == "/close #PEPE" and pair_map("/buy #BTC 9 3 2") == "/buy #BTC 9 3 2" and pair_map("/close") == "/close"
    finally:
        instruments.clear(); instruments.update(_ins)
    print("selftest ok", VERSION)


def restart():
    if os.environ.get("BYBITCOPY_LAUNCHER") or SERVER:
        os._exit(RESTART_CODE)          # start.bat se chay lai
    import subprocess
    env = dict(os.environ, BYBITCOPY_RESTARTED="1")
    subprocess.Popen([sys.executable, os.path.abspath(__file__)], env=env)
    os._exit(0)


@web.middleware
async def guard(req, handler):
    origin = req.headers.get("Origin")
    if req.method == "POST" and origin and urlparse(origin).netloc != req.host:
        return web.json_response({"ok": False, "msg": "forbidden"}, status=403)
    return await handler(req)


async def main():
    global http, tg_http
    load_cfg()
    http = aiohttp.ClientSession(
        timeout=aiohttp.ClientTimeout(total=10),
        connector=aiohttp.TCPConnector(limit=50, keepalive_timeout=60))
    global ws_http
    ws_http = aiohttp.ClientSession()
    for _ in range(2):
        order_lanes.append(aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=10), trace_configs=[lane_trace()],
            connector=aiohttp.TCPConnector(limit=40, keepalive_timeout=75)))
    tg_http = aiohttp.ClientSession(connector=aiohttp.TCPConnector(limit=20, keepalive_timeout=90))
    load_balance_log()
    rebuild_clients()
    await sync_time()
    try:
        n = await load_instruments()
        log(f"Đã tải {n} hợp đồng USDT perp ({cfg['env']})")
    except Exception as e:
        log(f"Tải danh sách hợp đồng lỗi: {e}")
    for k in ("tg_api_id", "tg_api_hash", "tg_phone", "channel_title"):
        cfg.pop(k, None)
    note_version_change()

    if SERVER:
        try:
            lp = asyncio.get_running_loop()
            for sg in (signal.SIGTERM, signal.SIGINT):
                lp.add_signal_handler(sg, lambda sg=sg: asyncio.ensure_future(graceful_stop(sg.name)))
        except Exception as e:
            log(f"Không gắn được tín hiệu dừng: {e}")
        if not cfg.get("update_note") and cfg.get("bot_token"):
            # lan dung truoc la dung em (deploy / bao tri / server reboot) -> khong lam phien; khong co dau do = su co
            if not cfg.get("clean_stop") and cfg.get("server_seen"):
                cfg["update_note"] = f"♻️ Tool vừa tự khởi động lại trên server (v{VERSION}) sau khi bị dừng đột ngột. Position và TP/SL trên Bybit không bị ảnh hưởng. Gõ /status để kiểm tra."
        cfg.pop("clean_stop", None)
        cfg["server_seen"] = True
        try:
            save_cfg()
        except Exception as e:
            log(f"⚠️ Không ghi được config.json ở {DATA_DIR}: {e}")

    app = web.Application(middlewares=[guard])
    app.add_routes([
        web.get("/", h_index), web.get("/api/state", h_state), web.get("/api/config", h_get_cfg),
        web.post("/api/config", h_save_cfg), web.post("/api/start", h_start),
        web.post("/api/stop", h_stop), web.post("/api/close", h_close),
        web.post("/api/manual", h_manual), web.post("/api/update", h_update),
    ])
    if PORT > 0:
        runner = web.AppRunner(app)
        await runner.setup()
        await web.TCPSite(runner, "127.0.0.1", PORT).start()
        log(f"Tool v{VERSION} đang chạy: http://127.0.0.1:{PORT}")
    else:
        log(f"Tool v{VERSION} đang chạy (server, không mở giao diện web — điều khiển qua Telegram)")
    sd_notify("READY=1")
    asyncio.create_task(watchdog_loop())
    if PORT > 0 and not SERVER and not os.environ.get("BYBITCOPY_RESTARTED"):
        try:
            webbrowser.open(f"http://127.0.0.1:{PORT}")
        except Exception:
            pass
    asyncio.create_task(status_loop())
    asyncio.create_task(bot_loop())
    asyncio.create_task(pair_loop())
    asyncio.create_task(tg_keepalive())
    asyncio.create_task(send_update_note())
    asyncio.create_task(clear_pending_later())
    asyncio.create_task(live_loop())
    asyncio.create_task(chart_loop())
    asyncio.create_task(chart_reset_once())
    asyncio.create_task(close_watch_loop())
    asyncio.create_task(plan_loop())
    asyncio.create_task(price_loop())
    asyncio.create_task(order_lane_loop())
    asyncio.create_task(ws_trade_loop())
    asyncio.create_task(margin_mode_loop())
    asyncio.create_task(risk_loop())
    asyncio.create_task(web_listen_loop())
    await asyncio.Event().wait()


HTML = r"""<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><title>Bybit Multi-Sub Copy</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{--bg:#0e1116;--card:#171b22;--line:#262c36;--tx:#e6e9ee;--mut:#8b94a3;--gr:#20c997;--rd:#ff5c5c;--yl:#f7a600;--bl:#4c8dff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--tx);font:14px/1.5 "Segoe UI",system-ui,sans-serif}
.wrap{max-width:1100px;margin:0 auto;padding:18px}
header{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:14px}
h1{font-size:19px;margin:0;margin-right:auto}h1 small{color:var(--mut);font-weight:400;font-size:12px}
h2{font-size:14px;margin:0 0 10px;color:var(--yl);text-transform:uppercase;letter-spacing:.05em}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px;margin-bottom:14px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:800px){.grid{grid-template-columns:1fr}}
button{border:0;border-radius:7px;padding:8px 14px;font:600 13px inherit;cursor:pointer;color:#fff;background:#2c3440}
button:hover{filter:brightness(1.15)}.b-gr{background:var(--gr);color:#04261b}.b-rd{background:var(--rd)}.b-yl{background:var(--yl);color:#231800}.b-bl{background:var(--bl)}
textarea{resize:vertical;font:12px/1.6 Consolas,monospace !important;white-space:pre;overflow-x:auto}
.secret{-webkit-text-security:disc}
input,select,textarea{width:100%;background:#0e1116;border:1px solid var(--line);border-radius:6px;color:var(--tx);padding:7px 9px;font:13px inherit}
label{display:block;color:var(--mut);font-size:12px;margin:8px 0 3px}
.row{display:flex;gap:8px;align-items:end}.row>*{flex:1}.row>button{flex:0 0 auto}
.pill{padding:4px 12px;border-radius:99px;font-weight:700;font-size:12px}.on{background:#0f3d2e;color:var(--gr)}.off{background:#43201f;color:var(--rd)}
.acc{display:flex;gap:10px;padding:8px 0;border-bottom:1px solid var(--line);font-variant-numeric:tabular-nums}
.acc:last-child{border:0}.acc b{flex:0 0 90px}.acc .bal{margin-left:auto;color:var(--mut);white-space:nowrap}
.pos{color:var(--gr)}.neg{color:var(--rd)}.mut{color:var(--mut)}
#logs{font:12px/1.55 Consolas,monospace;max-height:300px;overflow:auto;white-space:pre-wrap;color:#c3cad5}
.modes{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.mode{border:1px solid var(--line);border-radius:8px;padding:10px;cursor:pointer}.mode.sel{border-color:var(--yl);background:#221c0d}
.mode b{display:block}.mode span{color:var(--mut);font-size:12px}
.accrow{display:grid;grid-template-columns:90px 1fr 1fr;gap:6px;margin-bottom:6px}
#toast{position:fixed;right:18px;bottom:18px;background:#222a35;border:1px solid var(--line);padding:10px 14px;border-radius:8px;display:none;max-width:420px;white-space:pre-wrap}
</style></head><body><div class="wrap">
<header>
  <h1>Bybit Multi-Sub Copy <small>v__VERSION__</small></h1>
  <span id="run" class="pill off">ĐANG DỪNG</span>
  <button class="b-gr" onclick="post('/api/start')">▶ Start</button>
  <button onclick="post('/api/stop')">⏸ Stop</button>
  <button class="b-rd" onclick="if(confirm('Market close TOÀN BỘ position của tất cả sub account?'))post('/api/close')">🛑 Close All</button>
  <button class="b-yl" onclick="update()">⬆ Update New Ver</button>
</header>

<div class="card"><h2>Status</h2><div id="status" class="mut">Đang tải…</div>
  <div class="mut" style="margin-top:8px;font-size:12px">Nghe kênh: <span id="tgst"></span> · Kênh: <span id="chn"></span> · Bot điều khiển: <span id="botst"></span></div></div>

<div class="grid">
<div>
  <div class="card"><h2>Chế độ vào lệnh</h2>
    <div class="modes">
      <div class="mode" id="m-follow" onclick="setMode('follow')"><b>1 · Theo lệnh kênh</b><span>Lấy cả size, TP, SL từ tin nhắn</span></div>
      <div class="mode" id="m-custom" onclick="setMode('custom')"><b>2 · Chỉ theo coin</b><span>Size, TP, SL do tôi tự đặt</span></div>
    </div>
    <div id="box-follow"><label>Size 1 trong lệnh = bao nhiêu USDT position</label><input id="size_unit" type="number"></div>
    <div id="box-custom" class="row">
      <div><label>Position size (USDT)</label><input id="custom_size" type="number"></div>
      <div><label>Target Price (+%)</label><input id="custom_tp" type="number" step="0.1"></div>
      <div><label>Stop Loss (−%)</label><input id="custom_sl" type="number" step="0.1"></div>
    </div>
    <div style="margin-top:12px"><button class="b-bl" onclick="save()">💾 Lưu cài đặt</button></div>
  </div>

  <div class="card"><h2>Gửi lệnh bằng tay (lệnh thật)</h2>
    <div class="row"><input id="manual" placeholder="m #space 1 10 2"><button onclick="manual()">Gửi</button></div></div>

  <div class="card"><h2>Log</h2><div id="logs"></div></div>
</div>

<div>
  <div class="card"><h2>Sub account Bybit</h2>
    <label>Môi trường</label><select id="env"><option value="mainnet">Mainnet (tiền thật)</option><option value="demo">Demo Trading (thử nghiệm)</option><option value="testnet">Testnet</option></select>
    <label>Mỗi dòng 1 sub account, định dạng <b>apikey=apisecret</b> (dòng 1 = Acc1, dòng 2 = Acc2…)</label>
    <textarea id="acctxt" rows="6" spellcheck="false" placeholder="apikey=apisecret&#10;apikey=apisecret"></textarea>
  </div>

  <div class="card"><h2>Telegram — nghe kênh</h2>
    <label>Channel ID của kênh phát lệnh (@tenkenh nếu kênh công khai, hoặc -100…)</label><input id="channel_id">
    <div class="mut" style="font-size:12px;margin-top:6px">Trạng thái: <span id="tgst2"></span></div>
  </div>

  <div class="card"><h2>Bot Telegram điều khiển từ xa</h2>
    <label>Bot Token (từ @BotFather)</label><input id="bot_token" type="text" class="secret" autocomplete="off" data-lpignore="true" data-1p-ignore>
    <label>Chat ID chủ bot (nhắn bất kỳ cho bot để bot báo ID)</label><input id="bot_owner_id">
    <label>Kiểu tin nhắn của bot</label><select id="widgets"><option value="1">Rich message (bảng biểu)</option><option value="0">Chữ thường</option></select>
    <label>Đòn bẩy cho mọi lệnh (số, hoặc max = max của coin; trống = auto: tự tính thấp nhất vừa đủ cho size)</label><input id="allin_lev" placeholder="auto">
    <div class="mut" style="font-size:12px;margin-top:6px">Lệnh: /buyall #coin tp sl · /sellall #coin tp sl · /lev N · /start · /stop · /status · /buy #coin size tp sl · /close · /help</div>
  </div>

  <div class="card"><h2>Update</h2>
    <label>Link GitHub raw của file bybit_copy.py</label><input id="update_url" placeholder="https://raw.githubusercontent.com/&lt;user&gt;/&lt;repo&gt;/main/bybit_copy.py">
    <div class="mut" style="font-size:12px;margin-top:6px">Tool chỉ cập nhật khi bạn gõ /update cho bot hoặc bấm nút Update New Ver.</div>
  </div>
  <button class="b-bl" onclick="save()">💾 Lưu cài đặt</button>
</div>
</div></div><div id="toast"></div>
<script>
const $=id=>document.getElementById(id);let mode='follow',cfg={};
function toast(t){const e=$('toast');e.textContent=t;e.style.display='block';clearTimeout(toast.t);toast.t=setTimeout(()=>e.style.display='none',6000)}
async function post(u,b){try{const r=await fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b||{})});const j=await r.json();if(j.msg)toast(j.msg);refresh();return j}catch(e){toast('Lỗi: '+e)}}
function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function setMode(m){mode=m;$('m-follow').classList.toggle('sel',m=='follow');$('m-custom').classList.toggle('sel',m=='custom');$('box-follow').style.display=m=='follow'?'':'none';$('box-custom').style.display=m=='custom'?'flex':'none'}
async function loadCfg(){cfg=await(await fetch('/api/config')).json();
  for(const k of['env','size_unit','custom_size','custom_tp','custom_sl','bot_owner_id','update_url','channel_id','allin_lev'])$(k).value=cfg[k]??'';
  $('bot_token').placeholder=cfg.has_bot_token?'•••• đã lưu':'';
  $('widgets').value=cfg.widgets===false?'0':'1';
  $('acctxt').value=cfg.accounts.map(a=>a.key+'='+(a.has_secret?'••••••••':'')).join('\n');
  setMode(cfg.mode||'follow')}
function collect(){const accounts=$('acctxt').value.split('\n').map(l=>l.trim()).filter(l=>l).map((l,i)=>{const p=l.indexOf('=');const key=(p<0?l:l.slice(0,p)).trim();let secret=p<0?'':l.slice(p+1).trim();if(/^•+$/.test(secret))secret='';return{name:'Acc'+(i+1),key,secret}});
  const o={accounts,mode,widgets:$('widgets').value};
  for(const k of['env','size_unit','custom_size','custom_tp','custom_sl','bot_token','bot_owner_id','update_url','channel_id','allin_lev'])o[k]=$(k).value;return o}
async function save(){await post('/api/config',collect());toast('Đã lưu cài đặt');loadCfg()}
async function manual(){const t=$('manual').value.trim();if(!t)return;if(confirm('Gửi LỆNH THẬT: '+t+' ?'))post('/api/manual',{text:t})}
async function update(){const j=await post('/api/update');if(j&&j.restart)setTimeout(()=>location.reload(),5000)}
function lst(s){const l=s.listen;if(l.mode=='web')return l.ok?'✅ đang đọc kênh công khai':'⚠ '+(l.err||'đang kết nối…');if(l.mode=='bot')return s.bot?'qua bot (bot của bạn phải là admin kênh)':'⚠ ID dạng số cần bot của bạn làm admin kênh — hoặc nhập @tenkenh nếu kênh công khai';return '⚠ chưa nhập Channel ID'}
async function refresh(){try{const s=await(await fetch('/api/state')).json();
  $('run').textContent=s.running?'ĐANG CHẠY':'ĐANG DỪNG';$('run').className='pill '+(s.running?'on':'off');
  $('tgst').textContent=$('tgst2').textContent=lst(s);$('chn').textContent=s.channel||'chưa chọn';$('botst').textContent=!s.bot?'chưa cài':(s.botst.ok?'✅ '+s.botst.name:'⚠ '+(s.botst.err||'đang kết nối…'));
  $('status').innerHTML=s.accounts.length?s.accounts.map(a=>{let body;
    if(a.error)body=`<span class="neg">⚠ ${esc(a.error)}</span>`;
    else if(!a.positions.length)body='<span class="mut">không có position</span>';
    else body=a.positions.map(p=>{const c=p.pnl>=0?'pos':'neg';return `${p.side=='Buy'?'Long':'Short'} <b>${esc(p.symbol)}</b>, <span class="${c}">${p.pct>=0?'+':''}${p.pct.toFixed(2)}%</span>, <span class="${c}">${p.pnl>=0?'+':''}${p.pnl.toFixed(2)} USDT</span> <span class="mut">(x${esc(p.lev)})</span>`}).join('<br>');
    return `<div class="acc"><b>${esc(a.name)}:</b><div>${body}</div><div class="bal">${a.balance==null?'':'Khả dụng '+a.balance.toFixed(2)+' USDT'}</div></div>`}).join(''):'Chưa có sub account — nhập apikey=apisecret ở cột bên phải rồi bấm Lưu.';
  $('logs').textContent=s.logs.join('\n')}catch(e){$('run').textContent='MẤT KẾT NỐI TOOL';$('run').className='pill off'}}
loadCfg();refresh();setInterval(refresh,2000);
</script></body></html>
"""

if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    if sys.platform == "win32":
        try:
            asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        except Exception:
            pass
    if "--selftest" in sys.argv:
        selftest()
        sys.exit(0)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
    except Exception as e:
        # Ban vua update bi loi luc khoi dong -> tu quay ve ban cu roi chay lai
        import traceback
        traceback.print_exc()
        me = os.path.abspath(__file__)
        pend = ""
        try:
            with open(PENDING) as f:
                pend = f.read().strip()
        except Exception:
            pass
        if pend.startswith("git:"):
            try:
                _, old_sha, new_sha = pend.split(":")
                os.remove(PENDING)
                with open(BAD_COMMIT, "w") as f:
                    f.write(new_sha)
                ok_, out_ = git("reset", "-q", "--hard", old_sha)
                if ok_:
                    load_cfg()
                    cfg["update_note"] = f"⚠️ Bản {VERSION} lỗi khi khởi động ({type(e).__name__}: {str(e)[:80]}) — đã tự quay về bản cũ"
                    save_cfg()
                    print("Da quay ve ban cu (git), dang chay lai...")
                    restart()
                print("git reset loi:", out_)
            except Exception:
                traceback.print_exc()
        elif os.path.exists(PENDING) and os.path.exists(me + ".bak"):
            try:
                with open(me + ".bak", "r", encoding="utf-8") as f:
                    old = f.read()
                with open(me, "w", encoding="utf-8", newline="\n") as f:
                    f.write(old)
                os.remove(PENDING)
                load_cfg()
                cfg["update_note"] = f"⚠️ Bản {VERSION} lỗi khi khởi động ({type(e).__name__}: {str(e)[:80]}) — đã tự quay về bản cũ"
                save_cfg()
                print("Da quay ve ban cu, dang chay lai...")
                restart()
            except Exception:
                traceback.print_exc()
        raise
