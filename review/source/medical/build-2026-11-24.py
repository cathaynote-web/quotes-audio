# Bones, Joints & Muscles Part 1 — 2026-11-24
import asyncio,base64,os,html,shutil,edge_tts,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-11-24")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=8; SYS_KEY="bones-joints-muscles"; SYS_EN="Bones, Joints & Muscles"; SYS_ZH="骨骼、關節與肌肉"; ICON="🦴"
IMG_SVG=f"{out}/bones-diagram.svg"
IMG=None
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的骨骼與關節示意圖（左：全身骨架；右上：腰椎側面；右下：膝關節剖面；供語言學習用，非實際比例）。點圖上的英文標籤就能聽發音。'
parts=[
("Vertebra","椎骨"),
("Intervertebral disc","椎間盤"),
("Spinal nerve root","脊神經根"),
("Femoral neck","股骨頸"),
("Knee joint","膝關節"),
("Articular cartilage","關節軟骨"),
("Synovial membrane","滑膜"),
("Big toe joint","大腳趾關節"),
]
terms=[
("Osteoarthritis","OA","ˌɑːstioʊɑːrˈθraɪtɪs","退化性關節炎（骨關節炎）",[("oste/o","骨"),("arthr/o","關節"),("-itis","發炎")],"關節軟骨隨年紀、體重和使用慢慢磨損，造成疼痛、僵硬，最常見在膝蓋和髖關節。X 光常用 Kellgren-Lawrence（KL）0–4 級來分嚴重度。","Impression: Bilateral knee osteoarthritis, Kellgren-Lawrence grade 3.","印象：雙側膝關節退化性關節炎，KL 第 3 級。"),
("Osteoporosis","","ˌɑːstioʊpəˈroʊsɪs","骨質疏鬆症",[("oste/o","骨"),("por/o","孔洞"),("-osis","病態")],"骨量減少、骨頭變得像多孔的海綿，輕輕跌倒就可能骨折；常見骨折部位是脊椎、髖部（股骨頸）和手腕。停經後女性最常見。","Impression: Osteoporosis, on alendronate since 2024.","印象：骨質疏鬆症，自 2024 年起服用 alendronate（福善美）。"),
("Herniated intervertebral disc","HIVD","ˈhɜːrnieɪtɪd ˌɪntərˈvɜːrtəbrəl dɪsk","椎間盤突出",[("herni","突出、疝"),("-ated","…了的"),("inter-","在…之間"),("vertebr/o","脊椎骨"),("-al","…的")],"椎間盤中間的髓核往後突出，壓到神經根，造成腰痛和沿著腿往下的麻痛（坐骨神經痛）。最常發生在 L4-5 和 L5-S1。","MRI: HIVD at L4-5 with compression of the left L5 nerve root.","磁振造影：腰椎第 4-5 節椎間盤突出，壓迫左側第 5 腰神經根。"),
("Rheumatoid arthritis","RA","ˈruːmətɔɪd ɑːrˈθraɪtɪs","類風濕性關節炎",[("rheumat","流動（風濕）"),("-oid","類似"),("arthr/o","關節"),("-itis","發炎")],"自體免疫疾病，免疫系統攻擊關節的滑膜，常對稱地影響手指、手腕等小關節，早上僵硬特別久。抽血常看 RF 和抗 CCP 抗體。","Assessment: Rheumatoid arthritis, RF and anti-CCP positive, on methotrexate.","評估：類風濕性關節炎，類風濕因子與抗 CCP 抗體陽性，服用 methotrexate。"),
("Gout","","ɡaʊt","痛風",[("gout（← 拉丁文 gutta）","一滴（古人以為是「毒液一滴滴」流進關節）")],"血中尿酸太高，尿酸鹽結晶沉積在關節，引起突然又劇烈的紅腫熱痛，最典型的是大腳趾關節。長期可能形成痛風石。","Diagnosis: Acute gouty arthritis of the left first MTP joint.","診斷：左側第一蹠趾關節（大腳趾關節）急性痛風性關節炎。"),
("Compression fracture","","kəmˈprɛʃən ˈfræktʃər","壓迫性骨折",[("com-","一起"),("press","壓"),("-ion","動作、狀態"),("fract","斷裂"),("-ure","結果")],"脊椎骨被壓扁變矮的骨折，常因骨質疏鬆在輕微受力下發生，好發在胸腰椎交界（T12、L1）。報告常寫高度減少幾 %。","X-ray: Compression fracture of L1 with about 30% loss of vertebral body height.","X 光：第 1 腰椎壓迫性骨折，椎體高度減少約 30%。"),
]
report=[
("Osteophyte","ˈɑːstiəfaɪt","骨刺（骨贅）",[("oste/o","骨"),("-phyte","長出來的東西")],"X-ray: Marginal osteophyte formation at L3–L5, consistent with degenerative change.","X 光：第 3 至第 5 腰椎邊緣骨刺形成，符合退化性變化。"),
("Joint space narrowing","dʒɔɪnt speɪs ˈnæroʊɪŋ","關節間隙狹窄",[("joint","關節"),("space","空間"),("narrow","窄"),("-ing","…中")],"X-ray: Medial joint space narrowing of the right knee.","X 光：右膝內側關節間隙狹窄（軟骨變薄的跡象）。"),
("T-score","ˈtiː skɔːr","T 值（骨密度 T 分數）",[("T","和年輕成人的平均相比"),("score","分數")],"DXA: Lowest T-score −2.7 at the femoral neck, consistent with osteoporosis.","骨密度檢查：最低 T 值 −2.7（股骨頸），符合骨質疏鬆症（≤ −2.5）。"),
]
review=[
("oste/o","osteo","骨","osteomyelitis","骨髓炎"),
("arthr/o","arthro","關節","arthroscopy","關節鏡檢查"),
("-itis","eye tis","發炎","tendinitis","肌腱炎"),
("por/o","poro","孔洞","porous","多孔的"),
("inter-","inter","在…之間","intercostal","肋間的"),
("vertebr/o","vertebro","脊椎骨","vertebral","脊椎的"),
("-oid","oid","類似","sigmoid","乙狀的（S 形的）"),
("-phyte","fite","長出來的東西","dermatophyte","皮癬菌"),
]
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
H=f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>醫學英文 {date} {SYS_ZH}</title><style>{CSS}</style></head><body>'
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 上篇：關節炎、骨鬆、椎間盤突出與痛風<br><span class="small">{SYS_EN} · {date} · Part 1</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">骨科 X 光、骨密度（DXA）和磁振造影（MRI）報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。下篇預告：脊椎滑脫、僵直性脊椎炎、旋轉肌袖撕裂、半月板撕裂、股骨頭缺血性壞死與脊椎側彎。</p>'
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
pending='''PART 2 PLAN — Bones, Joints & Muscles (骨骼、關節與肌肉) 下篇
================================
status: pending
organ / SYS_KEY: bones-joints-muscles
SYS_EN: Bones, Joints & Muscles
SYS_ZH: 骨骼、關節與肌肉
LESSON_NO: 8
ICON: 🦴
title: 第 8 課 · 骨骼、關節與肌肉 下篇：脊椎滑脫、僵直性脊椎炎、旋轉肌袖撕裂、半月板撕裂、股骨頭壞死與脊椎側彎

This is PART 2 of 2. Part 1 was built on 2026-11-24
(/workspace/daily-english/medical/2026-11-24/medical-english-2026-11-24.html),
built by /workspace/daily-english/medical/build-2026-11-24.py (adapt it; part-2 style see build-2026-11-22-part2.py).

NEW DIAGRAM NEEDED: draw a fresh close-up relevant to part 2, e.g. two panels:
  (1) shoulder close-up: rotator cuff (supraspinatus tendon), humeral head, acromion;
  (2) knee/hip close-up: meniscus, anterior cruciate ligament, femoral head; optionally sacroiliac joint.
  Part 1 diagram generator for style: /workspace/daily-english/medical/2026-11-24/bones-diagram-gen.py

Part 1 already taught — DO NOT REPEAT:
  Osteoarthritis, Osteoporosis, Herniated intervertebral disc, Rheumatoid arthritis, Gout, Compression fracture
  Report words: Osteophyte, Joint space narrowing, T-score
  (Also already in log from other organs: Stenosis, Pleural effusion — don't reuse "Stenosis" alone.)

Part 2 diagnoses (these 6, in this order):
  1. Spondylolisthesis  脊椎滑脫
  2. Ankylosing spondylitis (AS)  僵直性脊椎炎
  3. Rotator cuff tear  旋轉肌袖撕裂
  4. Meniscal tear  半月板撕裂
  5. Avascular necrosis of the femoral head (AVN)  股骨頭缺血性壞死
  6. Scoliosis  脊椎側彎

Part 2 report words (these 3):
  1. Joint effusion  關節積液
  2. Bone marrow edema  骨髓水腫
  3. Degenerative change  退化性變化

Output filename: medical-english-YYYY-MM-DD-part2.html in that day's folder.
After part 2 is built, clear this pending-part2.txt. The organ after this is kidneys and urinary.
'''
open(f"{ROOT}/pending-part2.txt","w").write(pending)
print("pending-part2.txt written")
