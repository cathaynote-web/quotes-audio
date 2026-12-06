# Eye Part 1 — 2026-12-06
import asyncio,base64,os,html,shutil,edge_tts,sys,json,subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/workspace/daily-english/medical")
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-12-06")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
LESSON_NO=11; SYS_KEY="eye"; SYS_EN="Eye"; SYS_ZH="眼睛"; ICON="👁️"
subprocess.run([sys.executable,f"{ROOT}/2026-12-06/eye-diagram-gen.py"],check=True)
IMG_SVG=f"{ROOT}/2026-12-06/eye-diagram.svg"
IMG=None
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的眼球剖面示意圖（光線經角膜、瞳孔、水晶體，穿過玻璃體聚焦在視網膜的黃斑部；非實際比例，供語言學習用）。點圖上的英文標籤就能聽發音 🔊。'
parts=[
("Cornea","角膜"),
("Iris","虹膜"),
("Pupil","瞳孔"),
("Lens","水晶體"),
("Retina","視網膜"),
("Macula","黃斑部"),
("Optic nerve","視神經"),
("Vitreous body","玻璃體"),
]
terms=[
("Cataract","","ˈkætərækt","白內障",[("cata-","向下"),("-ract","衝下（希臘文「瀑布、落下的閘門」）")],"眼睛裡的水晶體變混濁，看東西霧霧的、怕光、夜間眩光，老化是最常見原因。手術把混濁的水晶體打碎吸出、換上人工水晶體（IOL），效果通常很好。","Diagnosis: Senile cataract OU; s/p phacoemulsification with IOL implantation, right eye.","診斷：雙眼老年性白內障；右眼已接受超音波乳化術及人工水晶體植入。"),
("Glaucoma","","ɡlɔːˈkoʊmə","青光眼",[("glauc/o","灰藍色"),("-oma","病狀（這裡不是腫瘤）")],"視神經慢慢受損、視野從周邊開始缺損，常和眼壓偏高有關。最常見的是隅角開放型（POAG），初期幾乎沒症狀，需要長期點眼藥水控制眼壓；已失去的視野無法恢復。","Diagnosis: Primary open-angle glaucoma (POAG) OU; IOP controlled with eye drops.","診斷：雙眼原發性隅角開放型青光眼；以眼藥水控制眼壓中。"),
("Diabetic retinopathy","DR","ˌdaɪəˈbɛtɪk ˌrɛtɪˈnɑːpəθi","糖尿病視網膜病變",[("diabet/o","糖尿病"),("-ic","…的"),("retin/o","視網膜"),("-pathy","病變")],"長期血糖高傷害視網膜的小血管，造成出血、滲出。分成非增殖性（NPDR）和增殖性（PDR）；增殖性會長出脆弱的新生血管，可能玻璃體出血或視網膜剝離。合併黃斑部水腫時視力會變差。","Fundus: Moderate non-proliferative diabetic retinopathy (NPDR) without macular edema OU.","眼底：雙眼中度非增殖性糖尿病視網膜病變，無黃斑部水腫。"),
("Age-related macular degeneration","AMD","eɪdʒ rɪˈleɪtɪd ˈmækjələr dɪˌdʒɛnəˈreɪʃən","老年性黃斑部病變",[("macul/o","斑點"),("-ar","…的"),("de-","向下、離開"),("gener/o","產生"),("-ation","過程")],"視網膜中心負責看清楚的黃斑部老化退化，看東西中間模糊、直線變彎曲。分乾性（較常見、進展慢）和濕性（長出脈絡膜新生血管，需要眼內注射抗 VEGF 藥物）。","Impression: Neovascular (wet) AMD, left eye; intravitreal anti-VEGF injection recommended.","印象：左眼新生血管型（濕性）老年性黃斑部病變；建議玻璃體內注射抗血管內皮生長因子藥物。"),
("High myopia","","haɪ maɪˈoʊpiə","高度近視",[("my/o","閉眼、瞇眼（希臘文 myein）"),("-opia","視力的狀況")],"近視度數很深，通常指 600 度以上（-6.00 D；也有定義用 500 度）。眼軸被拉長、視網膜變薄，比較容易發生視網膜裂孔或剝離、近視性黃斑部病變和青光眼。台灣很常見。","Assessment: High myopia, -8.00 D OU, with myopic fundus changes.","評估：雙眼高度近視（-8.00 D，即約 800 度），伴近視性眼底變化。"),
("Retinal detachment","RD","ˈrɛtɪnəl dɪˈtætʃmənt","視網膜剝離",[("retin/o","視網膜"),("-al","…的"),("de-","分開"),("tach","附著"),("-ment","狀態")],"視網膜從眼球後壁掀起來。常先出現飛蚊突然變多、閃光，接著像有窗簾遮住一部分視野。這是眼科急症，要儘快雷射或手術；高度近視的人風險較高。","Diagnosis: Retinal detachment, right eye, macula-on; s/p vitrectomy with gas tamponade.","診斷：右眼視網膜剝離，黃斑部未剝離；已接受玻璃體切除術及氣體填塞。"),
]
report=[
("Intraocular pressure (IOP)","ˌɪntrəˈɑːkjələr ˈprɛʃər","眼內壓（眼壓）",[("intra-","在…裡面"),("ocul/o","眼睛"),("-ar","…的")],"IOP: 24 mmHg OD, 23 mmHg OS (normal range about 10–21 mmHg).","眼壓：右眼 24 mmHg，左眼 23 mmHg（正常約 10–21 mmHg）。"),
("Cup-to-disc ratio (C/D ratio)","kʌp tə dɪsk ˈreɪʃioʊ","杯盤比（視神經盤中央凹陷的比例）",[("cup","杯（中央凹陷）"),("disc","盤（視神經盤）"),("ratio","比例")],"Fundus: C/D ratio 0.7 OD, 0.4 OS; suspicious for glaucoma, right eye.","眼底：杯盤比右眼 0.7、左眼 0.4；右眼疑似青光眼。"),
("OD / OS / OU","oʊ diː / oʊ ɛs / oʊ juː","右眼／左眼／雙眼（拉丁文縮寫）",[("OD = oculus dexter","右眼"),("OS = oculus sinister","左眼"),("OU = oculus uterque","雙眼")],"Lens: Nuclear cataract OU, denser OS.","水晶體：雙眼核性白內障，左眼較濃。","O D, O S, O U"),
]
review=[
("cata-","catta","向下","catabolism","分解代謝"),
("retin/o","retino","視網膜","retinoblastoma","視網膜母細胞瘤"),
("-pathy","pathee","病變","neuropathy","神經病變"),
("macul/o","mackyoolo","斑點","macule","斑疹（平的斑點）"),
("de-","dee","向下、離開、分開","dehydration","脫水"),
("gener/o","jenero","產生","regenerate","再生"),
("-opia","oh pee uh","視力的狀況","hyperopia","遠視"),
("intra-","intra","在…裡面","intravenous","靜脈內的"),
("ocul/o","ockyoolo","眼睛","ocular","眼睛的"),
("-al","al","…的","visual","視覺的"),
]
PENDING="""eye part 2 (next run)
Diagnoses: Dry eye disease 乾眼症; Pterygium 翼狀胬肉; Retinal vein occlusion (RVO) 視網膜靜脈阻塞; Uveitis 葡萄膜炎; Amblyopia 弱視; Posterior vitreous detachment (PVD) / floaters 後玻璃體剝離（飛蚊症）
Report words: Best-corrected visual acuity (BCVA) 最佳矯正視力; Optical coherence tomography (OCT) 光學同調斷層掃描; Drusen 隱結（玻璃膜疣）
Diagram: fresh close-up fundus view (optic disc, cup, macula, fovea, retinal artery/vein, etc.)
Build script reference: /workspace/daily-english/medical/build-2026-12-06.py
"""
# ===== BUILD =====
jobs={}
def btn(text,name):
  jobs[name]=text; return f'<button onclick="play(\'{name}\')">▶</button>'
def tts(item):
  name,text=item; f=f"{out}/{name}.mp3"
  err=None
  for _ in range(3):
    try:
      asyncio.run(edge_tts.Communicate(text,"en-US-JennyNeural",rate="-10%").save(f))
      if os.path.getsize(f)>0: break
    except Exception as e: err=e
  else:
    raise RuntimeError(f"TTS failed for {name}: {err}")
  return name,base64.b64encode(open(f,"rb").read()).decode()
img64=None if IMG_SVG else base64.b64encode(open(IMG,"rb").read()).decode()
CSS='''body{font-family:-apple-system,"PingFang TC","Noto Sans TC",sans-serif;max-width:720px;margin:20px auto;padding:0 16px;background:#f7f9fb;color:#222}h1{font-size:22px}h2{font-size:18px;margin-top:28px;border-bottom:2px solid #9fc3e6;padding-bottom:4px}
.card{background:#fff;border-radius:12px;padding:14px 16px;margin:12px 0;box-shadow:0 1px 3px #0001}button{border:none;background:#2e7bbf;color:#fff;border-radius:50%;width:38px;height:38px;font-size:15px;cursor:pointer;vertical-align:middle;margin-right:8px;flex-shrink:0}
.t{font-size:19px;font-weight:700}.ipa{color:#777;font-family:serif}.zh{color:#1f5f99;font-weight:600}.parts span{display:inline-block;background:#e8f1fb;border-radius:8px;padding:3px 8px;margin:3px 3px 0 0;font-size:14px}.ex{display:flex;align-items:center;margin-top:8px;background:#f5f7fa;border-radius:8px;padding:6px;font-family:Menlo,Consolas,monospace,sans-serif;font-size:14px}.small{color:#666;font-size:13px;font-family:-apple-system,"PingFang TC",sans-serif}
.lab{display:flex;align-items:center;padding:3px 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}@media(max-width:520px){.grid{grid-template-columns:1fr}}table{border-collapse:collapse;width:100%;font-size:14px}td{border-bottom:1px solid #eee;padding:5px}.box{background:#fff8e1;border:2px solid #f0c36d;border-radius:12px;padding:12px}'''
if IMG_SVG:
    CSS+=DIAGRAM_SVG_CSS
H=f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>醫學英文 {date} {SYS_ZH} 上篇 part1</title><style>{CSS}</style></head><body>'
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 上篇（part1）：白內障、青光眼、糖尿病視網膜病變、黃斑部病變、高度近視與視網膜剝離<br><span class="small">{SYS_EN} · {date} · Part 1</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">眼科病歷、眼底檢查報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz,*aud) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(aud[0] if aud else en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。下一課：眼睛下篇（乾眼症、翼狀胬肉、視網膜靜脈阻塞等）。</p>'
print(f"Generating {len(jobs)} audio clips...")
with ThreadPoolExecutor(8) as ex: audios=dict(ex.map(tts,jobs.items()))
for k,v in audios.items():
  if not v: raise RuntimeError(f"empty audio: {k}")
  mp3=f"{out}/{k}.mp3"
  if not os.path.exists(mp3) or os.path.getsize(mp3)==0:
    raise RuntimeError(f"missing/empty mp3: {k}")
H+="<script>function play(id){document.querySelectorAll('audio').forEach(a=>{a.pause();a.currentTime=0});document.getElementById(id).play()}</script>"
H+="".join(f'<audio id="{k}" preload="none" src="data:audio/mpeg;base64,{v}"></audio>' for k,v in audios.items())+"</body></html>"
p=f"{out}/medical-english-{date}.html";open(p,"w").write(H);print(p,len(audios),"audios",os.path.getsize(p),"bytes")
L=f"{ROOT}/log.txt"; seen=open(L).read() if os.path.exists(L) else ""
with open(L,"a") as f:
  for t in terms:
    if f"\t{t[0]}\t" not in seen: f.write(f"{date}\t{SYS_KEY}\t{t[0]}\t{t[3]}\n")
  for w in report:
    if f"\t{w[0]}\t" not in seen: f.write(f"{date}\t{SYS_KEY}-report\t{w[0]}\t{w[2]}\n")
print("log updated")
json.dump(jobs,open(f"{out}/audio-map.json","w"),ensure_ascii=False,indent=1)
open(f"{ROOT}/pending-part2.txt","w").write(PENDING)
print("pending-part2.txt written")
