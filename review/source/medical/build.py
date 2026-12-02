# Generic daily medical English page builder. Edit the DATA section each day.
import asyncio,base64,os,html,datetime,edge_tts,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE",datetime.date.today().isoformat())
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=2; SYS_KEY="respiratory"; SYS_EN="Respiratory System"; SYS_ZH="呼吸系統"; ICON="🫁"
IMG="/tmp/resp.png"; IMG_CREDIT='圖片：<a href="https://commons.wikimedia.org/wiki/File:Respiratory_system_complete_en.svg">Respiratory system complete (Wikimedia Commons)</a>，作者 LadyofHats（Mariana Ruiz Villarreal），公有領域（Public domain）'
# Optional: set IMG_SVG to an .svg path (or SVG string) to inline a clickable
# pronunciation diagram instead of the PNG <img>. Labels in the SVG are wired
# to play('p1'), play('p2'), ... matching parts[] (see diagram_svg.py).
# Leave as None to keep the existing PNG embedding unchanged.
IMG_SVG=None
SVG_LABELS=None  # optional override of SVG <text> names; default is parts[] English
parts=[("Nasal cavity","鼻腔"),("Pharynx","咽"),("Larynx","喉"),("Epiglottis","會厭"),("Vocal folds","聲帶"),("Trachea","氣管"),("Carina of trachea","氣管隆凸"),("Main bronchi","主支氣管"),("Right lung","右肺（三葉）"),("Left lung","左肺（兩葉）"),("Superior lobe","上葉"),("Middle lobe","中葉（只有右肺有）"),("Inferior lobe","下葉"),("Lingula of lung","舌葉（左肺小舌）"),("Oblique fissure","斜裂"),("Horizontal fissure","水平裂"),("Alveoli","肺泡"),("Diaphragm","橫膈膜")]
terms=[
("Asthma","","ˈæzmə","氣喘",[("asthma","希臘文「喘氣」")],"氣管慢性發炎、容易收縮，會喘、咳、胸悶，常反覆發作。","Diagnosis: Bronchial asthma, mild persistent, on inhaled corticosteroids.","診斷：支氣管性氣喘，輕度持續型，使用吸入型類固醇治療。"),
("Chronic obstructive pulmonary disease","COPD","ˈkrɑːnɪk əbˈstrʌktɪv ˈpʊlməˌnɛri dɪˈziːz","慢性阻塞性肺病",[("chron","時間（長期）"),("-ic","…的"),("ob-","對著、擋住"),("struct","堆疊、建造"),("-ive","…性的"),("pulmon","肺"),("-ary","…的")],"呼氣氣流長期受阻、無法完全恢復，多和抽菸有關，包含肺氣腫和慢性支氣管炎。","Spirometry: Post-bronchodilator FEV1/FVC 0.62, consistent with COPD.","肺功能檢查：使用支氣管擴張劑後 FEV1/FVC 為 0.62，符合慢性阻塞性肺病。"),
("Emphysema","","ˌɛmfəˈsiːmə","肺氣腫",[("em-","在裡面"),("physema","吹氣、膨脹")],"肺泡壁被破壞、變成大氣囊，氣吐不出來，屬於 COPD 的一種。","Chest CT: Centrilobular emphysema in both upper lobes.","胸部電腦斷層：兩側上葉小葉中心型肺氣腫。"),
("Chronic bronchitis","","ˈkrɑːnɪk brɑːŋˈkaɪtɪs","慢性支氣管炎",[("chron","時間（長期）"),("-ic","…的"),("bronch","支氣管"),("-itis","發炎")],"每年咳嗽有痰超過三個月、連續兩年以上，也屬於 COPD。","History: Productive cough for three months a year for two consecutive years, compatible with chronic bronchitis.","病史：每年咳嗽有痰三個月、連續兩年，符合慢性支氣管炎。"),
("Bronchiectasis","","ˌbrɑːŋkiˈɛktəsɪs","支氣管擴張症",[("bronchi","支氣管"),("-ectasis","擴張")],"支氣管壁受損、永久變寬，痰排不乾淨，容易反覆感染、咳血。","Chest CT: Cylindrical bronchiectasis in the right middle lobe.","胸部電腦斷層：右中葉圓柱狀支氣管擴張。"),
("Pneumonia","","nuːˈmoʊniə","肺炎",[("pneumon","肺"),("-ia","病症、狀態")],"肺部感染發炎，肺泡裡充滿發炎液體，會發燒、咳嗽、喘。","Chest X-ray: Consolidation in the right lower lobe, suggestive of pneumonia.","胸部 X 光：右下葉實質化，疑似肺炎。"),
("Pulmonary tuberculosis","TB","ˈpʊlməˌnɛri tuːˌbɜːrkjəˈloʊsɪs","肺結核",[("pulmon","肺"),("-ary","…的"),("tubercul","小結節"),("-osis","異常狀態、病")],"結核桿菌感染肺部，會久咳、體重減輕，通常要吃藥至少六個月。","Sputum culture positive for Mycobacterium tuberculosis; completed six months of anti-TB therapy.","痰培養結核分枝桿菌陽性；已完成六個月抗結核治療。"),
("Pneumothorax","","ˌnuːmoʊˈθɔːræks","氣胸",[("pneum/o","空氣"),("thorax","胸腔")],"空氣跑進肺和胸壁之間的肋膜腔，肺被壓扁，突然胸痛、喘。","Impression: Right spontaneous pneumothorax, status post chest tube drainage.","印象：右側自發性氣胸，已接受胸管引流。"),
("Pleural effusion","","ˈplʊrəl ɪˈfjuːʒən","肋膜積水（胸腔積液）",[("pleur","肋膜"),("-al","…的"),("ef-","向外"),("fus","倒、流"),("-ion","狀態")],"肋膜腔裡積了液體，原因可能是心衰竭、感染或腫瘤。","Impression: Small left pleural effusion with blunting of the costophrenic angle.","印象：左側少量肋膜積水，肋膈角變鈍。"),
("Pulmonary embolism","PE","ˈpʊlməˌnɛri ˈɛmbəˌlɪzəm","肺栓塞",[("pulmon","肺"),("-ary","…的"),("embol","栓子、塞子"),("-ism","狀態")],"血栓（多半來自腿部深層靜脈）跑到肺動脈塞住，可能致命。","CT pulmonary angiography: Filling defect in the right lower lobe pulmonary artery, consistent with pulmonary embolism.","電腦斷層肺血管攝影：右下葉肺動脈有填充缺損，符合肺栓塞。"),
("Obstructive sleep apnea","OSA","əbˈstrʌktɪv sliːp ˈæpniə","阻塞型睡眠呼吸中止症",[("ob-","擋住"),("struct","堆疊"),("-ive","…性的"),("a-","無"),("pnea","呼吸")],"睡覺時上呼吸道塌陷、呼吸一再暫停，會打鼾、白天嗜睡。","Polysomnography: AHI 32 events per hour, consistent with severe obstructive sleep apnea.","多項睡眠生理檢查：呼吸中止指數每小時 32 次，符合重度阻塞型睡眠呼吸中止症。"),
]
report=[
("Nodule","ˈnɑːdʒuːl","結節",[("nod","結"),("-ule","小")],"An 6-mm solid nodule in the left upper lobe; follow-up CT is suggested.".replace("An 6","A 6"),"左上葉一顆 6 毫米實心結節，建議追蹤電腦斷層。"),
("Ground-glass opacity (GGO)","ˈɡraʊnd ɡlæs oʊˈpæsəti","毛玻璃狀病灶",[("opac","不透明"),("-ity","性質")],"An 8-mm pure ground-glass opacity in the right upper lobe.","右上葉一顆 8 毫米純毛玻璃狀病灶。"),
("Consolidation","kənˌsɑːlɪˈdeɪʃən","實質化",[("con-","一起"),("solid","堅實"),("-ation","過程、狀態")],"Patchy consolidation in the left lower lobe.","左下葉片狀實質化。"),
("Atelectasis","ˌætəˈlɛktəsɪs","肺擴張不全（肺塌陷）",[("atel","不完全"),("-ectasis","擴張")],"Linear atelectasis at both lung bases.","兩側肺底線狀肺擴張不全。"),
("Fibrosis","faɪˈbroʊsɪs","纖維化",[("fibr","纖維"),("-osis","異常狀態")],"Fibrotic streaks in the right upper lobe, suggestive of old TB.","右上葉纖維化條紋，疑似陳舊性肺結核。"),
]
review=[("pneum/o, pneumon/o","pneumo","肺、空氣","pneumonia","肺炎"),("pulmon/o","pulmono","肺","pulmonology","胸腔醫學（胸腔內科）"),("bronch/o","broncho","支氣管","bronchoscopy","支氣管鏡檢查"),("trache/o","tracheo","氣管","tracheostomy","氣管造口術"),("pleur/o","pleuro","肋膜","pleurisy","肋膜炎"),("thorac/o","thoraco","胸、胸腔","thoracoscopy","胸腔鏡檢查"),("-pnea","pnea","呼吸","apnea","呼吸中止"),("dys-","dis","困難、異常","dyspnea","呼吸困難"),("-ectasis","ectasis","擴張","bronchiectasis","支氣管擴張症"),("-itis","itis","發炎","bronchitis","支氣管炎"),("-osis","osis","異常狀態","fibrosis","纖維化"),("-ectomy","ectomy","切除","lobectomy","肺葉切除術"),("-scopy","scopy","內視鏡檢查","laryngoscopy","喉鏡檢查")]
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
img64=None if IMG_SVG else base64.b64encode(open(IMG,"rb").read()).decode()
CSS='''body{font-family:-apple-system,"PingFang TC","Noto Sans TC",sans-serif;max-width:720px;margin:20px auto;padding:0 16px;background:#f7f9fb;color:#222}h1{font-size:22px}h2{font-size:18px;margin-top:28px;border-bottom:2px solid #9fc3e6;padding-bottom:4px}
.card{background:#fff;border-radius:12px;padding:14px 16px;margin:12px 0;box-shadow:0 1px 3px #0001}button{border:none;background:#2e7bbf;color:#fff;border-radius:50%;width:38px;height:38px;font-size:15px;cursor:pointer;vertical-align:middle;margin-right:8px;flex-shrink:0}
.t{font-size:19px;font-weight:700}.ipa{color:#777;font-family:serif}.zh{color:#1f5f99;font-weight:600}.parts span{display:inline-block;background:#e8f1fb;border-radius:8px;padding:3px 8px;margin:3px 3px 0 0;font-size:14px}.ex{display:flex;align-items:center;margin-top:8px;background:#f5f7fa;border-radius:8px;padding:6px;font-family:Menlo,Consolas,monospace,sans-serif;font-size:14px}.small{color:#666;font-size:13px;font-family:-apple-system,"PingFang TC",sans-serif}
.lab{display:flex;align-items:center;padding:3px 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:0 10px}@media(max-width:520px){.grid{grid-template-columns:1fr}}table{border-collapse:collapse;width:100%;font-size:14px}td{border-bottom:1px solid #eee;padding:5px}.box{background:#fff8e1;border:2px solid #f0c36d;border-radius:12px;padding:12px}'''
if IMG_SVG:
    CSS+=DIAGRAM_SVG_CSS
H=f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>醫學英文 {date} {SYS_ZH}</title><style>{CSS}</style></head><body>'
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH}<br><span class="small">{SYS_EN} · {date}</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">病歷、X 光、電腦斷層報告裡常看到的描述字。</p>'
for i,(en,ipa,zh,ps,s,sz) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。</p>'
with ThreadPoolExecutor(8) as ex: audios=dict(ex.map(tts,jobs.items()))
H+="<script>function play(id){document.querySelectorAll('audio').forEach(a=>{a.pause();a.currentTime=0});document.getElementById(id).play()}</script>"
H+="".join(f'<audio id="{k}" preload="none" src="data:audio/mpeg;base64,{v}"></audio>' for k,v in audios.items())+"</body></html>"
p=f"{out}/medical-english-{date}.html";open(p,"w").write(H);print(p,len(audios),"audios")
L=f"{ROOT}/log.txt"; seen=open(L).read() if os.path.exists(L) else ""
with open(L,"a") as f:
  for t in terms:
    if f"\t{t[0]}\t" not in seen: f.write(f"{date}\t{SYS_KEY}\t{t[0]}\t{t[3]}\n")
  for w in report:
    if f"\t{w[0]}\t" not in seen: f.write(f"{date}\t{SYS_KEY}-report\t{w[0]}\t{w[2]}\n")
