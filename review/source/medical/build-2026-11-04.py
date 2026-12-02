# Digestive System Part 1 — 2026-11-04
import asyncio,base64,os,html,datetime,edge_tts
from concurrent.futures import ThreadPoolExecutor
date=os.environ.get("LESSON_DATE","2026-11-04")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=3; SYS_KEY="digestive"; SYS_EN="Digestive System"; SYS_ZH="消化系統"; ICON="🍽️"
IMG="/tmp/digest.png"; IMG_CREDIT='圖片：<a href="https://commons.wikimedia.org/wiki/File:Digestive_system_diagram_en.svg">Digestive system diagram en (Wikimedia Commons)</a>，作者 LadyofHats（Mariana Ruiz Villarreal），公有領域（Public domain）'
parts=[
("Esophagus","食道"),
("Stomach","胃"),
("Cardia","賁門"),
("Fundus","胃底"),
("Pylorus","幽門"),
("Duodenum","十二指腸"),
("Colon","大腸"),
("Appendix","闌尾"),
]
terms=[
("Gastroesophageal reflux disease","GERD","ˌɡæstroʊɪˌsɑːfəˈdʒiːəl ˈriːflʌks dɪˈziːz","胃食道逆流疾病",[("gastr/o","胃"),("esophag","食道"),("-eal","…的"),("re-","回、再"),("flux","流動")],"胃酸往上逆流到食道，常有火燒心、酸水上湧。","Impression: Gastroesophageal reflux disease with erosive esophagitis, LA grade A.","印象：胃食道逆流疾病合併糜爛性食道炎，洛杉磯分類 A 級。"),
("Peptic ulcer disease","PUD","ˈpɛptɪk ˈʌlsər dɪˈziːz","消化性潰瘍",[("pept","消化"),("-ic","…的"),("ulcer","潰瘍")],"胃或十二指腸黏膜被胃酸、幽門螺旋桿菌等破壞，形成潰瘍，可能出血或穿孔。","EGD: A 1.2-cm clean-based ulcer in the duodenal bulb; H. pylori positive.","胃鏡：十二指腸球部一處 1.2 公分乾淨底部潰瘍；幽門螺旋桿菌陽性。"),
("Gastritis","","ɡæˈstraɪtɪs","胃炎",[("gastr","胃"),("-itis","發炎")],"胃黏膜發炎，可能急性或慢性，常見原因含藥物、感染、飲酒。","EGD: Diffuse mucosal erythema in the antrum, consistent with gastritis.","胃鏡：胃竇黏膜廣泛紅斑，符合胃炎。"),
("Appendicitis","","əˌpɛndɪˈsaɪtɪs","闌尾炎",[("appendic","闌尾"),("-itis","發炎")],"闌尾急性發炎，常右下腹痛，嚴重時可能穿孔，多需手術切除。","Impression: Acute appendicitis; laparoscopic appendectomy performed.","印象：急性闌尾炎；已接受腹腔鏡闌尾切除術。"),
("Diverticulitis","","ˌdaɪvərˌtɪkjəˈlaɪtɪs","憩室炎",[("diverticul","憩室（腸壁小囊袋）"),("-itis","發炎")],"大腸壁小憩室發炎感染，會左下腹痛、發燒，嚴重時可能形成膿瘍。","CT abdomen: Diverticulitis of the sigmoid colon without perforation.","腹部電腦斷層：乙狀結腸憩室炎，無穿孔。"),
("Irritable bowel syndrome","IBS","ˈɪrɪtəbl ˈbaʊəl ˈsɪndroʊm","大腸激躁症",[("irritabl","易受刺激的"),("bowel","腸道"),("syn-","一起"),("drome","跑、表現 → 症候群")],"腸道功能異常引起腹痛、腹脹、腹瀉或便秘，檢查通常無器質性病灶。","Impression: Irritable bowel syndrome, diarrhea-predominant; colonoscopy unremarkable.","印象：大腸激躁症（腹瀉型）；大腸鏡無異常發現。"),
]
report=[
("Erythema","ˌɛrɪˈθiːmə","紅斑",[("erythr","紅"),("-ema","狀態")],"Mild erythema of the distal esophagus.","遠端食道輕度紅斑。"),
("Erosion","ɪˈroʊʒən","糜爛",[("e-","出去"),("ros","咬、腐蝕"),("-ion","狀態")],"Multiple shallow erosions in the gastric antrum.","胃竇多處淺表糜爛。"),
("Polyp","ˈpɑːlɪp","息肉",[("polyp","息肉（突出黏膜的小腫塊）")],"A 5-mm sessile polyp in the ascending colon; snare polypectomy performed.","升結腸一顆 5 毫米無蒂息肉；已接受圈套息肉切除術。"),
]
review=[
("gastr/o","gastro","胃","gastritis","胃炎"),
("esophag/o","esophago","食道","esophagitis","食道炎"),
("enter/o","entero","腸","enteritis","腸炎"),
("duoden/o","duodeno","十二指腸","duodenitis","十二指腸炎"),
("col/o, colon/o","colo, colono","大腸","colonoscopy","大腸鏡檢查"),
("appendic/o","appendico","闌尾","appendectomy","闌尾切除術"),
("diverticul/o","diverticulo","憩室","diverticulosis","憩室症"),
("-itis","itis","發炎","gastritis","胃炎"),
("-ectomy","ectomy","切除","appendectomy","闌尾切除術"),
("-scopy","scopy","內視鏡檢查","gastroscopy","胃鏡檢查"),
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
  return name,base64.b64encode(open(f,"rb").read()).decode()
img64=base64.b64encode(open(IMG,"rb").read()).decode()
CSS='''body{font-family:-apple-system,"PingFang TC","Noto Sans TC",sans-serif;max-width:720px;margin:20px auto;padding:0 16px;background:#f7f9fb;color:#222}h1{font-size:22px}h2{font-size:18px;margin-top:28px;border-bottom:2px solid #9fc3e6;padding-bottom:4px}
.card{background:#fff;border-radius:12px;padding:14px 16px;margin:12px 0;box-shadow:0 1px 3px #0001}button{border:none;background:#2e7bbf;color:#fff;border-radius:50%;width:38px;height:38px;font-size:15px;cursor:pointer;vertical-align:middle;margin-right:8px;flex-shrink:0}
.t{font-size:19px;font-weight:700}.ipa{color:#777;font-family:serif}.zh{color:#1f5f99;font-weight:600}.parts span{display:inline-block;background:#e8f1fb;border-radius:8px;padding:3px 8px;margin:3px 3px 0 0;font-size:14px}.ex{display:flex;align-items:center;margin-top:8px;background:#f5f7fa;border-radius:8px;padding:6px;font-family:Menlo,Consolas,monospace,sans-serif;font-size:14px}.small{color:#666;font-size:13px;font-family:-apple-system,"PingFang TC",sans-serif}
.lab{display:flex;align-items:center;padding:3px 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}@media(max-width:520px){.grid{grid-template-columns:1fr}}table{border-collapse:collapse;width:100%;font-size:14px}td{border-bottom:1px solid #eee;padding:5px}.box{background:#fff8e1;border:2px solid #f0c36d;border-radius:12px;padding:12px}'''
H=f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>醫學英文 {date} {SYS_ZH}</title><style>{CSS}</style></head><body>'
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH}<br><span class="small">{SYS_EN} · {date} · Part 1</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card"><img src="data:image/png;base64,{img64}" style="width:100%;border-radius:8px" alt="{SYS_EN}"><div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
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
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。下半課（Part 2）預告：克隆氏症、潰瘍性大腸炎、腸阻塞、痔瘡、裂孔疝等。</p>'
print(f"Generating {len(jobs)} audio clips...")
with ThreadPoolExecutor(8) as ex: audios=dict(ex.map(tts,jobs.items()))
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
