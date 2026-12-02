# Gallbladder & Pancreas Part 2 — 2026-11-14
import asyncio,base64,os,html,edge_tts
from concurrent.futures import ThreadPoolExecutor
date=os.environ.get("LESSON_DATE","2026-11-14")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=5; SYS_KEY="gallbladder-pancreas"; SYS_EN="Gallbladder & Pancreas"; SYS_ZH="膽囊與胰臟"; ICON="🟢"
parts=[
("Ampulla of Vater","壺腹（乏特氏壺腹）"),
("Body of pancreas","胰體"),
("Uncinate process","鉤突（胰頭下方）"),
("Gallbladder fundus","膽囊底部"),
("Intrahepatic bile duct","肝內膽管"),
]
terms=[
("Pancreatic cancer","PDAC","ˌpæŋkriˈætɪk ˈkænsər","胰臟癌（胰管腺癌）",[("pancreat","胰臟"),("-ic","…的"),("duct","管"),("aden/o","腺"),("carcin","癌"),("-oma","瘤")],"最常見的是胰管腺癌（PDAC），早期常沒症狀，發現時多已較晚，預後很差；常追蹤腫瘤指數 CA19-9。","CT: A 3-cm hypodense mass in the pancreatic head with upstream duct dilatation, suspicious for adenocarcinoma.","電腦斷層：胰頭一顆 3 公分低密度腫塊，合併上游胰管擴張，疑似腺癌。"),
("Intraductal papillary mucinous neoplasm","IPMN","ˌɪntrəˈdʌktəl ˈpæpɪləri ˈmjuːsɪnəs ˈniːoʊplæzəm","胰管內乳突狀黏液性腫瘤",[("intra-","在…裡面"),("duct","管"),("papill","乳突"),("mucin","黏液"),("neo-","新"),("plasm","形成物")],"胰管裡長出會分泌黏液的囊狀腫瘤，有機會變成癌。分支胰管型多半風險較低、定期追蹤；主胰管型風險較高。","MRCP: A 1.8-cm branch-duct IPMN in the pancreatic body without mural nodule.","磁振膽胰管攝影：胰體一顆 1.8 公分分支胰管型 IPMN，無壁結節。"),
("Pancreatic pseudocyst","","ˌpæŋkriˈætɪk ˈsuːdoʊsɪst","胰臟偽囊腫",[("pseudo-","假的"),("cyst","囊")],"胰臟炎後留下的一包液體，外圍是纖維組織、沒有真正的上皮內襯，所以叫「偽」囊腫；通常在胰臟炎後 4 週以上形成。","CT: A 6-cm encapsulated fluid collection in the lesser sac, consistent with pancreatic pseudocyst.","電腦斷層：小網膜囊一處 6 公分有包膜的積液，符合胰臟偽囊腫。"),
("Acute cholangitis","","əˈkjuːt ˌkoʊlænˈdʒaɪtɪs","急性膽管炎",[("chol","膽"),("angi","管（這裡指膽管）"),("-itis","發炎")],"膽管被結石等阻塞後細菌感染，典型三症狀：發燒、右上腹痛、黃疸；需抗生素並常做 ERCP 引流。","Impression: Acute cholangitis secondary to CBD stone, s/p ERCP with stone extraction.","印象：總膽管結石引起急性膽管炎，已接受 ERCP 取石。"),
("Gallbladder adenomyomatosis","","ˈɡɔːlˌblædər ˌædənoʊˌmaɪoʊməˈtoʊsɪs","膽囊腺肌症",[("aden/o","腺"),("my/o","肌肉"),("-oma","瘤、腫塊"),("-tosis","狀態、增生")],"膽囊壁的良性增厚，超音波常見「彗星尾」假影，多數不需治療。","Ultrasound: Focal wall thickening at the fundus with comet-tail artifacts, suggestive of adenomyomatosis.","超音波：膽囊底部局部壁增厚，伴彗星尾假影，提示膽囊腺肌症。"),
("Cholangiocarcinoma","CCA","koʊˌlændʒioʊˌkɑːrsɪˈnoʊmə","膽管癌",[("chol","膽"),("angi/o","管"),("carcin","癌"),("-oma","瘤")],"膽管長出的惡性腫瘤，可在肝內或肝外膽管；肝吸蟲、肝內結石是危險因子，常以無痛性黃疸表現，預後不佳。","CT: Hilar biliary stricture with intrahepatic duct dilatation, suspicious for cholangiocarcinoma.","電腦斷層：肝門部膽管狹窄合併肝內膽管擴張，疑似膽管癌。"),
]
report=[
("Calcification","ˌkælsɪfɪˈkeɪʃən","鈣化",[("calc","鈣"),("-ification","…化")],"CT: Multiple coarse calcifications in the pancreas, consistent with chronic pancreatitis.","電腦斷層：胰臟多處粗大鈣化，符合慢性胰臟炎。"),
("Wall thickening","wɔːl ˈθɪkənɪŋ","壁增厚",[("wall","壁"),("thicken","變厚"),("-ing","…的狀態")],"Ultrasound: Diffuse gallbladder wall thickening (5 mm) with pericholecystic fluid.","超音波：膽囊壁瀰漫性增厚（5 毫米），合併膽囊周圍積液。"),
("Mural nodule","ˈmjʊrəl ˈnɑːdʒuːl","壁結節",[("mur","牆壁"),("-al","…的"),("nod","結"),("-ule","小")],"A 2.5-cm IPMN with an enhancing mural nodule; surgical consultation is recommended.","一顆 2.5 公分 IPMN 合併有顯影的壁結節；建議外科會診。"),
]
review=[
("pancreat/o","pancreato","胰臟","pancreatitis","胰臟炎"),
("aden/o","adeno","腺","adenocarcinoma","腺癌"),
("carcin/o","carcino","癌","carcinoma","癌"),
("angi/o","angio","管、血管","cholangitis","膽管炎"),
("my/o","myo","肌肉","myocardium","心肌"),
("pseudo-","pseudo","假的","pseudocyst","偽囊腫"),
("intra-","intra","在…裡面","intrahepatic","肝內的"),
("neo-","neo","新","neoplasm","腫瘤（新生物）"),
]
# ===== BUILD =====
jobs={}
def btn(text,name):
  jobs[name]=text; return f'<button onclick="play(\'{name}\')">▶</button>'
def tts(item):
  name,text=item; f=f"{out}/{name}.mp3"
  for _ in range(3):
    try:
      asyncio.run(edge_tts.Communicate(text,"en-US-JennyNeural",rate="-10%").save(f))
      if os.path.getsize(f)>0: break
    except Exception as e: err=e
  else:
    raise RuntimeError(f"TTS failed for {name}: {err}")
  return name,base64.b64encode(open(f,"rb").read()).decode()
CSS='''body{font-family:-apple-system,"PingFang TC","Noto Sans TC",sans-serif;max-width:720px;margin:20px auto;padding:0 16px;background:#f7f9fb;color:#222}h1{font-size:22px}h2{font-size:18px;margin-top:28px;border-bottom:2px solid #9fc3e6;padding-bottom:4px}
.card{background:#fff;border-radius:12px;padding:14px 16px;margin:12px 0;box-shadow:0 1px 3px #0001}button{border:none;background:#2e7bbf;color:#fff;border-radius:50%;width:38px;height:38px;font-size:15px;cursor:pointer;vertical-align:middle;margin-right:8px;flex-shrink:0}
.t{font-size:19px;font-weight:700}.ipa{color:#777;font-family:serif}.zh{color:#1f5f99;font-weight:600}.parts span{display:inline-block;background:#e8f1fb;border-radius:8px;padding:3px 8px;margin:3px 3px 0 0;font-size:14px}.ex{display:flex;align-items:center;margin-top:8px;background:#f5f7fa;border-radius:8px;padding:6px;font-family:Menlo,Consolas,monospace,sans-serif;font-size:14px}.small{color:#666;font-size:13px;font-family:-apple-system,"PingFang TC",sans-serif}
.lab{display:flex;align-items:center;padding:3px 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}@media(max-width:520px){.grid{grid-template-columns:1fr}}table{border-collapse:collapse;width:100%;font-size:14px}td{border-bottom:1px solid #eee;padding:5px}.box{background:#fff8e1;border:2px solid #f0c36d;border-radius:12px;padding:12px}'''
H=f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>醫學英文 {date} {SYS_ZH} 第2篇</title><style>{CSS}</style></head><body>'
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 下篇：胰臟癌、IPMN、偽囊腫、膽管炎、膽囊腺肌症與膽管癌<br><span class="small">{SYS_EN} · {date} · Part 2</span></h1>'
H+=f'<p class="small">上篇（11/12）的膽囊與胰臟構造圖再放一次方便對照 {ICON}，下面再補幾個報告常見的部位名稱。</p>'
H+='<h2>🗺️ 膽囊與胰臟構造圖（沿用上篇）</h2><div class="card"><img src="data:image/png;base64,'+base64.b64encode(open(f"{ROOT}/2026-11-12/gallbladder-pancreas-diagram.png","rb").read()).decode()+'" style="width:100%;border-radius:8px" alt="Gallbladder and pancreas"><div class="small">圖片：上篇（11/12）繪製的膽囊、膽管與胰臟示意圖（供語言學習用）。</div></div>'
H+=f'<h2>{ICON} 補充構造名稱</h2><div class="card"><div class="grid">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">膽胰超音波、電腦斷層、MRCP 報告裡常看到的描述字。</p>'
for i,(en,ipa,zh,ps,s,sz) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。膽囊與胰臟課程到此告一段落；下一課預告：內分泌與代謝（Endocrine & Metabolic）。</p>'
print(f"Generating {len(jobs)} audio clips...")
with ThreadPoolExecutor(8) as ex: audios=dict(ex.map(tts,jobs.items()))
# verify all audios non-empty
for k,v in audios.items():
  if not v: raise RuntimeError(f"empty audio: {k}")
H+="<script>function play(id){document.querySelectorAll('audio').forEach(a=>{a.pause();a.currentTime=0});document.getElementById(id).play()}</script>"
H+="".join(f'<audio id="{k}" preload="none" src="data:audio/mpeg;base64,{v}"></audio>' for k,v in audios.items())+"</body></html>"
p=f"{out}/medical-english-{date}-part2.html";open(p,"w").write(H);print(p,len(audios),"audios",os.path.getsize(p),"bytes")
L=f"{ROOT}/log.txt"; seen=open(L).read() if os.path.exists(L) else ""
with open(L,"a") as f:
  for t in terms:
    if f"\t{t[0]}\t" not in seen: f.write(f"{date}\t{SYS_KEY}\t{t[0]}\t{t[3]}\n")
  for w in report:
    if f"\t{w[0]}\t" not in seen: f.write(f"{date}\t{SYS_KEY}-report\t{w[0]}\t{w[2]}\n")
print("log updated")
# clear pending part2
open(f"{ROOT}/pending-part2.txt","w").write("")
print("pending-part2.txt cleared")
