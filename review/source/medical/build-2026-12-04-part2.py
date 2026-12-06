# Skin Part 2 — 2026-12-04
import asyncio,base64,os,html,shutil,edge_tts,sys,json,subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/workspace/daily-english/medical")
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-12-04")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
LESSON_NO=10; SYS_KEY="skin"; SYS_EN="Skin"; SYS_ZH="皮膚"; ICON="🖐️"
subprocess.run([sys.executable,f"{ROOT}/2026-12-04/skin-part2-closeup-gen.py"],check=True)
IMG_SVG=f"{ROOT}/2026-12-04/skin-part2-closeup.svg"
IMG=None
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的皮膚放大特寫（表皮各層、真皮乳突裡的微血管環與感覺神經末梢、豎毛肌、皮下脂肪細胞；非實際比例，供語言學習用）。點圖上的英文標籤就能聽發音 🔊。'
parts=[
("Stratum corneum","角質層"),
("Stratum spinosum","棘狀層"),
("Keratinocyte","角質細胞"),
("Dermal papilla","真皮乳突"),
("Sensory nerve ending","感覺神經末梢"),
("Capillary loop","微血管環"),
("Arrector pili muscle","豎毛肌"),
("Adipocyte","脂肪細胞"),
]
terms=[
("Actinic keratosis","AK","ækˈtɪnɪk ˌkɛrəˈtoʊsɪs","日光性角化症",[("actin/o","光線"),("-ic","…的"),("kerat/o","角質"),("-osis","狀態")],"長年日曬造成的粗糙、摸起來像砂紙的紅褐色脫屑小斑，常在臉、頭皮、手背。屬於癌前病變，少部分會變成鱗狀細胞癌，常用冷凍治療或藥膏處理。","Pathology: Actinic keratosis with mild keratinocyte atypia; no invasive carcinoma.","病理：日光性角化症，伴輕度角質細胞非典型性；無侵襲性癌。"),
("Lipoma","","lɪˈpoʊmə","脂肪瘤",[("lip/o","脂肪"),("-oma","腫瘤")],"由成熟脂肪細胞組成、軟軟可推動的皮下良性腫塊，非常常見，通常不痛、長得很慢。","Ultrasound: A 3.2 cm well-circumscribed subcutaneous mass, compatible with lipoma.","超音波：3.2 公分、邊界清楚的皮下腫塊，符合脂肪瘤。"),
("Epidermoid cyst","","ˌɛpɪˈdɜːrmɔɪd sɪst","表皮樣囊腫（俗稱粉瘤）",[("epi-","上面"),("derm/o","皮膚"),("-oid","像…的"),("cyst","囊")],"表皮細胞跑到皮下包成一個小囊，裡面塞滿白色、有臭味的角質，表面常有一個小黑點。良性；發炎時會紅腫，要連囊壁一起切除才不易復發。","Pathology: Ruptured epidermoid cyst with foreign-body giant cell reaction.","病理：破裂的表皮樣囊腫，伴異物巨細胞反應。"),
("Herpes zoster","HZ","ˈhɜːrpiːz ˈzɑːstər","帶狀皰疹（皮蛇）",[("herpes","爬行（希臘文）"),("zoster","帶子（希臘文）")],"小時候得過的水痘病毒躲在神經節裡，免疫力下降時再活化，沿著一條神經的分布區長出一整排水泡，很痛；有些人之後會有帶狀皰疹後神經痛。","Diagnosis: Herpes zoster involving the left T5 dermatome.","診斷：帶狀皰疹，侵犯左側第五胸神經皮節。"),
("Cellulitis","","ˌsɛljəˈlaɪtɪs","蜂窩性組織炎",[("cellul/o","小細胞、小格子"),("-itis","發炎")],"細菌（多為鏈球菌或金黃色葡萄球菌）從小傷口鑽進真皮和皮下組織造成的感染，局部紅、腫、熱、痛，最常見於小腿，需要用抗生素治療。","Assessment: Right lower leg cellulitis; started on oral antibiotics.","評估：右小腿蜂窩性組織炎；開始口服抗生素。"),
("Chronic urticaria","","ˈkrɑːnɪk ˌɜːrtɪˈkɛriə","慢性蕁麻疹",[("chron/o","時間"),("-ic","…的"),("urtic/o","蕁麻（植物）"),("-aria","…的狀況")],"皮膚突然冒出很癢的膨疹（一塊塊澎起來），通常一天內消退卻反覆出現；超過 6 週就叫慢性。多數找不到原因，主要用抗組織胺控制。","Assessment: Chronic spontaneous urticaria for 4 months, controlled with antihistamines.","評估：慢性自發性蕁麻疹 4 個月，以抗組織胺控制中。"),
]
report=[
("Excisional biopsy","ɪkˈsɪʒənəl ˈbaɪɑːpsi","切除式切片（整顆切下送檢）",[("ex-","向外"),("cis","切"),("-ion","動作"),("bi/o","生命"),("-opsy","觀看")],"Procedure: Excisional biopsy of the back skin lesion; specimen sent for pathology.","處置：背部皮膚病灶切除式切片；檢體送病理檢查。"),
("Induration","ˌɪndʊˈreɪʃən","硬結（組織變硬）",[("in-","使、進入"),("dur/o","硬"),("-ation","狀態")],"Physical exam: A 5 x 4 cm area of erythema and induration over the left shin.","理學檢查：左小腿前側有 5 × 4 公分的紅斑及硬結區域。"),
("Atypia","eɪˈtɪpiə","非典型性（細胞異型）",[("a-","不、沒有"),("typ/o","類型"),("-ia","狀態")],"Microscopic: Basal keratinocytes show moderate atypia; no dermal invasion.","鏡檢：基底層角質細胞呈中度非典型性；無真皮侵犯。"),
]
review=[
("actin/o","actino","光線","actinic damage","日光損傷"),
("lip/o","lipo","脂肪","liposuction","抽脂"),
("epi-","eppy","上面、外層","epigastric","上腹部的"),
("-oid","oyd","像…的","lymphoid","淋巴樣的"),
("chron/o","krono","時間","chronological","按時間順序的"),
("dur/o","duro","硬","dura mater","硬腦膜"),
("bi/o","bio","生命","biology","生物學"),
("-opsy","opsee","觀看、檢查","autopsy","解剖驗屍"),
("a-","ay","不、沒有","asymptomatic","無症狀的"),
("typ/o","typo","類型","typical","典型的"),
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
H=f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>醫學英文 {date} {SYS_ZH} 下篇 part2</title><style>{CSS}</style></head><body>'
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 下篇（part2）：日光性角化症、脂肪瘤、表皮樣囊腫、帶狀皰疹、蜂窩性組織炎與慢性蕁麻疹<br><span class="small">{SYS_EN} · {date} · Part 2</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">皮膚科門診病歷、切片病理報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz,*aud) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(aud[0] if aud else en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。皮膚課程到此告一段落 🎉 下一課：眼睛。</p>'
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
json.dump(jobs,open(f"{out}/audio-map.json","w"),ensure_ascii=False,indent=1)
open(f"{ROOT}/pending-part2.txt","w").write("")
print("pending-part2.txt cleared")
