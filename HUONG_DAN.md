# Bybit Multi-Sub Copy — Hướng dẫn cài đặt

## 1. Chạy tool
Chỉ cần **một file**: `BabyBB.bat`. Tải về, để ở Desktop, bấm đúp để chạy.
- Lần đầu file tự tải tool, tự cài thư viện (và thử tự cài Python nếu máy chưa có).
- Trình duyệt tự mở http://127.0.0.1:8787. Giữ cửa sổ đen mở trong lúc dùng; đóng cửa sổ đen = tắt tool.
- Mọi thứ khác (code, cài đặt, API key) nằm trong thư mục `C:\Users\<tên bạn>\BabyBB` — bạn không cần đụng vào.

## 2. Sub account Bybit
Với **từng** sub account: đăng nhập sub → API Management → tạo API key
- Quyền: chỉ **Contract – Orders + Positions** (Read-Write). **Không** bật Withdraw/Transfer.
- Nên khoá IP theo IP nhà bạn.
- Sub account phải là **Unified Trading Account**, position mode **One-Way**.

Dán vào ô Sub account, mỗi dòng một sub theo dạng `apikey=apisecret` (dòng 1 = Acc1, dòng 2 = Acc2…) → **Lưu cài đặt**. Thẻ Status sẽ hiện số dư từng acc.

> Nên thử trước ở môi trường **Demo Trading** (tạo API key trong chế độ Demo của Bybit) rồi mới chuyển Mainnet.

## 3. Nghe kênh Telegram
Chỉ cần nhập **Channel ID** → **Lưu cài đặt**. Tool không đăng nhập tài khoản Telegram của bạn.

- **Kênh công khai** (có @tenkenh): nhập `@tenkenh`. Tool đọc trang xem trước công khai của kênh, kiểm tra mỗi giây. Có thể trễ vài giây so với lúc tin được đăng.
- **Kênh riêng tư** (chỉ có ID dạng `-100…`): chỉ nghe được khi chủ kênh thêm bot điều khiển của bạn (mục 4) làm admin kênh. Cách này cũng nhanh hơn cho kênh công khai.

## 4. Bot điều khiển từ xa
1. Nhắn @BotFather → `/newbot` → lấy **Bot Token**, dán vào tool → Lưu.
2. Nhắn bất kỳ cho bot của bạn → bot trả về **Chat ID** → dán vào ô "Chat ID chủ bot" → Lưu.
3. Lệnh: `/start` chạy · `/stop` dừng · `/status` xem PnL · `/close` market close tất cả · `/help` xem danh sách lệnh.
4. Mở lệnh tay: `/buy #coin size tp sl` — ví dụ `/buy #eth 1000 10 2` = Long ETHUSDT 1000 USDT, TP +10%, SL −2% so với giá entry. Lệnh này chạy cả khi bot đang dừng.
5. Vào max size: `/buyall #coin tp sl` mở Long, `/sellall #coin tp sl` mở Short — ví dụ `/buyall #evaa 10 2`. Mỗi acc dùng toàn bộ vốn khả dụng × đòn bẩy max của coin (vd EVAA x4), không cần đặt `/lev` trước. Tool chừa khoảng 3% vốn + phí để lệnh không bị từ chối. `/lev N` chỉ áp dụng cho `/buy`, `/sell` và lệnh kênh.

Bot cũng tự báo về Telegram mỗi khi tool vào lệnh.

## 5. Nút Update New Ver
Link update đã gắn sẵn vào repo https://github.com/meohocgioi/BabyBB — không cần dán gì.
Mỗi khi có bản mới được đẩy lên repo, bấm **Update New Ver** → tool tự tải, kiểm tra và khởi động lại. Cài đặt của bạn giữ nguyên.

Cập nhật từ xa: gõ `/update` cho bot Telegram. Tool tải bản mới, chạy thử, thay file, khởi động lại, rồi bot gửi change log. Bản mới lỗi khi khởi động thì tool tự quay về bản cũ. Tool **không** tự cập nhật khi bạn chưa ra lệnh.

API key **không** nằm trong `bybit_copy.py` mà nằm trong `config.json` trên máy bạn — đừng bao giờ upload `config.json` lên GitHub.

## 6. Cách tool vào lệnh
- Lệnh: `m #coin size tp sl` — ví dụ `m #space 1 10 2` = Long SPACEUSDT, position 1000 USDT, TP +10%, SL −2%.
- Nếu đã đặt `/lev N`: mọi lệnh dùng đòn bẩy đó (size không đổi, chỉ ký quỹ giảm); size cần cao hơn thì tool tự nâng.
- Nếu chưa đặt `/lev`: đòn bẩy tự tính = nhỏ nhất đủ mở position với số dư khả dụng (trừ hao 5% cho phí). Số dư 100 USDT, size 1000 → x11.
- Nếu vượt max đòn bẩy của coin, tool tự giảm size xuống mức tối đa mở được và ghi rõ trong log.
- Tốc độ: giá và số dư được cập nhật sẵn ở nền, đòn bẩy được đặt song song với lệnh, nên mỗi acc chỉ cần một lượt gửi tới Bybit. Con số "ms" trong tin báo là thời gian từ lúc tool nhận lệnh tới lúc cả 5 acc được Bybit xác nhận.
- TP/SL gắn ngay vào lệnh market, sau khi khớp được chỉnh lại theo đúng giá entry thực tế.
- Tool chỉ vào lệnh khi đang **ĐANG CHẠY**; tin cũ hơn 60 giây bị bỏ qua.

## 7. Chạy trên server Linux (AWS) 24/7
Tool chạy như một dịch vụ `systemd` (file mẫu: `deploy/babybb.service`), không cần giao diện web — mọi thứ làm qua bot Telegram.

- Cài đặt và API key nằm ở `/home/bot/babybb-data/config.json` (ngoài thư mục code, chỉ user `bot` đọc được).
- Cài đặt qua Telegram: `/keys` · `/addkey Acc1 apikey=apisecret` (tin chứa key bị xoá ngay) · `/delkey Acc1` · `/env mainnet|demo|testnet` · `/channel @kenh` · `/mode follow|custom` · `/unit 1000` · `/custom 1000 10 2`.
- Cập nhật: bản mới được gộp vào nhánh `main` thì server tự cài trong khoảng 2 phút (`deploy/bot-autodeploy`), hoặc gõ `/update` để cài ngay. Bản mới luôn được chạy thử trước; lỗi khi khởi động thì tự quay về bản cũ.
- Tool tự chạy lại khi lỗi, khi bị treo quá 120 giây, và khi server khởi động lại. Khởi động lại ngoài ý muốn thì bot báo qua Telegram.
- Khi được yêu cầu dừng, tool chờ lệnh đang vào/đóng xong rồi mới dừng. Position và TP/SL nằm trên Bybit nên không bị ảnh hưởng khi tool khởi động lại.
- Trước khi bật trên server, phải tắt hẳn tool trên máy cũ: hai nơi cùng chạy một bot Telegram sẽ tranh lệnh của nhau.
