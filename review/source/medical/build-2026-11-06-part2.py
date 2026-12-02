# Digestive System Part 2 — 2026-11-06
import asyncio,base64,os,html,edge_tts
from concurrent.futures import ThreadPoolExecutor
date=os.environ.get("LESSON_DATE","2026-11-06")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=3; SYS_KEY="digestive"; SYS_EN="Digestive System"; SYS_ZH="消化系統"; ICON="🍽️"
# Part 2: no main diagram; optional extra labels with audio
parts=[
("Small intestine","小腸"),
("Jejunum","空腸"),
("Ileum","迴腸"),
("Rectum","直腸"),
("Anus","肛門"),
("Body of stomach","胃體"),
]
terms=[
("Crohn's disease","","kroʊnz dɪˈziːz","克隆氏症（克隆病）",[("Crohn","人名 Crohn"),("disease","疾病")],"慢性發炎性腸病，可影響從口腔到肛門任何一段腸道，常見腹痛、腹瀉、體重減輕。","Colonoscopy: Skip lesions with cobblestone mucosa in the terminal ileum, consistent with Crohn's disease.","大腸鏡：末端迴腸跳躍性病灶合併鵝卵石黏膜，符合克隆氏症。"),
("Ulcerative colitis","UC","ˈʌlsərətɪv kəˈlaɪtɪs","潰瘍性大腸炎",[("ulcer","潰瘍"),("-ative","…性的"),("col","大腸"),("-itis","發炎")],"大腸黏膜連續性發炎潰瘍，通常從直腸往上延伸，常見血便、腹瀉。","Impression: Ulcerative colitis, extensive colitis; Mayo endoscopic score 2.","印象：潰瘍性大腸炎（廣泛型）；Mayo 內視鏡分數 2 分。"),
("Intestinal obstruction","","ɪnˈtɛstɪnl əbˈstrʌkʃən","腸阻塞",[("intestin","腸"),("-al","…的"),("ob-","擋住"),("struct","堆疊、堵住"),("-ion","狀態")],"腸內容物無法通過，可能機械性（沾黏、腫瘤）或麻痺性，會腹痛、嘔吐、腹脹。","CT abdomen: Transition point in the distal ileum with proximal dilatation, consistent with small bowel obstruction.","腹部電腦斷層：迴腸遠端有過渡點、近端擴張，符合小腸阻塞。"),
("Hemorrhoids","","ˈhɛmərɔɪdz","痔瘡",[("hemorr","流血"),("-oid","像…的（血管腫塊）")],"肛門附近靜脈叢腫脹，可內痔或外痔，常見便血、疼痛、脫垂。","Impression: Grade II internal hemorrhoids; rubber band ligation performed.","印象：第二度內痔；已接受橡皮筋結紮術。"),
("Hiatal hernia","","haɪˈeɪtl ˈhɜːrniə","裂孔疝（食道裂孔疝）",[("hiat","裂孔、開口"),("-al","…的"),("herni","疝（器官突出）"),("-a","名詞")],"部分胃經橫膈食道裂孔突向上進入胸腔，常合併胃食道逆流。","EGD / barium study: Sliding hiatal hernia, approximately 3 cm.","胃鏡／鋇劑檢查：滑動型裂孔疝，約 3 公分。"),
]
report=[
("Ulcer","ˈʌlsər","潰瘍",[("ulcer","潰瘍（黏膜缺損）")],"A 0.8-cm clean-based ulcer at the antrum.","胃竇一處 0.8 公分乾淨底部潰瘍。"),
("Stenosis","stəˈnoʊsɪs","狹窄",[("sten/o","窄"),("-osis","異常狀態")],"Benign peptic stricture (stenosis) of the distal esophagus; dilation performed.","遠端食道良性消化性狹窄；已接受擴張術。"),
("Diverticulum","ˌdaɪvərˈtɪkjələm","憩室",[("diverticul","憩室（腸壁小囊袋）"),("-um","名詞")],"Multiple diverticula in the sigmoid colon without inflammation.","乙狀結腸多發憩室，無發炎。"),
]
review=[
("ile/o","ileo","迴腸","ileitis","迴腸炎"),
("proct/o, rect/o","procto, recto","直腸","proctitis","直腸炎"),
("herni/o","hernio","疝","herniorrhaphy","疝氣修補術"),
("sten/o, -stenosis","steno, stenosis","狹窄","esophageal stenosis","食道狹窄"),
("col/o","colo","大腸","colitis","大腸炎"),
("-itis","itis","發炎","colitis","大腸炎"),
("ulcer-","ulcer","潰瘍","ulcerative","潰瘍性的"),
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
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 下篇：腸道與疝<br><span class="small">{SYS_EN} · {date} · Part 2</span></h1>'
H+=f'<p class="small">構造圖請看上篇 {ICON}（11/4）。以下補幾個常見部位名稱，方便對照報告。</p>'
H+=f'<h2>{ICON} 補充構造名稱</h2><div class="card"><div class="grid">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">胃鏡、大腸鏡、病理與影像報告裡常看到的描述字。</p>'
for i,(en,ipa,zh,ps,s,sz) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。消化系統課程到此告一段落；下一課預告：肝（Liver）。</p>'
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
