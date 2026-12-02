# Kidneys & Urinary System Part 1 — 2026-11-28
import asyncio,base64,os,html,shutil,edge_tts,sys,json
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-11-28")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=9; SYS_KEY="kidneys-urinary"; SYS_EN="Kidneys & Urinary System"; SYS_ZH="腎臟與泌尿系統"; ICON="🫘"
IMG_SVG=f"{out}/kidneys-diagram.svg"
IMG=None
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的泌尿系統正面示意圖（圖右的腎臟畫成剖面，可看到皮質、髓質和腎盂；非實際比例，供語言學習用）。點圖上的英文標籤就能聽發音。'
parts=[
("Adrenal gland","腎上腺"),
("Renal artery","腎動脈"),
("Ureter","輸尿管"),
("Urethra","尿道"),
("Renal cortex","腎皮質"),
("Renal medulla","腎髓質（腎錐體）"),
("Renal pelvis","腎盂"),
("Urinary bladder","膀胱"),
]
terms=[
("Chronic kidney disease","CKD","ˈkrɑːnɪk ˈkɪdni dɪˈziːz","慢性腎臟病",[("chron/o","時間"),("-ic","…的"),("kidney","腎臟"),("dis-","不"),("ease","舒適")],"腎臟受損（例如蛋白尿）或 eGFR &lt; 60 持續超過 3 個月。依 eGFR 分 G1–G5 期：G3a 45–59、G3b 30–44、G4 15–29、G5 &lt; 15（末期腎病）。","Assessment: Chronic kidney disease, stage 3a, eGFR 52.","評估：慢性腎臟病第 3a 期，eGFR 52。"),
("Nephrolithiasis","","ˌnɛfroʊlɪˈθaɪəsɪs","腎結石",[("nephr/o","腎"),("lith/o","石頭"),("-iasis","…的病狀")],"尿中的鈣、草酸等結晶在腎臟裡結成石頭。待在腎裡常沒症狀；掉進輸尿管卡住時會劇烈腰痛、血尿。","Impression: Right nephrolithiasis, 6 mm lower-pole stone, no hydronephrosis.","印象：右腎結石，下極 6 毫米，無腎水腫。"),
("Hydronephrosis","","ˌhaɪdroʊnəˈfroʊsɪs","腎水腫",[("hydr/o","水"),("nephr/o","腎"),("-osis","狀態")],"尿液往下流的路被擋住（最常見是輸尿管結石），尿積在腎盂、腎盞把它撐大。報告常寫輕度、中度或重度。","Impression: Mild left hydronephrosis due to a 5 mm distal ureteral stone.","印象：左側輕度腎水腫，因輸尿管遠端 5 毫米結石造成。"),
("Simple renal cyst","Bosniak I","ˈsɪmpəl ˈriːnəl sɪst","單純性腎囊腫",[("ren/o","腎"),("-al","…的"),("cyst","囊（水泡）")],"腎臟裡裝清水的小水泡，壁薄、沒有分隔、鈣化或實心部分，屬 Bosniak I 級（良性，通常不用追蹤）。Bosniak 分 I、II、IIF、III、IV，級數越高越要擔心惡性。","Ultrasound: Simple cyst, 2.3 cm, left kidney upper pole (Bosniak I).","超音波：左腎上極單純性囊腫 2.3 公分（Bosniak 第 I 級）。"),
("Autosomal dominant polycystic kidney disease","ADPKD","ˌɔːtəˈsoʊməl ˈdɑːmɪnənt ˌpɑːliˈsɪstɪk ˈkɪdni dɪˈziːz","體染色體顯性多囊腎",[("auto-","自己"),("som/o","身體（體染色體）"),("poly-","多"),("cyst","囊"),("-ic","…的")],"遺傳疾病，父母一方有，子女有 50% 機會遺傳。兩側腎臟長滿大大小小的水泡、腎臟變大，常合併高血壓和肝囊腫，很多人中年後走向腎衰竭。","Impression: Bilateral enlarged kidneys with numerous cysts, compatible with ADPKD.","印象：雙側腎臟變大並有許多囊腫，符合體染色體顯性多囊腎。"),
("IgA nephropathy","","ˌaɪ dʒiː ˈeɪ nəˈfrɑːpəθi","IgA 腎病變",[("IgA","免疫球蛋白 A"),("nephr/o","腎"),("-pathy","疾病")],"最常見的原發性腎絲球腎炎：IgA 抗體沉積在腎絲球。典型是感冒後一兩天出現茶色血尿，常合併蛋白尿；要靠腎臟切片確診。","Renal biopsy: Findings consistent with IgA nephropathy.","腎臟切片：符合 IgA 腎病變。"),
]
# (en, ipa, zh, parts, example, example_zh, audio_text_optional)
report=[
("Proteinuria","ˌproʊtiːˈnʊriə","蛋白尿",[("protein","蛋白質"),("-uria","尿（的狀態）")],"Urinalysis: Protein 2+, suggestive of proteinuria.","尿液檢查：尿蛋白 2+，提示蛋白尿。"),
("Hematuria","ˌhiːməˈtʊriə","血尿",[("hemat/o","血"),("-uria","尿（的狀態）")],"Urinalysis: Microscopic hematuria, RBC 10–20 per high-power field.","尿液檢查：顯微鏡下血尿，每高倍視野紅血球 10–20 個。"),
("eGFR (estimated glomerular filtration rate)","ˌiː dʒiː ɛf ˈɑːr","估算腎絲球過濾率",[("estimated","估算的"),("glomerul/o","腎絲球"),("filtration","過濾"),("rate","速率")],"Lab: Creatinine 1.4 mg/dL; eGFR 48, compatible with CKD stage 3a.","檢驗：肌酸酐 1.4 mg/dL；eGFR 48，符合慢性腎臟病第 3a 期（正常約 ≥ 90）。","e G F R. Estimated glomerular filtration rate."),
]
review=[
("nephr/o","nephro","腎","nephrologist","腎臟科醫師"),
("ren/o","reno","腎","adrenal","腎上腺的（ad- 靠近 + ren 腎）"),
("hydr/o","hydro","水","dehydration","脫水"),
("lith/o","litho","石頭","lithotripsy","碎石術"),
("-iasis","eye uh sis","…的病狀","psoriasis","乾癬"),
("-osis","oh sis","狀態、病態","fibrosis","纖維化"),
("-uria","yoor ee uh","尿（的狀態）","oliguria","寡尿（尿量很少）"),
("-pathy","pathy","疾病","cardiomyopathy","心肌病變"),
("poly-","polly","多","polyuria","多尿"),
("cyst/o","cysto","囊；膀胱","cystoscopy","膀胱鏡檢查"),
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
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 上篇：慢性腎臟病、腎結石、腎水腫、腎囊腫與 IgA 腎病變<br><span class="small">{SYS_EN} · {date} · Part 1</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">抽血、驗尿和腎臟超音波報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz,*aud) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(aud[0] if aud else en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。下篇預告：腎細胞癌、腎血管肌肉脂肪瘤、良性攝護腺肥大、泌尿道感染、膀胱泌尿上皮癌與膀胱過動症。</p>'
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
pending='''PART 2 PLAN — Kidneys & Urinary System (腎臟與泌尿系統) 下篇
================================
status: pending
organ / SYS_KEY: kidneys-urinary
SYS_EN: Kidneys & Urinary System
SYS_ZH: 腎臟與泌尿系統
LESSON_NO: 9
ICON: 🫘
title: 第 9 課 · 腎臟與泌尿系統 下篇：腎細胞癌、腎血管肌肉脂肪瘤、攝護腺肥大、泌尿道感染、膀胱癌與膀胱過動症

This is PART 2 of 2. Part 1 was built on 2026-11-28
(/workspace/daily-english/medical/2026-11-28/medical-english-2026-11-28.html),
built by /workspace/daily-english/medical/build-2026-11-28.py (adapt it; part-2 style see build-2026-11-26-part2.py).

NEW DIAGRAM NEEDED: draw a fresh close-up relevant to part 2, e.g. two panels:
  (1) kidney close-up: a solid renal mass (renal cell carcinoma) vs a fat-containing angiomyolipoma;
  (2) male pelvis side view: urinary bladder (detrusor muscle, bladder wall/urothelium), prostate gland
      around the urethra, bladder neck; optionally ureteral orifice.
  Part 1 diagram generator for style: /workspace/daily-english/medical/2026-11-28/kidneys-diagram-gen.py

Part 1 already taught — DO NOT REPEAT:
  Chronic kidney disease, Nephrolithiasis, Hydronephrosis, Simple renal cyst, Autosomal dominant polycystic kidney disease, IgA nephropathy
  Report words: Proteinuria, Hematuria, eGFR (estimated glomerular filtration rate)
  Diagram labels used: Adrenal gland, Renal artery, Ureter, Urethra, Renal cortex, Renal medulla, Renal pelvis, Urinary bladder
  (Also already in log from other organs: Adrenal adenoma, Calcification, Wall thickening, Dilatation — don't reuse.)

Part 2 diagnoses (these 6, in this order):
  1. Renal cell carcinoma (RCC)  腎細胞癌
  2. Renal angiomyolipoma (AML)  腎血管肌肉脂肪瘤
  3. Benign prostatic hyperplasia (BPH)  良性攝護腺肥大（良性前列腺增生）
  4. Urinary tract infection (UTI)  泌尿道感染（膀胱炎 cystitis 為最常見的下泌尿道感染）
  5. Urothelial carcinoma of the bladder  膀胱泌尿上皮癌
  6. Overactive bladder (OAB)  膀胱過動症

Part 2 report words (these 3):
  1. Post-void residual (PVR)  餘尿量（解尿後殘餘尿量）
  2. Pyuria  膿尿
  3. Increased renal parenchymal echogenicity  腎實質回音增強

Output filename: medical-english-YYYY-MM-DD-part2.html in that day's folder.
After part 2 is built, clear this pending-part2.txt.
'''
open(f"{ROOT}/pending-part2.txt","w").write(pending)
print("pending-part2.txt written")
