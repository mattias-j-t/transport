# Finds which stop codes get data from the info board server. Needs: pip install playwright && playwright install chromium
import asyncio, json
from playwright.async_api import async_playwright
codes = sorted(int(r.split(";")[1]) for r in open("stops.txt", encoding="utf-8-sig").read().splitlines()[1:] if len(r.split(";")) > 1 and r.split(";")[1])
JS = """async ([codes, wait]) => {
  const one = c => new Promise(res => {
    let got = new Set(), done = false;
    const ws = new WebSocket("wss://ee-tallinn-sign-parser.thoreb.com:17200");
    const fin = () => { if (done) return; done = true; try{ws.close(4666)}catch(e){}; res([c, [...got]]); };
    ws.onopen = () => {
      ws.send(JSON.stringify({cmd:"join", data:"ee-tallinn-sign-parser.thoreb.com:17200"}));
      ws.send(JSON.stringify({cmd:"join-room", data:{room:c, type:"stop", extendedScreen:null}}));
    };
    ws.onmessage = m => { try { const d = JSON.parse(m.data); if (d.cmd !== "server-heartbeat") got.add(d.cmd + (d.cmd==="iris-prognosis" ? ":" + (d.data||[]).length : "")); } catch(e){} };
    ws.onerror = () => { got.add("ERR"); fin(); };
    setTimeout(fin, wait);
  });
  return Promise.all(codes.map(one));
}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        await pg.goto("https://ee-tallinn-sign-parser.thoreb.com/InfoBoard/xhr/get_stops_data.php")
        out = {}
        for i in range(0, len(codes), 60):
            for c, got in await pg.evaluate(JS, [codes[i:i+60], 12000]):
                out[c] = got
            n = sum(1 for v in out.values() if any(g.startswith("iris") or g.startswith("info") for g in v))
            print(i + 60, "scanned,", n, "with data,", sum(1 for v in out.values() if "ERR" in v), "errors", flush=True)
            pass
        await b.close()
        json.dump(sorted(c for c, v in out.items() if any(g.startswith(("iris", "info")) for g in v)), open("boards.json", "w"))
asyncio.run(main())
