import base64
import json
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

import websocket

PDF = Path(sys.argv[1])
TYLKO = set(sys.argv[2:])
OUT = PDF / 'zrzuty'
PORT = 9333
USUN = r"""(() => { const vw=innerWidth*innerHeight; const usun=[]; for (const el of document.querySelectorAll('body *')) { const s=getComputedStyle(el); if (s.position!=='fixed') continue; const r=el.getBoundingClientRect(); if (r.width*r.height>0.3*vw || (/cookie|ciasteczk|zgod|prywatno|lokalizac/i.test(el.innerText||'') && r.height>40)) usun.push(el); } usun.forEach(e=>e.remove()); for (const e of [document.documentElement, document.body]) { e.style.overflow='auto'; e.style.filter='none'; } return usun.length + '|' + document.title; })()"""

profil = tempfile.mkdtemp(prefix='cdp_', dir='/tmp/claude-1000/s/272012694023/scratchpad')
chrome = subprocess.Popen(['google-chrome', '--headless=new', '--disable-gpu', f'--remote-debugging-port={PORT}',
                           f'--user-data-dir={profil}', '--window-size=1280,1181', '--lang=pl-PL', 'about:blank'],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try:
            cele = json.load(urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json'))
            strona = next(c for c in cele if c['type'] == 'page')
            break
        except Exception:
            time.sleep(0.2)
    ws = websocket.create_connection(strona['webSocketDebuggerUrl'], timeout=60, suppress_origin=True)
    nr = [0]

    def cmd(metoda, **params):
        nr[0] += 1
        ws.send(json.dumps({'id': nr[0], 'method': metoda, 'params': params}))
        while True:
            m = json.loads(ws.recv())
            if m.get('id') == nr[0]:
                return m.get('result', m.get('error'))

    cmd('Page.enable')
    cmd('Emulation.setDeviceMetricsOverride', width=1280, height=1181, deviceScaleFactor=1, mobile=False)
    produkty = json.loads((PDF / 'produkty.json').read_text())
    for p in produkty:
        if TYLKO and p['id'] not in TYLKO:
            continue
        cmd('Page.navigate', url=p['url'])
        time.sleep(7)
        r = cmd('Runtime.evaluate', expression=USUN, returnByValue=True)
        wynik = (r or {}).get('result', {}).get('value', '?')
        time.sleep(1.2)
        cmd('Runtime.evaluate', expression=USUN, returnByValue=True)
        time.sleep(0.5)
        zd = cmd('Page.captureScreenshot', format='jpeg', quality=75)
        if zd and 'data' in zd:
            (OUT / f"{p['id']}.jpeg").write_bytes(base64.b64decode(zd['data']))
        print(p['id'], p['sklep'], wynik, flush=True)
    ws.close()
finally:
    chrome.terminate()
    chrome.wait(timeout=10)
    subprocess.run(['rm', '-rf', profil])
