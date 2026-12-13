# ENT Part 1 — 2026-12-12
import asyncio,base64,os,html,edge_tts,sys,json,subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/workspace/daily-english/medical")
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-12-12")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
LESSON_NO=12; SYS_KEY="ent"; SYS_EN="Ear, Nose and Throat (ENT)"; SYS_ZH="耳鼻喉"; ICON="👂"
subprocess.run([sys.executable,f"{ROOT}/2026-12-12/ent-diagram-gen.py"],check=True)
IMG_SVG=f"{ROOT}/2026-12-12/ent-diagram.svg"
IMG=None
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的示意圖。左邊是臉部正面看到的鼻竇與鼻腔；右邊是右耳剖面：聲音經外耳道→鼓膜→中耳的聽小骨→耳蝸，耳咽管從中耳往下通到鼻咽（非實際比例，供語言學習用）。點圖上的英文標籤就能聽發音 🔊。'
parts=[
("Frontal sinus","額竇"),
("Maxillary sinus","上頷竇"),
("Nasal septum","鼻中隔"),
("External auditory canal","外耳道"),
("Tympanic membrane","鼓膜"),
("Middle ear","中耳"),
("Cochlea","耳蝸"),
("Eustachian tube","耳咽管"),
("Nasopharynx","鼻咽"),
]
terms=[
("Chronic rhinosinusitis","CRS","ˈkrɑːnɪk ˌraɪnoʊˌsaɪnəˈsaɪtɪs","慢性鼻竇炎（慢性鼻炎鼻竇炎）",[("chron/o","時間（長期）"),("-ic","…的"),("rhin/o","鼻"),("sinus","竇（骨頭裡的空腔）"),("-itis","發炎")],"鼻子和鼻竇黏膜發炎超過 12 週，鼻塞、黃綠鼻涕、臉頰脹痛、嗅覺變差。有些人會長鼻息肉；藥物控制不好時可做功能性內視鏡鼻竇手術（FESS）。","CT of paranasal sinuses: Mucosal thickening of bilateral maxillary and ethmoid sinuses, consistent with chronic rhinosinusitis.","鼻竇電腦斷層：雙側上頷竇與篩竇黏膜增厚，符合慢性鼻竇炎。"),
("Allergic rhinitis","AR","əˈlɜːrdʒɪk raɪˈnaɪtɪs","過敏性鼻炎",[("all/o","其他、異常"),("erg/o","作用、反應"),("-ic","…的"),("rhin/o","鼻"),("-itis","發炎")],"對塵蟎、花粉、動物毛屑等過敏，一直打噴嚏、流清鼻水、鼻塞、鼻子癢。台灣非常常見，多用鼻噴類固醇和抗組織胺控制，本身是良性的慢性病。","Diagnosis: Perennial allergic rhinitis; on intranasal corticosteroid spray.","診斷：常年性過敏性鼻炎；使用鼻噴類固醇治療中。"),
("Nasopharyngeal carcinoma","NPC","ˌneɪzoʊfəˈrɪndʒiəl ˌkɑːrsɪˈnoʊmə","鼻咽癌",[("nas/o","鼻"),("pharyng/o","咽"),("-eal","…的"),("carcin/o","癌"),("-oma","腫瘤")],"長在鼻腔後方「鼻咽」的癌症，和 EB 病毒（Epstein-Barr virus）有關，台灣和華南地區較常見。早期常見單側耳悶（中耳積水）、頸部腫塊、鼻涕帶血絲；主要用放射治療（常合併化療）。","Pathology: Nasopharynx, biopsy — non-keratinizing carcinoma, EBER-positive.","病理：鼻咽切片──非角化型癌，EBER（EB 病毒原位雜交）陽性。"),
("Chronic otitis media","COM","ˈkrɑːnɪk oʊˈtaɪtɪs ˈmiːdiə","慢性中耳炎",[("ot/o","耳"),("-itis","發炎"),("media","中間（中耳）")],"中耳長期發炎，常合併鼓膜穿孔、反覆耳朵流膿、聽力下降。可用鼓室成形術（tympanoplasty）修補鼓膜；若有膽脂瘤（cholesteatoma）會破壞骨頭，需要手術清除。","Diagnosis: Chronic otitis media with tympanic membrane perforation, left ear; s/p tympanoplasty.","診斷：左耳慢性中耳炎合併鼓膜穿孔；已接受鼓室成形術。"),
("Sensorineural hearing loss","SNHL","ˌsɛnsəriˈnʊrəl ˈhɪrɪŋ lɔːs","感音神經性聽力損失（感音性聽損）",[("sens/o","感覺"),("-ory","…的"),("neur/o","神經"),("-al","…的")],"問題出在內耳（耳蝸）或聽神經，通常是永久性的，老年性聽損、噪音性聽損都屬於這一類，嚴重時配戴助聽器或人工電子耳。另一類「傳導性聽損」（conductive）出在外耳或中耳，常可治療。","Pure-tone audiometry: Bilateral moderate sensorineural hearing loss, worse at high frequencies.","純音聽力檢查：雙側中度感音神經性聽力損失，高頻較嚴重。"),
("Deviated nasal septum","DNS","ˈdiːvieɪtɪd ˈneɪzəl ˈsɛptəm","鼻中隔彎曲",[("de-","離開"),("via","道路"),("-ate","動作"),("nas/o","鼻"),("-al","…的"),("sept/o","隔牆")],"分隔左右鼻腔的鼻中隔歪向一邊，造成單側鼻塞、打鼾。很多人有輕微彎曲沒症狀；嚴重時做鼻中隔矯正手術（septoplasty），常和下鼻甲手術一起做。","Impression: Deviated nasal septum to the right with bilateral inferior turbinate hypertrophy; septoplasty suggested.","印象：鼻中隔向右彎曲，合併雙側下鼻甲肥厚；建議鼻中隔矯正手術。"),
]
report=[
("Mucosal thickening","mjuːˈkoʊsəl ˈθɪkənɪŋ","黏膜增厚",[("mucos/o","黏膜"),("-al","…的"),("thicken","變厚"),("-ing","狀態")],"Mild mucosal thickening in the right maxillary sinus.","右側上頷竇輕度黏膜增厚。"),
("Air-fluid level","ɛr ˈfluːɪd ˈlɛvəl","氣液平面（空氣和液體的交界面）",[("air","空氣"),("fluid","液體"),("level","水平面")],"Air-fluid level in the left maxillary sinus, suggestive of acute sinusitis.","左側上頷竇有氣液平面，疑似急性鼻竇炎。"),
("Perforation","ˌpɜːrfəˈreɪʃən","穿孔",[("per-","穿過"),("forat","鑽孔"),("-ion","狀態")],"Otoscopy: Central perforation of the right tympanic membrane, dry.","耳鏡檢查：右側鼓膜中央穿孔，乾燥（無分泌物）。"),
]
review=[
("rhin/o","rhino","鼻","rhinoplasty","鼻整形手術"),
("nas/o","nayzo","鼻","nasogastric tube","鼻胃管"),
("pharyng/o","fa ring go","咽","pharyngitis","咽炎"),
("ot/o","oto","耳","otoscope","耳鏡"),
("tympan/o","timpano","鼓膜、鼓室","tympanometry","鼓室圖檢查（測中耳壓力）"),
("sept/o","septo","隔、隔牆","septoplasty","鼻中隔矯正手術"),
("-plasty","plasty","成形、修補手術","tympanoplasty","鼓室成形術"),
("neur/o","nooro","神經","neuralgia","神經痛"),
("carcin/o","carcino","癌","carcinogen","致癌物"),
("per-","per","穿過","percutaneous","經皮的"),
]
PENDING="""ent part 2 (next medical day)
Diagnoses: Benign paroxysmal positional vertigo (BPPV) 良性陣發性姿勢性眩暈（耳石症）; Meniere's disease 梅尼爾氏症; Tinnitus 耳鳴; Sudden sensorineural hearing loss (SSNHL) 突發性耳聾; Vocal fold polyp / nodules 聲帶息肉／結節; Chronic tonsillitis 慢性扁桃腺炎
Report words: Pure-tone audiometry (PTA) 純音聽力檢查; Tympanogram 鼓室圖; Laryngoscopy 喉鏡檢查
Diagram: fresh close-up — inner ear (semicircular canals, vestibule, otoliths, cochlea) and/or throat-larynx side view (tonsils, vocal folds, epiglottis)
Build script reference: /workspace/daily-english/medical/build-2026-12-12.py
"""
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
H=f'<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>醫學英文 {date} {SYS_ZH} 上篇 part1</title><style>{CSS}</style></head><body>'
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 上篇（part1）：慢性鼻竇炎、過敏性鼻炎、鼻咽癌、慢性中耳炎、感音神經性聽損與鼻中隔彎曲<br><span class="small">{SYS_EN} · {date} · Part 1</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">耳鼻喉病歷、鼻竇電腦斷層、耳鏡檢查報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz,*aud) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(aud[0] if aud else en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。下一課：耳鼻喉下篇（耳石症、梅尼爾氏症、耳鳴、突發性耳聾、聲帶息肉等）。</p>'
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
json.dump(jobs,open(f"{out}/audio-map.json","w"),ensure_ascii=False,indent=1)
open(f"{ROOT}/pending-part2.txt","w").write(PENDING)
print("pending-part2.txt written")
