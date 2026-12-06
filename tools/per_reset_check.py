# Kiem tra /resetper tren Bybit DEMO: dong vai chu bot, Telegram gia (KHONG gui tin that), vao/dong 1 lenh nho that tren demo.
# Chay khi dich vu babybb-demo dang DUNG:
#   BABYBB_SERVER=1 BABYBB_PORT=0 BABYBB_DATA=/home/bot/babybb-demo-data .venv/bin/python tools/per_reset_check.py
import asyncio, os, re, sys, time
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
    for m, p in reversed(calls):
        kb = (p.get("reply_markup") or {}).get("inline_keyboard")
        if kb:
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


per = {}


async def build(*kinds):
    b._per_cache.clear()
    for k in kinds:
        per[k] = (await b.per_build(k))[0]


def total(k):
    m = re.search(r"Tổng: (\d+) lệnh", per.get(k) or "")
    return int(m.group(1)) if m else -1


async def main():
    keep = asyncio.create_task(b.main())
    for _ in range(40):
        await asyncio.sleep(1)
        if b.instruments and b.clients and all((b.status.get(c.name) or {}).get("t") for c in b.clients):
            break
    assert b.cfg["env"] == "demo"
    print("ready:", b.VERSION, b.cfg["env"], len(b.clients), "acc", flush=True)
    pf0 = b.per_from()
    await build("m")
    before = total("m")
    t = await say("/resetper")
    go = next((x["callback_data"] for x in keyboard() if x["callback_data"].startswith("pr:go:")), "")
    check("/resetper hỏi xác nhận (chưa reset)", "Reset /per" in t and go and b.per_from() == pf0)
    t = await press("pr:x", mid[0])
    check("   ✖️ Huỷ → không đổi gì", "Đã huỷ" in t and b.per_from() == pf0)
    await say("/resetper")
    go = next(x["callback_data"] for x in keyboard() if x["callback_data"].startswith("pr:go:"))
    m = mid[0]
    t = await press(go, m)
    pf1 = b.per_from()
    bk = b.cfg["per_resets"][-1].get("backup")
    check("   ✅ Reset → mốc mới = bây giờ, balance_log được sao lưu", "Đã reset /per" in t and time.time() - pf1 < 60
          and (not os.path.exists(b.BAL_LOG) or (bk and os.path.exists(os.path.join(b.DATA_DIR, bk)))), bk)
    print("   ↳", t.replace("\n", " | ")[:300])
    await press(go, m)
    check("   Bấm ✅ lần 2 → không reset thêm", b.per_from() == pf1)
    await build("d", "w", "m", "h")
    check("/per sau reset: 0 lệnh ở 1 day / week / month", total("d") == total("w") == total("m") == 0, f"trước reset {before} lệnh trong tháng")
    check("   Position History sau reset: trống", "reset /per" in per["h"])
    check("   Biểu đồ chỉ vẽ từ mốc reset", "từ reset" in per["m"] or "chưa đủ dữ liệu" in per["m"], per["m"].splitlines()[-1][:160])
    await say(f"/buy #{COIN.lower()} 250 10 2", 6)
    await say("/close", 8)
    await build("d", "m", "h")
    check("1 lệnh mở + đóng sau reset → /per tính đúng 1 lệnh", total("d") == total("m") == 1, f"{total('d')} / {total('m')}")
    check("   Position History có lệnh mới", COIN in per["h"])
    print("   ↳", per["m"].replace("\n", " | ")[:400])
    await say("/resetper")
    t = await press("pr:undo", mid[0])
    check("↩️ Quay về mốc cũ", "Đã bỏ lần reset" in t and b.per_from() == pf0)
    await build("m")
    check("   /per quay lại như trước (+ lệnh vừa đóng)", total("m") >= before + 1 if pf0 == 0 else total("m") >= 1, f"{before} → {total('m')}")
    bad = [r for r in results if not r[1]]
    print(f"\nKẾT QUẢ: {len(results) - len(bad)}/{len(results)} bước đạt", flush=True)
    os._exit(0 if not bad else 1)
asyncio.run(main())
