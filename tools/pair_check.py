# Kiem tra /buyb /sellb /closeb tren DEMO: ban nay (BabyBB, Bybit Demo) + BBB demo dang chay (Binance Demo) qua cong noi 2 bot.
# Chay khi dich vu babybb-demo dang DUNG va bbb-demo dang CHAY, cung bien PAIR_* nhu dich vu:
#   BABYBB_SERVER=1 BABYBB_PORT=0 BABYBB_DATA=/home/bot/babybb-demo-data PAIR_LISTEN=127.0.0.1:47201 PAIR_PEER=127.0.0.1:47202 \
#   PAIR_SECRET_FILE=/home/bot/.pair-demo.secret .venv/bin/python tools/pair_check.py
import asyncio, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bybit_copy as b
assert "demo" in os.environ.get("BABYBB_DATA", ""), "chi chay voi thu muc du lieu cua ban demo"
calls = []
real_api = b.bot_api
async def spy(method, _timeout=8, _quiet=False, **p):
    r = await real_api(method, _timeout=_timeout, _quiet=_quiet, **p)
    if method not in ("getUpdates", "getMe"):
        calls.append((method, r.get("ok"), str(p.get("text") or "").replace("\n", " | ")[:400]))
    return r
b.bot_api = spy
def pos():
    return {c.name: [(p["symbol"], p["side"], p["size"]) for p in (b.status.get(c.name) or {}).get("positions", [])] for c in b.clients}
async def say(text, wait):
    calls.clear()
    t = time.time()
    await b.handle_update({"update_id": 1, "message": {"chat": {"id": int(b.cfg["bot_owner_id"])}, "date": int(t), "text": text}})
    await asyncio.sleep(wait)
    await asyncio.gather(*(b.refresh_one(c) for c in b.clients))
    print(f"\n>>> {text}   pos={pos()}")
    for c in calls:
        if c[0] in ("sendMessage", "sendRichMessage") and c[2]:
            print("   ", "ok" if c[1] else "FAIL", "::", c[2])
async def main():
    keep = asyncio.create_task(b.main())
    for _ in range(40):
        await asyncio.sleep(1)
        if b.botst.get("ok") and b.instruments and all((b.status.get(c.name) or {}).get("t") for c in b.clients):
            break
    assert b.cfg["env"] == "demo"
    print("ready:", b.VERSION, b.cfg["env"], b.botst.get("name"), pos())
    for t, w in [("/buyb btc 500", 3), ("/closeb 50", 3), ("/BuyB #btc 200 5 2", 12), ("/sellb eth 300 5 2", 12),
                 ("/buyb shib1000 100 5 2", 12), ("/closeb #btc", 12), ("/closeb eth", 12), ("/closeb #shib1000", 12)]:
        await say(t, w)
    print("\nFINAL", pos())
    os._exit(0)
asyncio.run(main())
