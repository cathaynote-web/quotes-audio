# Kidneys & Urinary System Part 2 — 2026-11-30
import asyncio,base64,os,html,shutil,edge_tts,sys,json,subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-11-30")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=9; SYS_KEY="kidneys-urinary"; SYS_EN="Kidneys & Urinary System"; SYS_ZH="腎臟與泌尿系統"; ICON="🫘"
IMG=None
subprocess.run([sys.executable,f"{ROOT}/2026-11-30/urinary-part2-closeup-gen.py"],check=True)
IMG_SVG=f"{ROOT}/2026-11-30/urinary-part2-closeup.svg"
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的腎臟剖面（腎細胞癌 vs 血管肌肉脂肪瘤）與男性骨盆側面局部放大示意圖（供語言學習用，非實際比例）。點圖上的標籤就能聽發音 🔊。'
parts=[
("Renal capsule","腎包膜（腎臟外層薄膜）"),
("Renal mass","腎腫塊（圖中畫的是腎細胞癌）"),
("Detrusor muscle","逼尿肌（膀胱壁肌肉）"),
("Urothelium","泌尿上皮（膀胱內襯）"),
("Bladder neck","膀胱頸"),
("Ureteral orifice","輸尿管開口"),
("Seminal vesicle","儲精囊"),
("Prostate gland","攝護腺（前列腺）"),
]
terms=[
("Renal cell carcinoma","RCC","ˈriːnəl sɛl ˌkɑːrsɪˈnoʊmə","腎細胞癌",[("ren/o","腎"),("-al","…的"),("cell","細胞"),("carcin/o","癌"),("-oma","腫瘤")],"成人最常見的腎臟惡性腫瘤，最常見亞型是亮細胞型（clear cell RCC）。很多是做超音波或 CT 時意外發現；典型是會顯影的實心腫塊。小顆的常做部分腎切除。","CT: 3.5-cm enhancing solid mass in the right kidney, suspicious for renal cell carcinoma.","CT：右腎 3.5 公分會顯影的實心腫塊，懷疑腎細胞癌。"),
("Renal angiomyolipoma","AML","ˈriːnəl ˌændʒioʊˌmaɪoʊlɪˈpoʊmə","腎血管肌肉脂肪瘤",[("angi/o","血管"),("my/o","肌肉"),("lip/o","脂肪"),("-oma","腫瘤")],"最常見的腎臟良性腫瘤，由血管、平滑肌、脂肪組成。超音波常是很亮的小結節，CT 看到脂肪就可確診。超過約 4 公分較容易出血，才需要處理；多發時要想到結節性硬化症。","Ultrasound: 1.2-cm echogenic nodule in the left kidney, likely angiomyolipoma.","超音波：左腎 1.2 公分高回音結節，可能為血管肌肉脂肪瘤。"),
("Benign prostatic hyperplasia","BPH","bɪˈnaɪn prɑːˈstætɪk ˌhaɪpərˈpleɪʒə","良性攝護腺肥大（良性前列腺增生）",[("benign","良性"),("prostat/o","攝護腺"),("-ic","…的"),("hyper-","過多"),("-plasia","生長、形成")],"年紀大的男性攝護腺變大、壓到中間的尿道：尿流變細、解不乾淨、夜尿。不是癌症，也不會變成癌症。超音波會寫攝護腺體積（正常約 20–25 mL）。","Ultrasound: Enlarged prostate, volume 48 mL, compatible with BPH.","超音波：攝護腺變大，體積 48 毫升，符合良性攝護腺肥大。"),
("Urinary tract infection","UTI","ˈjʊrɪˌnɛri trækt ɪnˈfɛkʃən","泌尿道感染",[("urin/o","尿"),("-ary","…的"),("tract","道、管路"),("in-","進入"),("fect","做、放"),("-ion","名詞")],"細菌（最常見大腸桿菌 E. coli）從尿道往上跑。停在膀胱叫膀胱炎（cystitis，頻尿、解尿痛），最常見；跑到腎臟叫腎盂腎炎（pyelonephritis，發燒、腰痛）。女性較常見。","Diagnosis: Urinary tract infection (acute cystitis); urine culture: E. coli.","診斷：泌尿道感染（急性膀胱炎）；尿液培養：大腸桿菌。"),
("Urothelial carcinoma of the bladder","","ˌjʊroʊˈθiːliəl ˌkɑːrsɪˈnoʊmə əv ðə ˈblædər","膀胱泌尿上皮癌",[("ur/o","尿"),("theli/o","上皮（表層）"),("-al","…的"),("carcin/o","癌"),("-oma","腫瘤")],"膀胱最常見的癌症（舊稱移行細胞癌 transitional cell carcinoma）。典型症狀是無痛性血尿，吸菸是最大危險因子。靠膀胱鏡和經尿道膀胱腫瘤刨除（TURBT）取病理；重點看分化程度（low / high grade）和有沒有侵犯逼尿肌。","Pathology (TURBT): High-grade papillary urothelial carcinoma, non-invasive (pTa).","病理（經尿道膀胱腫瘤刨除）：高惡性度乳頭狀泌尿上皮癌，非侵犯性（pTa）。"),
("Overactive bladder","OAB","ˌoʊvərˈæktɪv ˈblædər","膀胱過動症",[("over-","過度"),("act","動、做"),("-ive","…的"),("bladder","膀胱")],"以「尿急」為主，常合併頻尿、夜尿，有時來不及到廁所就漏尿（急迫性尿失禁）。和逼尿肌不自主收縮有關；要先排除泌尿道感染等原因。不是感染，也不是癌症。","Assessment: Overactive bladder with urge incontinence; urinalysis negative.","評估：膀胱過動症合併急迫性尿失禁；尿液檢查陰性。"),
]
# (en, ipa, zh, parts, example, example_zh, audio_text_optional)
report=[
("Post-void residual (PVR)","poʊst vɔɪd rɪˈzɪdʒuəl","餘尿量（解尿後殘餘尿量）",[("post-","之後"),("void","排空（解尿）"),("residu","剩下"),("-al","…的")],"Bladder ultrasound: Post-void residual 150 mL.","膀胱超音波：餘尿量 150 毫升（一般 &lt; 50 毫升算正常，偏多代表解不乾淨，常見於攝護腺肥大）。","Post-void residual. P V R."),
("Pyuria","paɪˈjʊriə","膿尿",[("py/o","膿"),("-uria","尿（的狀態）")],"Urinalysis: Pyuria, WBC > 50 per high-power field; nitrite positive.","尿液檢查：膿尿，每高倍視野白血球 &gt; 50 個；亞硝酸鹽陽性（常見於泌尿道感染）。"),
("Increased renal parenchymal echogenicity","ɪnˈkriːst ˈriːnəl pəˈrɛŋkɪməl ˌɛkoʊdʒəˈnɪsɪti","腎實質回音增強",[("ren/o","腎"),("parenchym","實質（器官做事的組織）"),("echo","回音"),("-gen","產生"),("-icity","性質")],"Renal ultrasound: Increased parenchymal echogenicity of both kidneys, suggestive of medical renal disease.","腎臟超音波：雙腎實質回音增強，提示內科性腎臟疾病（例如慢性腎臟病）。"),
]
review=[
("carcin/o","carcino","癌","carcinogen","致癌物"),
("-oma","oh muh","腫瘤","lipoma","脂肪瘤"),
("angi/o","angio","血管","angiography","血管攝影"),
("my/o","myo","肌肉","myalgia","肌肉痛"),
("lip/o","lipo","脂肪","liposuction","抽脂"),
("prostat/o","prostato","攝護腺","prostatectomy","攝護腺切除術"),
("hyper-","hyper","過多、過度","hypertension","高血壓"),
("-plasia","play zhuh","生長、形成","dysplasia","分化不良（細胞長得不正常）"),
("ur/o","uro","尿；泌尿道","urology","泌尿科"),
("py/o","pyo","膿","pyogenic","化膿性的"),
("-itis","eye tis","發炎","pyelonephritis","腎盂腎炎"),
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
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 下篇：腎細胞癌、腎血管肌肉脂肪瘤、攝護腺肥大、泌尿道感染、膀胱癌與膀胱過動症<br><span class="small">{SYS_EN} · {date} · Part 2</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">驗尿、膀胱和腎臟超音波報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz,*aud) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(aud[0] if aud else en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。腎臟與泌尿系統課程到此告一段落 🎉</p>'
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
