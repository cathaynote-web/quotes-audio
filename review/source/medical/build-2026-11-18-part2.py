# Endocrine & Metabolic Part 2 — 2026-11-18
import asyncio,base64,os,html,shutil,edge_tts,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-11-18")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=6; SYS_KEY="endocrine-metabolic"; SYS_EN="Endocrine & Metabolic"; SYS_ZH="內分泌與代謝"; ICON="🦋"
IMG=None
shutil.copy2("/tmp/endo2/d.svg", f"{out}/endocrine-closeup.svg")
IMG_SVG=f"{out}/endocrine-closeup.svg"
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的甲狀腺與腎上腺／胰臟局部放大示意圖（供語言學習用，非實際比例）。點圖上的標籤就能聽發音 🔊。'
parts=[
("Right lobe","右葉（甲狀腺）"),
("Left lobe","左葉（甲狀腺）"),
("Isthmus","峽部"),
("Trachea","氣管"),
("Parathyroid glands","副甲狀腺"),
("Adrenal gland","腎上腺"),
("Kidney","腎臟"),
("Pancreas","胰臟"),
("Pancreatic islets","胰島（蘭氏小島）"),
]
terms=[
("Hashimoto's thyroiditis","","ˌhɑːʃiˈmoʊtoʊz ˌθaɪrɔɪˈdaɪtɪs","橋本氏甲狀腺炎",[("Hashimoto","橋本醫師（人名）"),("thyr/o","甲狀腺"),("-itis","發炎")],"自體免疫攻擊甲狀腺的慢性發炎，也叫慢性淋巴球性甲狀腺炎。抽血常見抗甲狀腺過氧化酶抗體（anti-TPO）陽性；是甲狀腺機能低下最常見的原因之一，但很多人甲狀腺功能還正常。","Ultrasound: Diffusely heterogeneous, hypoechoic thyroid; anti-TPO positive, consistent with Hashimoto's thyroiditis.","超音波：甲狀腺瀰漫性不均質、低回音；anti-TPO 陽性，符合橋本氏甲狀腺炎。"),
("Papillary thyroid carcinoma","PTC","ˈpæpəˌlɛri ˈθaɪrɔɪd ˌkɑːrsɪˈnoʊmə","甲狀腺乳突癌",[("papill/o","乳頭狀"),("-ary","…的"),("carcin/o","癌"),("-oma","腫瘤")],"最常見的甲狀腺癌（約占八成以上），長得慢、預後通常很好。超音波常見低回音、微鈣化、高大於寬；細針抽吸（FNA）或手術病理確診。","Pathology: Papillary thyroid carcinoma, 1.5 cm, confined to the thyroid; margins negative.","病理：甲狀腺乳突癌，1.5 公分，侷限於甲狀腺內；切緣陰性。"),
("Type 1 diabetes mellitus","T1DM","taɪp wʌn ˌdaɪəˈbiːtiːz məˈlaɪtəs","第一型糖尿病",[("dia-","穿過"),("-betes","走（尿一直流出）"),("mellitus","像蜂蜜的、甜的")],"自體免疫破壞胰島的 β 細胞，身體幾乎不會自己製造胰島素，必須終身打胰島素。常在兒童或年輕時發病；檢驗可見 C-peptide 很低、GAD 抗體陽性。","Diagnosis: Type 1 diabetes mellitus since age 12, on insulin pump therapy.","診斷：12 歲起患第一型糖尿病，使用胰島素幫浦治療中。"),
("Metabolic syndrome","","ˌmɛtəˈbɑːlɪk ˈsɪndroʊm","代謝症候群",[("meta-","改變"),("bol","拋、投"),("-ic","…的"),("syn-","一起"),("-drome","跑（症狀一起出現）")],"台灣（國健署）標準：下列 5 項中有 3 項以上——腰圍男 ≥90／女 ≥80 公分、血壓 ≥130/85 mmHg、空腹血糖 ≥100 mg/dL、三酸甘油酯 ≥150 mg/dL、HDL 男 <40／女 <50 mg/dL（有服藥也算）。心血管病和糖尿病風險較高。","Assessment: Metabolic syndrome — waist 96 cm, TG 210 mg/dL, HDL 35 mg/dL, BP 138/88 mmHg.","評估：代謝症候群——腰圍 96 公分、三酸甘油酯 210、HDL 35 mg/dL、血壓 138/88 mmHg。"),
("Hyperuricemia","","ˌhaɪpərˌjʊərɪˈsiːmiə","高尿酸血症",[("hyper-","過多、過高"),("uric","尿酸"),("-emia","血液狀態")],"血中尿酸太高，一般以 >7.0 mg/dL 為界。多數人沒症狀，但會增加痛風和尿酸結石的風險，也常和代謝症候群一起出現。","Lab: Serum uric acid 8.6 mg/dL, hyperuricemia; no history of gout.","檢驗：血清尿酸 8.6 mg/dL，高尿酸血症；無痛風病史。"),
("Adrenal adenoma","","əˈdriːnəl ˌædəˈnoʊmə","腎上腺腺瘤",[("ad-","靠近"),("ren","腎"),("-al","…的"),("aden/o","腺"),("-oma","腫瘤")],"腎上腺皮質的良性腫瘤，常在電腦斷層意外發現。沒打顯影劑的 CT 若密度很低（≤10 HU，富含脂肪）通常是良性；還要抽血驗看看有沒有分泌過多荷爾蒙（如皮質醇、醛固酮）。","CT: A 1.8-cm left adrenal nodule, 5 HU on non-contrast scan, compatible with a lipid-rich adenoma.","電腦斷層：左側腎上腺 1.8 公分結節，未顯影 5 HU，符合富含脂肪的腺瘤。"),
]
report=[
("Microcalcification","ˌmaɪkroʊˌkælsɪfɪˈkeɪʃən","微鈣化",[("micro-","微小"),("calc","鈣"),("-ification","…化")],"Ultrasound: A 0.9-cm solid hypoechoic nodule with microcalcifications, TI-RADS 5.","超音波：0.9 公分實心低回音結節，伴微鈣化，TI-RADS 第 5 級。"),
("Taller-than-wide","ˈtɔːlər ðən ˈwaɪd","高大於寬（縱橫比 >1）",[("taller","比較高"),("than","比"),("wide","寬")],"The nodule is taller-than-wide on the transverse view, a suspicious feature.","橫切面上結節高大於寬，屬於可疑特徵。"),
("Incidental finding (incidentaloma)","ˌɪnsɪˈdɛntəl ˈfaɪndɪŋ","偶然發現（偶發瘤）",[("incident","偶然發生的事"),("-al","…的"),("-oma","腫瘤")],"Incidental finding: A 1.5-cm right adrenal incidentaloma on abdominal CT; hormonal workup advised.","偶然發現：腹部電腦斷層見右側腎上腺 1.5 公分偶發瘤；建議做荷爾蒙檢查。"),
]
review=[
("-itis","eye tis","發炎","pancreatitis","胰臟炎"),
("papill/o","papillo","乳頭狀","papilloma","乳突瘤"),
("carcin/o","carcino","癌","carcinoma","癌"),
("aden/o","adeno","腺","adenocarcinoma","腺癌"),
("-oma","oh muh","腫瘤","lipoma","脂肪瘤"),
("ren/o","reeno","腎","renal cyst","腎囊腫"),
("micro-","micro","微小","microalbuminuria","微量白蛋白尿"),
("syn-","sin","一起","syndrome","症候群"),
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
H=f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>醫學英文 {date} {SYS_ZH} 下篇 -part2</title><style>{CSS}</style></head><body>'
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 下篇：橋本氏甲狀腺炎、甲狀腺乳突癌、第一型糖尿病、代謝症候群、高尿酸血症與腎上腺腺瘤<br><span class="small">{SYS_EN} · {date} · Part 2</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">病歷、檢驗與超音波報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。內分泌與代謝課程到此告一段落；下一課預告：腦與神經（Brain & Nerves）。</p>'
print(f"Generating {len(jobs)} audio clips...")
with ThreadPoolExecutor(8) as ex: audios=dict(ex.map(tts,jobs.items()))
for k,v in audios.items():
  if not v: raise RuntimeError(f"empty audio: {k}")
  mp3=f"{out}/{k}.mp3"
  if not os.path.exists(mp3) or os.path.getsize(mp3)==0:
    raise RuntimeError(f"missing/empty mp3: {k}")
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
open(f"{ROOT}/pending-part2.txt","w").write("")
print("pending-part2.txt cleared")
