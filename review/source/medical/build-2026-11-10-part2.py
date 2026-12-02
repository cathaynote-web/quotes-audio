# Liver Part 2 — 2026-11-10
import asyncio,base64,os,html,edge_tts
from concurrent.futures import ThreadPoolExecutor
date=os.environ.get("LESSON_DATE","2026-11-10")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=4; SYS_KEY="liver"; SYS_EN="Liver"; SYS_ZH="肝臟"; ICON="🧬"
parts=[
("Caudate lobe","尾葉"),
("Liver segment","肝節段（第1–8段）"),
("Falciform ligament","鐮狀韌帶"),
("Spleen","脾臟"),
("Splenic vein","脾靜脈"),
("Esophagus","食道"),
]
terms=[
("Hepatic hemangioma","","hɪˈpætɪk hiˌmændʒiˈoʊmə","肝血管瘤",[("hepat","肝"),("-ic","…的"),("hem","血"),("angi","血管"),("-oma","瘤")],"最常見的肝臟良性腫瘤，由一團血管組成，多數沒有症狀，通常定期追蹤即可。","Ultrasound: A 1.5-cm well-defined hyperechoic nodule in segment 6, likely hemangioma.","超音波：第 6 段一顆 1.5 公分、邊界清楚的高回音結節，可能為血管瘤。"),
("Alcoholic liver disease","ALD","ˌælkəˈhɔːlɪk ˈlɪvər dɪˈziːz","酒精性肝病",[("alcohol","酒精"),("-ic","…的"),("liver","肝"),("disease","疾病")],"長期大量喝酒造成的肝傷害，可從脂肪肝、酒精性肝炎一路進展到肝硬化。","Impression: Alcoholic liver disease; AST/ALT ratio > 2 with elevated GGT.","印象：酒精性肝病；AST/ALT 比值大於 2，合併 GGT 上升。"),
("Acute hepatitis","","əˈkjuːt ˌhɛpəˈtaɪtɪs","急性肝炎",[("acute","急性"),("hepat","肝"),("-itis","發炎")],"肝臟短時間內發炎（病毒、藥物、酒精等），肝指數 ALT 明顯升高，多數可以恢復。","Impression: Acute hepatitis A; ALT 1,250 U/L, anti-HAV IgM positive.","印象：急性 A 型肝炎；ALT 1,250 U/L，A 肝 IgM 抗體陽性。"),
("Hepatic abscess","","hɪˈpætɪk ˈæbsɛs","肝膿瘍",[("hepat","肝"),("-ic","…的"),("abs-","離開"),("cess","走（膿聚集處）")],"肝臟裡細菌感染化膿形成膿包，台灣常見克雷伯氏菌，會發燒、右上腹痛，需抗生素並常要引流。","CT: A 5-cm multiloculated hypodense lesion in the right lobe, compatible with liver abscess.","電腦斷層：右葉一處 5 公分多房性低密度病灶，符合肝膿瘍。"),
("Hepatomegaly","","ˌhɛpətoʊˈmɛɡəli","肝腫大",[("hepat/o","肝"),("-megaly","腫大")],"肝臟比正常大，是一種表現而不是單一疾病，可能來自脂肪肝、肝炎、心臟衰竭等。","Abdominal ultrasound: Hepatomegaly with diffuse fatty infiltration.","腹部超音波：肝腫大，合併瀰漫性脂肪浸潤。"),
("Portal hypertension","","ˈpɔːrtl ˌhaɪpərˈtɛnʃən","門脈高壓",[("port","門"),("-al","…的"),("hyper-","過高"),("tens","張力、壓力"),("-ion","狀態")],"門靜脈血流受阻（最常因肝硬化）使壓力升高，可造成食道靜脈曲張、脾腫大、腹水。","Impression: Liver cirrhosis with portal hypertension, splenomegaly and esophageal varices.","印象：肝硬化合併門脈高壓、脾腫大及食道靜脈曲張。"),
]
report=[
("Hypoechoic","ˌhaɪpoʊɛˈkoʊɪk","低回音",[("hypo-","低、少"),("echo","回音"),("-ic","…的")],"A 2-cm hypoechoic nodule in segment 8; further CT is suggested.","第 8 段一顆 2 公分低回音結節；建議進一步電腦斷層。"),
("Posterior acoustic enhancement","pɑˈstɪriər əˈkuːstɪk ɪnˈhænsmənt","後方音響增強",[("posterior","後方"),("acoust","聲音"),("-ic","…的"),("enhance","增強"),("-ment","名詞")],"An anechoic cyst with posterior acoustic enhancement, consistent with a simple hepatic cyst.","無回音囊腫合併後方音響增強，符合單純性肝囊腫。"),
("Washout","ˈwɑːʃaʊt","洗脫（消退）",[("wash","沖洗"),("out","出去")],"Arterial phase hyperenhancement with washout in the portal venous phase, typical of HCC.","動脈期明顯增強、門脈期洗脫，為典型肝細胞癌表現。"),
]
review=[
("hepat/o","hepato","肝","hepatomegaly","肝腫大"),
("-megaly","megaly","腫大","splenomegaly","脾腫大"),
("hem/o, hemat/o","hemo, hemato","血","hematoma","血腫"),
("angi/o","angio","血管","angiography","血管攝影"),
("-oma","oma","瘤、腫塊","hemangioma","血管瘤"),
("hypo-","hypo","低、少","hypoechoic","低回音"),
("hyper-","hyper","過高、過多","hypertension","高血壓"),
("-itis","itis","發炎","hepatitis","肝炎"),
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
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 下篇：肝血管瘤、肝膿瘍與門脈高壓<br><span class="small">{SYS_EN} · {date} · Part 2</span></h1>'
H+=f'<p class="small">上篇（11/8）的肝臟構造圖再放一次方便對照 {ICON}，下面再補幾個報告常見的部位名稱。</p>'
H+='<h2>🗺️ 肝臟構造圖（沿用上篇）</h2><div class="card"><img src="data:image/png;base64,'+base64.b64encode(open(f"{ROOT}/2026-11-08/liver-diagram.png","rb").read()).decode()+'" style="width:100%;border-radius:8px" alt="Liver"><div class="small">圖片：上篇（11/8）繪製的肝臟構造示意圖（供語言學習用）。</div></div>'
H+=f'<h2>{ICON} 補充構造名稱</h2><div class="card"><div class="grid">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">肝臟超音波、電腦斷層、MRI 報告裡常看到的描述字。</p>'
for i,(en,ipa,zh,ps,s,sz) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。肝臟課程到此告一段落；下一課預告：膽囊與胰臟（Gallbladder & Pancreas）。</p>'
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
