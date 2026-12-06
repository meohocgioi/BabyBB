# Kiem tra /rename tren Bybit DEMO: dong vai chu bot, Telegram gia (KHONG gui tin that), vao/dong 1 lenh nho that tren demo.
# Chay khi dich vu babybb-demo dang DUNG:
#   BABYBB_SERVER=1 BABYBB_PORT=0 BABYBB_DATA=/home/bot/babybb-demo-data .venv/bin/python tools/rename_check.py
import asyncio, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bybit_copy as b
assert "demo" in os.environ.get("BABYBB_DATA", ""), "chi chay voi thu muc du lieu cua ban demo"
COIN = os.environ.get("DEMO_COIN", "ETH")
calls, mid, results = [], [7000], []


def _strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in ("type", "callback_data", "align", "size", "media"):
                yield from _strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from _strings(v)


async def fake_api(method, _timeout=8, _quiet=False, **p):
    if method == "getUpdates":
        await asyncio.sleep(3)
        return {"ok": True, "result": []}
    if method == "getMe":
        return {"ok": True, "result": {"id": 1, "username": "per_reset_check", "first_name": "check"}}
    calls.append((method, p))
    if method.startswith("send"):
        mid[0] += 1
    return {"ok": True, "result": {"message_id": mid[0]} if method.startswith(("send", "edit")) else True}


async def fake_form(method, fields, files, _timeout=25):
    return await fake_api(method, **fields)
b.bot_api, b.bot_form = fake_api, fake_form


def texts(n):
    return "\n".join(str(p.get("text") or "") + " ".join(_strings(p.get("rich_message") or {})) for m, p in calls[n:]
                     if m != "answerCallbackQuery")


def keyboard():
    """Nut cua tin /rename gan nhat (tin /status tu cap nhat cung co nut nen phai loc)"""
    for m, p in reversed(calls):
        kb = (p.get("reply_markup") or {}).get("inline_keyboard")
        if kb and any(str(x.get("callback_data", "")).startswith("rn:") for row in kb for x in row):
            return [x for row in kb for x in row]
    return []


def check(step, ok, note=""):
    results.append((step, bool(ok)))
    print(f"{'✅' if ok else '❌'} {step}" + (f" — {note}" if note else ""), flush=True)


async def say(text, wait=3):
    n = len(calls)
    owner = int(b.cfg["bot_owner_id"])
    await b.handle_update({"update_id": 1, "message": {"chat": {"id": owner}, "from": {"id": owner}, "date": int(time.time()), "text": text}})
    await asyncio.sleep(wait)
    return texts(n)


async def press(data, m, wait=2):
    n = len(calls)
    owner = int(b.cfg["bot_owner_id"])
    await b.handle_callback({"id": "1", "data": data, "from": {"id": owner}, "message": {"message_id": m, "chat": {"id": owner}}})
    await asyncio.sleep(wait)
    return texts(n)



NEW = "rnchk"


class AllOpen:
    """Position History: mo chi tiet moi lenh (de thay ten tung acc)"""
    def __contains__(self, k):
        return True

    def __bool__(self):
        return True


async def hist():
    b._per_cache.clear()
    r = await b.per_build("h", opened=AllOpen())
    return r[0] + json.dumps(r[1], ensure_ascii=False)


def leftovers(old):
    """Cho nao trong config (bo nho + file) / bo nho dang chay con ten cu"""
    out = []
    for k in ("accounts", "plans", "tpsl_live", "tpsl_hist", "lev_known", "realized"):
        s = json.dumps(b.cfg.get(k), ensure_ascii=False)
        if f'"{old}"' in s or f'"{old}:' in s or f'"{old}|' in s or f'trail:{old}:' in s:
            out.append("cfg." + k)
    disk = open(b.CONFIG_PATH, encoding="utf-8").read()
    if f'"{old}"' in disk or f'"{old}:' in disk or f'"{old}|' in disk or f'trail:{old}:' in disk:
        out.append("config.json")
    if old in b.status or any(c.name == old for c in b.clients) or old in b.ws_trade or old in b.pos_dirty \
            or old in b.margin_mode or old in b.hedge_accs or any(k[0] == old for k in b.lev_cache) or any(k[0] == old for k in b._per_cache):
        out.append("memory")
    return out


async def main():
    keep = asyncio.create_task(b.main())
    for _ in range(40):
        await asyncio.sleep(1)
        if b.instruments and b.clients and all((b.status.get(c.name) or {}).get("t") for c in b.clients):
            break
    assert b.cfg["env"] == "demo"
    old = b.clients[0].name
    print("ready:", b.VERSION, b.cfg["env"], [c.name for c in b.clients], flush=True)
    sym = COIN.upper() + "USDT"
    await say(f"/buy #{COIN.lower()} 250 10 2", 8)
    await b.apply_template("p1", sym)
    await asyncio.sleep(5)
    h0 = await hist()
    had = {k: [x for x in (b.cfg.get(k) or {}) if x.startswith((old + ":", "trail:" + old + ":", old + "|"))]
           for k in ("plans", "tpsl_live", "lev_known")}
    check("Chuẩn bị: có position + Order Template + TP/SL ghi theo tên acc", all(had.values()), str(had))
    t = await say("/rename")
    check("/rename thiếu tên → hướng dẫn + danh sách acc", "Cách dùng" in t and old in t)
    t = await say(f"/rename khongco {NEW}")
    check("/rename acc không có → báo lỗi", "Không có acc" in t)
    t = await say(f"/rename {old} a.b")
    check("/rename tên mới có ký tự lạ → báo lỗi", "Tên mới chỉ gồm" in t)
    if len(b.clients) > 1:
        t = await say(f"/rename {old} {b.clients[1].name.lower()}")
        check("/rename trùng tên acc khác → báo lỗi", "đã có acc khác" in t)
    t = await say(f"/rename {old.lower()} {NEW}")
    go = next((x["callback_data"] for x in keyboard() if x["callback_data"].startswith("rn:go:")), "")
    check("/rename hỏi xác nhận (chưa đổi, không phân biệt hoa thường)", go and "Đổi tên acc" in t and b.clients[0].name == old, t[:200])
    t = await press("rn:x", mid[0])
    check("   ✖️ Huỷ → không đổi gì", "Đã huỷ" in t and b.clients[0].name == old)
    await say(f"/rename {old} {NEW}")
    go = next(x["callback_data"] for x in keyboard() if x["callback_data"].startswith("rn:go:"))
    m = mid[0]
    t = await press(go, m)
    check("   ✅ Đổi tên", "Đã đổi tên" in t and NEW in t and b.clients[0].name == NEW, t.replace("\n", " | ")[:200])
    t = await press(go, m)
    check("   Bấm ✅ lần 2 → không đổi thêm", b.clients[0].name == NEW and [c.name for c in b.clients].count(NEW) == 1)
    lo = leftovers(old)
    check("Không còn tên cũ trong config, config.json, bộ nhớ", not lo, str(lo))
    check("   Order Template / TP-SL / đòn bẩy đã chuyển sang tên mới",
          all(any(x.startswith((NEW + ":", "trail:" + NEW + ":", NEW + "|")) for x in (b.cfg.get(k) or {})) for k in had))
    t = await say("/keys")
    check("/keys hiện tên mới", NEW in t and f"• {old}:" not in t)
    await asyncio.sleep(4)
    t = b.status_text()
    check("/status hiện tên mới", NEW in t and not re.search(rf"\b{re.escape(old)}\b", t))
    h1 = await hist()
    check("Position History cũ hiện tên mới", NEW in h1 and not re.search(rf"\b{re.escape(old)}\b", h1),
          f"trước khi đổi có tên cũ: {bool(re.search(rf'{re.escape(old)}', h0))}")
    t = await say("/close", 10)
    check("Báo cáo đóng lệnh dùng tên mới", NEW in t and not re.search(rf"\b{re.escape(old)}\b", t), t.replace("\n", " | ")[:200])
    h2 = await hist()
    check("Position History (có lệnh vừa đóng) dùng tên mới", NEW in h2 and not re.search(rf"\b{re.escape(old)}\b", h2))
    for k in "dm":
        b._per_cache.clear()
        p = (lambda r: r[0] + json.dumps(r[1], ensure_ascii=False))(await b.per_build(k))
        check(f"/per {k} dùng tên mới", NEW in p and not re.search(rf"\b{re.escape(old)}\b", p))
    await say(f"/rename {NEW} {old}")
    go = next(x["callback_data"] for x in keyboard() if x["callback_data"].startswith("rn:go:"))
    await press(go, mid[0])
    check(f"Đổi lại {NEW} → {old}: sạch tên tạm", b.clients[0].name == old and not leftovers(NEW), str(leftovers(NEW)))
    bad = [r for r in results if not r[1]]
    print(f"\nKẾT QUẢ: {len(results) - len(bad)}/{len(results)} bước đạt", flush=True)
    os._exit(0 if not bad else 1)
asyncio.run(main())
