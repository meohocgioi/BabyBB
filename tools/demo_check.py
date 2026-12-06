# Kiem tra tren Bybit DEMO: gia lap tin Telegram cua chu bot (bot tra loi THAT qua Telegram), vao/dong lenh that tren demo.
# Chay khi dich vu babybb-demo dang DUNG:  BABYBB_SERVER=1 BABYBB_PORT=0 BABYBB_DATA=/home/bot/babybb-demo-data .venv/bin/python tools/demo_check.py
import asyncio, os, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bybit_copy as b
assert "demo" in os.environ.get("BABYBB_DATA", ""), "chi chay voi thu muc du lieu cua ban demo"
calls = []
real_api = b.bot_api
async def spy(method, _timeout=8, _quiet=False, **p):
    r = await real_api(method, _timeout=_timeout, _quiet=_quiet, **p)
    if method != "getUpdates" and method != "getMe":
        txt = str(p.get("text") or p.get("caption") or "")
        calls.append((method, r.get("ok"), str(r.get("description") or "")[:80], txt.replace("\n", " | ")[:230]))
    return r
b.bot_api = spy
def pos():
    return {c.name: [(p["symbol"], p["side"], p["size"], p.get("tp"), p.get("sl"), p.get("lev")) for p in (b.status.get(c.name) or {}).get("positions", [])] for c in b.clients}
async def say(text, wait=4):
    calls.clear()
    u = {"update_id": 1, "message": {"chat": {"id": int(b.cfg["bot_owner_id"])}, "date": int(time.time()), "text": text}}
    t = time.time()
    try:
        await b.handle_update(u)
    except Exception as e:
        print("  !! EXC", type(e).__name__, e)
    await asyncio.sleep(wait)
    shown = "/addkey ***" if text.startswith("/addkey") else text
    print(f"\n>>> {shown}   [{time.time()-t-wait:.2f}s] pos={pos()}")
    for c in calls[:4]:
        print("   ", c[0], "ok" if c[1] else "FAIL " + c[2], "::", c[3])
    if len(calls) > 4: print(f"    (+{len(calls)-4} lời gọi Telegram nữa, lỗi: {sum(1 for c in calls if not c[1])})")
async def main():
    keep = asyncio.create_task(b.main())      # giu tham chieu, khong thi task bi don mat
    for _ in range(40):
        await asyncio.sleep(1)
        if b.botst.get("ok") and b.instruments and all((b.status.get(c.name) or {}).get("t") for c in b.clients): break
    print("ready:", b.VERSION, b.cfg["env"], b.botst.get("name"), len(b.instruments), pos())
    assert b.cfg["env"] == "demo"
    a = b.cfg["accounts"][0]; ks = a["key"] + "=" + a["secret"]
    for t, w in [("/help", 3), ("/keys", 2), ("/debug", 2), ("/setting", 3), ("/lev 10", 2),
                 ("/buy #btc 250 10 2", 6), ("/status", 8), ("/env testnet", 2), ("/delkey Acc1", 2),
                 ("/sell #eth 300 5 2", 6), ("/close #btc", 7), ("/close", 8),
                 ("/lev auto", 2), ("/buyall #sol 10 2", 7), ("/close", 8), ("/sellall #xrp 5 2", 7), ("/close", 8),
                 ("/per", 5), ("/mode custom", 2), ("/custom 500 5 2", 2), ("/mode follow", 2), ("/unit 1000", 2),
                 ("/channel @abcde_test", 2), ("/channel off", 2), ("/env demo", 2), ("/env", 2),
                 ("/addkey T2 " + ks, 4), ("/addkey Acc1 " + ks, 5), ("/addkey Acc1 abc=def", 3), ("/delkey nope", 2),
                 ("/buy btc", 3), ("/stop", 3), ("/start", 3), ("/stop", 3)]:
        await say(t, w)
    print("\nFINAL", pos(), "busy", b.busy["n"], "accounts", [x["name"] for x in b.cfg["accounts"]])
    os._exit(0)
asyncio.run(main())
