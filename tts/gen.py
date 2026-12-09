import asyncio, json, os, sys
import edge_tts
VOICE = os.environ.get('VOICE', 'ko-KR-SunHiNeural')
RATE = os.environ.get('RATE', '+0%')
items = json.load(open('tts/narr.json'))
os.makedirs('tts/audio', exist_ok=True)
async def one(it):
    for k in range(4):
        try:
            c = edge_tts.Communicate(it['text'], VOICE, rate=RATE)
            await c.save(f"tts/audio/{it['id']}.mp3"); return
        except Exception as e:
            print('retry', it['id'], e); await asyncio.sleep(3)
    raise SystemExit('failed ' + it['id'])
async def main():
    for it in items: await one(it)
asyncio.run(main())
print('ok', len(items))
