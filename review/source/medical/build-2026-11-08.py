# Liver Part 1 — 2026-11-08
import asyncio,base64,os,html,shutil,edge_tts
from concurrent.futures import ThreadPoolExecutor
date=os.environ.get("LESSON_DATE","2026-11-08")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=4; SYS_KEY="liver"; SYS_EN="Liver"; SYS_ZH="肝臟"; ICON="🧬"
# Original labeled diagram (Wikimedia OpenStax/Blausen suggested files were missing or not clearly labeled)
IMG_SRC="/tmp/liver.png"
IMG=f"{out}/liver-diagram.png"
shutil.copy2(IMG_SRC, IMG)
svg_src="/tmp/liver-imgs/liver-diagram.svg"
if os.path.exists(svg_src):
    shutil.copy2(svg_src, f"{out}/liver-diagram.svg")
IMG_CREDIT='圖片：本課繪製的肝臟構造示意圖（供語言學習用，非解剖照片）。Wikimedia Commons 上建議的標示圖檔名目前找不到可用版本，因此改以清楚標出八個構造的示意圖替代。'
parts=[
("Right lobe","右葉"),
("Left lobe","左葉"),
("Portal vein","門靜脈"),
("Hepatic veins","肝靜脈"),
("Hepatic artery","肝動脈"),
("Common bile duct","膽管／總膽管"),
("Gallbladder","膽囊"),
("Inferior vena cava (IVC)","下腔靜脈"),
]
terms=[
("Fatty liver","hepatic steatosis","ˈfæti ˈlɪvər","脂肪肝",[("hepat","肝"),("steat/o","脂肪"),("-osis","變性、異常狀態")],"肝細胞裡堆積脂肪，正式名稱是 hepatic steatosis（肝脂肪變性）。健檢超音波很常見，可分成輕度、中度、重度；報告常寫肝實質回音增強。以前常叫 NAFLD，較新名稱是 MASLD，但核保實務上超音波多半直接寫 fatty liver。","Abdominal ultrasound: Diffusely increased hepatic echogenicity, consistent with moderate fatty liver.","腹部超音波：肝實質回音廣泛增強，符合中度脂肪肝。"),
("Hepatitis B","HBV","ˌhɛpəˈtaɪtɪs biː","B型肝炎",[("hepat","肝"),("-itis","發炎")],"B型肝炎病毒（HBV）感染肝臟，台灣相對常見。如果 HBsAg 持續陽性超過六個月，就是慢性 B 型肝炎（chronic hepatitis B），是核保很重要的風險，可能慢慢變成肝硬化或肝癌。","HBsAg remains positive for more than 6 months; diagnosis: chronic hepatitis B.","HBsAg 持續陽性超過六個月；診斷：慢性 B 型肝炎。"),
("Hepatitis C","HCV","ˌhɛpəˈtaɪtɪs siː","C型肝炎",[("hepat","肝"),("-itis","發炎")],"C型肝炎病毒（HCV）是經血液傳染的 RNA 病毒。如果血液裡還測得到 HCV RNA，就是慢性感染。現在口服直接抗病毒藥物（DAA）多半可以治癒，但沒治療仍可能變成肝硬化或肝癌。","Anti-HCV positive, HCV RNA detected; chronic hepatitis C.","Anti-HCV 陽性，且測得 HCV RNA；慢性 C 型肝炎。"),
("Cirrhosis","","səˈroʊsɪs","肝硬化",[("cirrh-","橙黃（希臘文 kirrhos）"),("-osis","異常狀態")],"肝臟纖維化到無法恢復，並且長出再生結節。可能造成門脈高壓、腹水、食道靜脈曲張，甚至肝衰竭。常見原因包括 B 肝、C 肝、喝酒和脂肪肝。cirrh- 來自希臘文 kirrhos，意思是橙黃色。","Impression: Liver cirrhosis with splenomegaly and mild ascites.","印象：肝硬化合併脾腫大與輕度腹水。"),
("Hepatocellular carcinoma","HCC","ˌhɛpətoʊˈsɛljələr ˌkɑːrsɪˈnoʊmə","肝細胞癌",[("hepat/o","肝"),("cellul","細胞"),("-ar","…的"),("carcin/o","癌"),("-oma","腫瘤")],"最常見的原發性肝癌，多半發生在肝硬化，或慢性 B 肝、C 肝病人。動態影像的典型表現是動脈期顯影，門脈期或延遲期消退（washout）。","Dynamic CT: A 2.5-cm lesion in segment VIII with arterial-phase enhancement and portal-phase washout, consistent with HCC.","動態電腦斷層：第八肝段一處 2.5 公分病灶，動脈期顯影、門脈期消退，符合肝細胞癌。"),
("Hepatic cyst","","hɪˈpætɪk sɪst","肝囊腫",[("hepat","肝"),("-ic","…的"),("cyst","囊腫")],"單純性肝囊腫很常見，多半是良性、健檢意外發現。超音波上看起來沒有回音、壁很薄，後方常有音響增強。如果是複雜性囊腫，就要再進一步檢查。","Ultrasound: A 1.8-cm simple hepatic cyst in the right lobe.","超音波：右葉一處 1.8 公分單純性肝囊腫。"),
]
report=[
("Hyperechoic","ˌhaɪpərɪˈkoʊɪk","高回音",[("hyper-","高、過度"),("echo","回音"),("-ic","…的")],"The liver is diffusely hyperechoic compared with the right kidney, consistent with fatty liver.","肝實質相較右腎呈現廣泛高回音，符合脂肪肝。"),
("Coarse echotexture","kɔːrs ˈɛkoʊˌtɛkstʃər","回音增粗（粗糙紋理）",[("coarse","粗糙的"),("echo","回音"),("texture","紋理")],"Ultrasound: Coarse hepatic echotexture, suggestive of chronic liver disease.","超音波：肝實質回音增粗，疑似慢性肝病。"),
("Space-occupying lesion (SOL)","speɪs ˈɑːkjəpaɪɪŋ ˈliːʒən","佔位性病變",[("space-occupying","佔據空間的"),("lesion","病變")],"Ultrasound: A 3-cm space-occupying lesion in the right lobe; further characterization is recommended.","超音波：右葉一處 3 公分佔位性病變；建議進一步定性檢查。"),
]
review=[
("hepat/o","hepato","肝","hepatitis","肝炎"),
("-itis","itis","發炎","hepatitis","肝炎"),
("steat/o","steato","脂肪","steatosis","脂肪變性"),
("cirrh-","cirrho","橙黃（希臘文 kirrhos）","cirrhosis","肝硬化"),
("carcin/o","carcino","癌","carcinoma","癌"),
("-oma","oma","腫瘤","hepatoma","肝細胞癌（舊稱）"),
("cyst/o","cysto","囊","cyst","囊腫"),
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
img64=base64.b64encode(open(IMG,"rb").read()).decode()
CSS='''body{font-family:-apple-system,"PingFang TC","Noto Sans TC",sans-serif;max-width:720px;margin:20px auto;padding:0 16px;background:#f7f9fb;color:#222}h1{font-size:22px}h2{font-size:18px;margin-top:28px;border-bottom:2px solid #9fc3e6;padding-bottom:4px}
.card{background:#fff;border-radius:12px;padding:14px 16px;margin:12px 0;box-shadow:0 1px 3px #0001}button{border:none;background:#2e7bbf;color:#fff;border-radius:50%;width:38px;height:38px;font-size:15px;cursor:pointer;vertical-align:middle;margin-right:8px;flex-shrink:0}
.t{font-size:19px;font-weight:700}.ipa{color:#777;font-family:serif}.zh{color:#1f5f99;font-weight:600}.parts span{display:inline-block;background:#e8f1fb;border-radius:8px;padding:3px 8px;margin:3px 3px 0 0;font-size:14px}.ex{display:flex;align-items:center;margin-top:8px;background:#f5f7fa;border-radius:8px;padding:6px;font-family:Menlo,Consolas,monospace,sans-serif;font-size:14px}.small{color:#666;font-size:13px;font-family:-apple-system,"PingFang TC",sans-serif}
.lab{display:flex;align-items:center;padding:3px 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}@media(max-width:520px){.grid{grid-template-columns:1fr}}table{border-collapse:collapse;width:100%;font-size:14px}td{border-bottom:1px solid #eee;padding:5px}.box{background:#fff8e1;border:2px solid #f0c36d;border-radius:12px;padding:12px}'''
H=f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>醫學英文 {date} {SYS_ZH}</title><style>{CSS}</style></head><body>'
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 上篇：脂肪肝、病毒性肝炎、肝硬化與肝癌<br><span class="small">{SYS_EN} · {date} · Part 1</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card"><img src="data:image/png;base64,{img64}" style="width:100%;border-radius:8px" alt="{SYS_EN}"><div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">超音波、電腦斷層與病理報告裡常看到的描述字。</p>'
for i,(en,ipa,zh,ps,s,sz) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。下篇預告：肝血管瘤、酒精性肝病、急性肝炎、肝膿瘍、肝腫大與門脈高壓等常見發現。</p>'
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
pending='''PART 2 PLAN — Liver (肝臟) 下篇
================================
status: pending
organ / SYS_KEY: liver
SYS_EN: Liver
SYS_ZH: 肝臟
LESSON_NO: 4
ICON: 🧬
title: 第 4 課 · 肝臟 下篇：肝血管瘤、酒精性肝病、急性肝炎、肝膿瘍、肝腫大與門脈高壓

This is PART 2 of 2. Part 1 was built on 2026-11-08
(/workspace/daily-english/medical/2026-11-08/medical-english-2026-11-08.html).

NO NEW DIAGRAM: reuse today's labeled liver diagram.
  PNG: /workspace/daily-english/medical/2026-11-08/liver-diagram.png
  SVG: /workspace/daily-english/medical/2026-11-08/liver-diagram.svg
Do not re-download a Wikimedia image and do not draw a new diagram.
You may embed the same image, or follow the 2026-11-06 part-2 style
(omit the large diagram and only add extra labels if needed).

Part 1 already taught these 6 diagnoses — DO NOT REPEAT:
  1. Fatty liver (hepatic steatosis)  脂肪肝
  2. Hepatitis B (HBV)  B型肝炎
  3. Hepatitis C (HCV)  C型肝炎
  4. Cirrhosis  肝硬化
  5. Hepatocellular carcinoma (HCC)  肝細胞癌
  6. Hepatic cyst  肝囊腫

Part 1 already taught these 3 report words — DO NOT REPEAT:
  1. Hyperechoic  高回音
  2. Coarse echotexture  回音增粗（粗糙紋理）
  3. Space-occupying lesion (SOL)  佔位性病變

Part 2 diagnoses (exactly these 6, in this order):
  1. Hepatic hemangioma  肝血管瘤
  2. Alcoholic liver disease  酒精性肝病
  3. Acute hepatitis  急性肝炎
  4. Hepatic abscess  肝膿瘍
  5. Hepatomegaly  肝腫大
  6. Portal hypertension  門脈高壓

Part 2 report words (exactly these 3; do not use part 1 report words):
  1. Hypoechoic  低回音
  2. Posterior acoustic enhancement  後方音響增強
  3. Washout  洗脫（動態影像）
     Note: In Taiwan radiology, washout is 洗脫 or 消退 (not 洗脹).

Output filename: medical-english-YYYY-MM-DD-part2.html
in that day's folder (same pattern as 2026-11-06 part 2).
After part 2 is built, clear this pending-part2.txt.
'''
open(f"{ROOT}/pending-part2.txt","w").write(pending)
print("pending-part2.txt written")
