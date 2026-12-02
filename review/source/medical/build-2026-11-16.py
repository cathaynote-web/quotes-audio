# Endocrine & Metabolic Part 1 — 2026-11-16
import asyncio,base64,os,html,shutil,edge_tts,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-11-16")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=6; SYS_KEY="endocrine-metabolic"; SYS_EN="Endocrine & Metabolic"; SYS_ZH="內分泌與代謝"; ICON="🦋"
IMG=f"{out}/endocrine-diagram.png"
shutil.copy2("/tmp/endo/d.png", IMG)
shutil.copy2("/tmp/endo/d.svg", f"{out}/endocrine-diagram.svg")
IMG_SVG=f"{out}/endocrine-diagram.svg"  # inline clickable labels; see diagram_svg.py
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的內分泌腺體位置示意圖（供語言學習用，非實際比例）。副甲狀腺通常有 4 顆，藏在甲狀腺後方；男女的性腺畫在同一張圖上只是方便對照。'
parts=[
("Hypothalamus","下視丘"),
("Pituitary gland","腦下垂體"),
("Thyroid gland","甲狀腺"),
("Parathyroid glands","副甲狀腺"),
("Adrenal glands","腎上腺"),
("Pancreas, islets","胰臟（胰島）"),
("Ovaries","卵巢"),
("Testes","睪丸"),
]
terms=[
("Type 2 diabetes mellitus","T2DM","taɪp tuː ˌdaɪəˈbiːtiːz məˈlaɪtəs","第二型糖尿病",[("dia-","穿過"),("-betes","走（尿一直流出）"),("mellitus","像蜂蜜的、甜的")],"最常見的糖尿病，身體對胰島素反應變差（胰島素阻抗），血糖長期偏高。台灣常用診斷標準：空腹血糖 ≥126 mg/dL，或 HbA1c ≥6.5%，或 OGTT 兩小時 ≥200 mg/dL。","Diagnosis: Type 2 diabetes mellitus, HbA1c 8.2%, on metformin.","診斷：第二型糖尿病，糖化血色素 8.2%，使用 metformin 治療中。"),
("Impaired fasting glucose","IFG","ɪmˈpɛrd ˈfæstɪŋ ˈɡluːkoʊs","空腹血糖偏高（空腹血糖異常）",[("im-","不"),("pair","好的、完整的"),("-ed","…的")],"屬於「糖尿病前期」（prediabetes）。空腹血糖 100–125 mg/dL，還沒到糖尿病，但將來變糖尿病的風險較高；HbA1c 5.7–6.4% 也算前期。","Lab: Fasting glucose 112 mg/dL, consistent with impaired fasting glucose.","檢驗：空腹血糖 112 mg/dL，符合空腹血糖偏高。"),
("Dyslipidemia","","ˌdɪslɪpɪˈdiːmiə","血脂異常",[("dys-","異常、不良"),("lip","脂肪"),("-emia","血液狀態")],"血中膽固醇或三酸甘油酯不正常，例如 LDL（壞膽固醇）太高、HDL（好膽固醇）太低、TG 太高。是動脈粥狀硬化和心血管疾病的重要危險因子。","Assessment: Dyslipidemia with LDL-C 168 mg/dL; statin therapy started.","評估：血脂異常，低密度膽固醇 168 mg/dL；開始使用 statin 藥物。"),
("Hyperthyroidism","","ˌhaɪpərˈθaɪrɔɪdɪzəm","甲狀腺機能亢進症",[("hyper-","過多、過高"),("thyr/o","甲狀腺"),("-oid","像…的"),("-ism","狀態")],"甲狀腺荷爾蒙太多，新陳代謝變快：心悸、手抖、怕熱、體重減輕。最常見原因是葛瑞夫茲病（Graves' disease）。抽血常見 TSH 很低、free T4 升高。","Impression: Hyperthyroidism, likely Graves' disease; TSH suppressed, free T4 elevated.","印象：甲狀腺機能亢進，可能為葛瑞夫茲病；TSH 被抑制、游離 T4 升高。"),
("Hypothyroidism","","ˌhaɪpoʊˈθaɪrɔɪdɪzəm","甲狀腺機能低下症",[("hypo-","不足、過低"),("thyr/o","甲狀腺"),("-oid","像…的"),("-ism","狀態")],"甲狀腺荷爾蒙不夠，代謝變慢：疲倦、怕冷、體重增加、便秘。常見原因是橋本氏甲狀腺炎，或甲狀腺手術、放射碘治療後。通常補充甲狀腺素（levothyroxine）。","Diagnosis: Primary hypothyroidism, TSH 12.4 mIU/L, on levothyroxine.","診斷：原發性甲狀腺機能低下，TSH 12.4 mIU/L，服用甲狀腺素中。"),
("Thyroid nodule","","ˈθaɪrɔɪd ˈnɑːdʒuːl","甲狀腺結節",[("thyr/o","甲狀腺"),("-oid","像…的"),("nod","結"),("-ule","小")],"甲狀腺裡的小腫塊，健檢超音波非常常見，絕大多數是良性。依超音波特徵（如 TI-RADS 分級）決定是否要細針抽吸（FNA）檢查。","Ultrasound: A 1.2-cm hypoechoic thyroid nodule in the right lobe; FNA is recommended.","超音波：右葉一顆 1.2 公分低回音甲狀腺結節；建議細針抽吸。"),
]
report=[
("Glycated hemoglobin (HbA1c)","ˈɡlaɪkeɪtɪd ˈhiːməˌɡloʊbɪn","糖化血色素",[("glyc","糖"),("-ated","被…的"),("hem/o","血"),("globin","球蛋白")],"HbA1c 7.4%, indicating suboptimal glycemic control.","糖化血色素 7.4%，表示血糖控制不理想。"),
("Heterogeneous","ˌhɛtərəˈdʒiːniəs","不均質",[("hetero-","不同的"),("gen","種類"),("-ous","…的")],"Ultrasound: Heterogeneous echotexture of the thyroid gland, suggestive of thyroiditis.","超音波：甲狀腺回音不均質，疑似甲狀腺炎。"),
("Hypervascularity","ˌhaɪpərˌvæskjəˈlærəti","血流增加（血管增生）",[("hyper-","過多"),("vascul","血管"),("-arity","…的性質")],"Doppler: Diffuse hypervascularity of the thyroid gland, compatible with Graves' disease.","都卜勒超音波：甲狀腺瀰漫性血流增加，符合葛瑞夫茲病。"),
]
review=[
("hyper-","hyper","過多、過高","hyperthyroidism","甲狀腺機能亢進"),
("hypo-","hypo","不足、過低","hypothyroidism","甲狀腺機能低下"),
("thyr/o","thyro","甲狀腺","thyroiditis","甲狀腺炎"),
("dys-","dis","異常、不良","dyslipidemia","血脂異常"),
("lip/o","lipo","脂肪","lipoma","脂肪瘤"),
("-emia","ee mee uh","血液狀態","hyperglycemia","高血糖"),
("glyc/o","glyco","糖","glycosuria","糖尿（尿中有糖）"),
("-ism","ism","狀態","hypothyroidism","甲狀腺機能低下"),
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
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 上篇：糖尿病、血脂異常與甲狀腺<br><span class="small">{SYS_EN} · {date} · Part 1</span></h1>'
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
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。下篇預告：橋本氏甲狀腺炎、甲狀腺乳突癌、第一型糖尿病、代謝症候群、高尿酸血症與腎上腺腺瘤。</p>'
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
pending='''PART 2 PLAN — Endocrine & Metabolic (內分泌與代謝) 下篇
================================
status: pending
organ / SYS_KEY: endocrine-metabolic
SYS_EN: Endocrine & Metabolic
SYS_ZH: 內分泌與代謝
LESSON_NO: 6
ICON: 🦋
title: 第 6 課 · 內分泌與代謝 下篇：橋本氏甲狀腺炎、甲狀腺乳突癌、第一型糖尿病、代謝症候群、高尿酸血症與腎上腺腺瘤

This is PART 2 of 2. Part 1 was built on 2026-11-16
(/workspace/daily-english/medical/2026-11-16/medical-english-2026-11-16.html),
built by /workspace/daily-english/medical/build-2026-11-16.py (adapt it; part-2 style see build-2026-11-14-part2.py).

NO NEW DIAGRAM: reuse
  PNG: /workspace/daily-english/medical/2026-11-16/endocrine-diagram.png

Part 1 already taught — DO NOT REPEAT:
  Type 2 diabetes mellitus, Impaired fasting glucose, Dyslipidemia,
  Hyperthyroidism, Hypothyroidism, Thyroid nodule
  Report words: Glycated hemoglobin (HbA1c), Heterogeneous, Hypervascularity

Part 2 diagnoses (these 6, in this order):
  1. Hashimoto's thyroiditis  橋本氏甲狀腺炎
  2. Papillary thyroid carcinoma (PTC)  甲狀腺乳突癌
  3. Type 1 diabetes mellitus (T1DM)  第一型糖尿病
  4. Metabolic syndrome  代謝症候群
  5. Hyperuricemia  高尿酸血症
  6. Adrenal adenoma  腎上腺腺瘤

Part 2 report words (these 3):
  1. Microcalcification  微鈣化
  2. Taller-than-wide  高大於寬（縱橫比>1）
  3. Incidental finding (incidentaloma)  偶然發現（偶發瘤）

Output filename: medical-english-YYYY-MM-DD-part2.html in that day's folder.
After part 2 is built, clear this pending-part2.txt. The organ after this is brain and nerves.
'''
open(f"{ROOT}/pending-part2.txt","w").write(pending)
print("pending-part2.txt written")
