# Gallbladder & Pancreas Part 1 — 2026-11-12
import asyncio,base64,os,html,shutil,edge_tts
from concurrent.futures import ThreadPoolExecutor
date=os.environ.get("LESSON_DATE","2026-11-12")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=5; SYS_KEY="gallbladder-pancreas"; SYS_EN="Gallbladder & Pancreas"; SYS_ZH="膽囊與胰臟"; ICON="🟢"
IMG_SRC="/tmp/gbp/final.png"
IMG=f"{out}/gallbladder-pancreas-diagram.png"
shutil.copy2(IMG_SRC, IMG)
shutil.copy2("/tmp/gbp/d3.svg", f"{out}/gallbladder-pancreas-diagram.svg")
IMG_CREDIT='圖片：本課繪製的膽囊、膽管與胰臟示意圖（供語言學習用，非實際比例）。正面觀，病人右側在畫面左邊；總膽管和胰管在十二指腸的壺腹（ampulla of Vater）匯合開口。'
parts=[
("Gallbladder","膽囊"),
("Cystic duct","膽囊管"),
("Common hepatic duct","總肝管"),
("Common bile duct","總膽管"),
("Pancreatic duct","胰管"),
("Head of pancreas","胰頭"),
("Tail of pancreas","胰尾"),
("Duodenum","十二指腸"),
]
terms=[
("Cholelithiasis","gallstones","ˌkoʊləlɪˈθaɪəsɪs","膽結石",[("chol/e","膽汁"),("lith","石頭"),("-iasis","病態、狀態")],"膽囊裡有結石，口語叫 gallstones。健檢超音波很常見，很多人沒有症狀；有症狀時可能右上腹痛（膽絞痛），或引起膽囊炎、膽管結石、胰臟炎。","Ultrasound: Multiple gallstones with posterior acoustic shadowing, consistent with cholelithiasis.","超音波：多顆膽結石伴後方聲影，符合膽結石。"),
("Acute cholecystitis","","əˈkjuːt ˌkoʊləsɪsˈtaɪtɪs","急性膽囊炎",[("chole","膽"),("cyst","囊"),("-itis","發炎")],"膽囊急性發炎，九成以上是結石卡住膽囊管造成。右上腹痛、發燒，按壓右上腹吸氣會痛（Murphy's sign）。常以膽囊切除術（cholecystectomy）治療。","Impression: Acute calculous cholecystitis with gallbladder wall thickening.","印象：急性結石性膽囊炎，合併膽囊壁增厚。"),
("Gallbladder polyp","","ˈɡɔːlˌblædər ˈpɑːlɪp","膽囊息肉",[("gall","膽汁"),("bladder","囊"),("polyp","息肉")],"膽囊壁長出的突起，多數是良性的膽固醇息肉，健檢很常見。一般小於 1 公分定期追蹤；1 公分以上或快速變大，通常建議切除膽囊。","Ultrasound: A 5-mm gallbladder polyp; follow-up ultrasound is suggested.","超音波：一顆 5 毫米膽囊息肉；建議超音波追蹤。"),
("Choledocholithiasis","CBD stone","koʊˌlɛdəkoʊlɪˈθaɪəsɪs","總膽管結石",[("choledoch/o","總膽管"),("lith","石頭"),("-iasis","病態、狀態")],"結石跑到或長在總膽管裡。可能造成黃疸、膽管擴張，甚至膽管炎或胰臟炎。常用內視鏡逆行性膽胰管攝影（ERCP）取石。","MRCP: A 6-mm stone in the distal common bile duct with upstream biliary dilatation.","磁振膽胰管攝影：總膽管遠端一顆 6 毫米結石，上游膽管擴張。"),
("Acute pancreatitis","","əˈkjuːt ˌpæŋkriəˈtaɪtɪs","急性胰臟炎",[("pancreat","胰臟"),("-itis","發炎")],"胰臟急性發炎。最常見的原因是膽結石和喝酒，也可能是高三酸甘油酯。上腹痛常延伸到背部，血中 lipase（脂解酶）或 amylase（澱粉酶）升高到正常上限 3 倍以上。","Impression: Acute pancreatitis with peripancreatic fat stranding; serum lipase markedly elevated.","印象：急性胰臟炎，胰臟周圍脂肪浸潤；血清脂解酶明顯升高。"),
("Chronic pancreatitis","","ˈkrɑːnɪk ˌpæŋkriəˈtaɪtɪs","慢性胰臟炎",[("chron","時間（長期）"),("pancreat","胰臟"),("-itis","發炎")],"胰臟長期反覆發炎，慢慢纖維化。最常見原因是長期喝酒。影像常見胰臟鈣化、胰管擴張；之後可能消化不良或併發糖尿病。","CT: Pancreatic calcifications and a dilated main pancreatic duct, consistent with chronic pancreatitis.","電腦斷層：胰臟鈣化與主胰管擴張，符合慢性胰臟炎。"),
]
report=[
("Acoustic shadowing","əˈkuːstɪk ˈʃædoʊɪŋ","聲影（後方聲影）",[("acoustic","聲音的"),("shadow","影子"),("-ing","…的狀態")],"An echogenic focus with posterior acoustic shadowing in the gallbladder, suggestive of a stone.","膽囊內一處高回音點伴後方聲影，疑似結石。"),
("Sludge","slʌdʒ","膽泥",[("sludge","泥漿、沉積物")],"Ultrasound: Gallbladder sludge without stones.","超音波：膽囊內有膽泥，未見結石。"),
("Dilatation","ˌdɪləˈteɪʃən","擴張",[("dilat","擴大"),("-ation","…的動作、狀態")],"CT: Mild dilatation of the common bile duct, measuring 9 mm.","電腦斷層：總膽管輕度擴張，管徑 9 毫米。"),
]
review=[
("chol/e","cholee","膽汁、膽","cholelithiasis","膽結石"),
("cyst/o","cysto","囊、膀胱","cholecystitis","膽囊炎"),
("lith/o","litho","石頭","lithotripsy","碎石術"),
("-iasis","eye uh sis","病態、狀態","cholelithiasis","膽結石"),
("choledoch/o","choledocho","總膽管","choledocholithiasis","總膽管結石"),
("pancreat/o","pancreato","胰臟","pancreatitis","胰臟炎"),
("-ectomy","ectomy","切除術","cholecystectomy","膽囊切除術"),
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
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 上篇：膽結石、膽囊炎、膽囊息肉與胰臟炎<br><span class="small">{SYS_EN} · {date} · Part 1</span></h1>'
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
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。下篇預告：胰臟癌、胰臟囊性腫瘤（IPMN）、胰臟偽囊腫、急性膽管炎、膽囊腺肌症與膽管癌。</p>'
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
pending='''PART 2 PLAN — Gallbladder & Pancreas (膽囊與胰臟) 下篇
================================
status: pending
organ / SYS_KEY: gallbladder-pancreas
SYS_EN: Gallbladder & Pancreas
SYS_ZH: 膽囊與胰臟
LESSON_NO: 5
ICON: 🟢
title: 第 5 課 · 膽囊與胰臟 下篇：胰臟癌、IPMN、胰臟偽囊腫、急性膽管炎、膽囊腺肌症與膽管癌

This is PART 2 of 2. Part 1 was built on 2026-11-12
(/workspace/daily-english/medical/2026-11-12/medical-english-2026-11-12.html),
built by /workspace/daily-english/medical/build-2026-11-12.py (adapt it).

NO NEW DIAGRAM: reuse the labeled diagram
  PNG: /workspace/daily-english/medical/2026-11-12/gallbladder-pancreas-diagram.png
(or follow the part-2 style of build-2026-11-10-part2.py).

Part 1 already taught — DO NOT REPEAT:
  Cholelithiasis, Acute cholecystitis, Gallbladder polyp, Choledocholithiasis,
  Acute pancreatitis, Chronic pancreatitis
  Report words: Acoustic shadowing, Sludge, Dilatation

Part 2 diagnoses (these 6, in this order):
  1. Pancreatic cancer (pancreatic ductal adenocarcinoma, PDAC)  胰臟癌
  2. Intraductal papillary mucinous neoplasm (IPMN)  胰管內乳突狀黏液性腫瘤
  3. Pancreatic pseudocyst  胰臟偽囊腫
  4. Acute cholangitis  急性膽管炎
  5. Gallbladder adenomyomatosis  膽囊腺肌症
  6. Cholangiocarcinoma  膽管癌

Part 2 report words (these 3):
  1. Calcification  鈣化
  2. Wall thickening  壁增厚
  3. Mural nodule  壁結節

Output filename: medical-english-YYYY-MM-DD-part2.html in that day's folder.
After part 2 is built, clear this pending-part2.txt. The organ after this is endocrine and metabolic.
'''
open(f"{ROOT}/pending-part2.txt","w").write(pending)
print("pending-part2.txt written")
