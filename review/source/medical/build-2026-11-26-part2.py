# Bones, Joints & Muscles Part 2 — 2026-11-26
import asyncio,base64,os,html,shutil,edge_tts,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-11-26")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=8; SYS_KEY="bones-joints-muscles"; SYS_EN="Bones, Joints & Muscles"; SYS_ZH="骨骼、關節與肌肉"; ICON="🦴"
IMG=None
subprocess.run([sys.executable,f"{ROOT}/2026-11-26/bones-part2-closeup-gen.py"],check=True)
IMG_SVG=f"{ROOT}/2026-11-26/bones-part2-closeup.svg"
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的肩關節、膝關節與骨盆／髖關節局部放大示意圖（供語言學習用，非實際比例）。點圖上的標籤就能聽發音 🔊。'
parts=[
("Acromion","肩峰（肩膀最高點的骨頭屋簷）"),
("Supraspinatus tendon","棘上肌腱（旋轉肌袖最常撕裂處）"),
("Humeral head","肱骨頭"),
("Anterior cruciate ligament","前十字韌帶（ACL）"),
("Medial meniscus","內側半月板"),
("Sacroiliac joint","薦髂關節（SI joint）"),
("Acetabulum","髖臼（髖關節的碗）"),
("Femoral head","股骨頭（髖關節的球）"),
]
terms=[
("Spondylolisthesis","","ˌspɑːndɪloʊlɪsˈθiːsɪs","脊椎滑脫",[("spondyl/o","脊椎骨"),("-listhesis","滑動、滑脫")],"上面一節脊椎相對下面一節往前滑出去，最常見在 L4-5 和 L5-S1。可能是退化造成，或因椎弓峽部斷裂（spondylolysis）。用 Meyerding 分級：I–IV 級（每級滑出約 25%），V 級是完全滑落。","Impression: Grade I degenerative spondylolisthesis of L4 on L5.","印象：第 4 腰椎相對第 5 腰椎第 1 級退化性脊椎滑脫。"),
("Ankylosing spondylitis","AS","ˌæŋkɪˈloʊsɪŋ ˌspɑːndɪˈlaɪtɪs","僵直性脊椎炎",[("ankyl/o","僵硬、黏合"),("-osing","使變成…的"),("spondyl/o","脊椎骨"),("-itis","發炎")],"慢性發炎性關節炎，通常從薦髂關節發炎（sacroiliitis）開始，再往上影響脊椎；年輕男性較常見，和 HLA-B27 基因有關。典型是下背痛、早上僵硬，活動後反而改善；嚴重時脊椎黏成「竹節狀」（bamboo spine）。","Assessment: Ankylosing spondylitis, HLA-B27 positive, with bilateral sacroiliitis on MRI.","評估：僵直性脊椎炎，HLA-B27 陽性，MRI 顯示雙側薦髂關節炎。"),
("Rotator cuff tear","","ˈroʊteɪtər kʌf ter","旋轉肌袖撕裂",[("rot","轉"),("-ator","做…的東西"),("cuff","袖口"),("tear","撕裂")],"旋轉肌袖是包住肱骨頭的四條肌腱（棘上肌、棘下肌、小圓肌、肩胛下肌），最常撕裂的是棘上肌腱。多和年紀退化、在肩峰下反覆摩擦有關；舉手過肩會痛、沒力。報告會分部分撕裂和全層撕裂。","MRI: Full-thickness tear of the supraspinatus tendon with 1.2-cm retraction.","MRI：棘上肌腱全層撕裂，肌腱回縮 1.2 公分。"),
("Meniscal tear","","məˈnɪskəl ter","半月板撕裂",[("menisc/o","新月形（半月板）"),("-al","…的"),("tear","撕裂")],"半月板是膝關節裡 C 形的軟骨墊，負責避震和穩定。年輕人多是扭轉的運動傷害，年長者多是退化性撕裂；內側半月板比外側常見。症狀有疼痛、腫脹、膝蓋卡住。","MRI: Oblique tear of the posterior horn of the medial meniscus.","MRI：內側半月板後角斜向撕裂。"),
("Avascular necrosis of the femoral head","AVN","eɪˈvæskjələr nəˈkroʊsɪs əv ðə ˈfɛmərəl hɛd","股骨頭缺血性壞死",[("a-","沒有"),("vascul/o","血管"),("-ar","…的"),("necr/o","死亡"),("-osis","病態"),("femor/o","股骨"),("-al","…的")],"股骨頭的血液供應中斷，骨頭缺血壞死，最後可能塌陷變形。常見危險因子是長期或高劑量類固醇和酗酒，也可能發生在股骨頸骨折後。早期 X 光可能正常，MRI 最敏感；用 Ficat 或 ARCO 分期。","MRI: Avascular necrosis of the left femoral head, ARCO stage II, without collapse.","MRI：左側股骨頭缺血性壞死，ARCO 第 2 期，尚未塌陷。"),
("Scoliosis","","ˌskoʊliˈoʊsɪs","脊椎側彎",[("scoli/o","彎曲"),("-osis","病態")],"從正面看，脊椎往側邊彎成 C 形或 S 形，常合併椎骨旋轉。X 光量 Cobb 角，超過 10 度才算脊椎側彎。最常見的是原因不明的青少年特發性脊椎側彎，常在學校篩檢時發現。","X-ray: Right thoracic scoliosis with a Cobb angle of 18 degrees.","X 光：胸椎向右側彎，Cobb 角 18 度。"),
]
report=[
("Joint effusion","dʒɔɪnt ɪˈfjuːʒən","關節積液",[("joint","關節"),("ef-（ex-）","向外"),("fus","倒、流"),("-ion","名詞")],"Knee MRI: Moderate joint effusion; no fracture.","膝部 MRI：中度關節積液；無骨折。"),
("Bone marrow edema","boʊn ˈmæroʊ ɪˈdiːmə","骨髓水腫",[("bone","骨"),("marrow","骨髓"),("edema","水腫（希臘文：腫脹）")],"MRI: Bone marrow edema in the medial femoral condyle, suggestive of a bone bruise.","MRI：股骨內髁骨髓水腫，疑似骨挫傷。"),
("Degenerative change","dɪˈdʒɛnərətɪv tʃeɪndʒ","退化性變化",[("de-","向下、離開"),("gener","產生、種類"),("-ative","…的"),("change","變化")],"X-ray: Mild degenerative change of the lumbar spine.","X 光：腰椎輕度退化性變化。"),
]
review=[
("spondyl/o","spondylo","脊椎骨","spondylosis","脊椎退化（脊椎病）"),
("-listhesis","listhesis","滑脫","retrolisthesis","脊椎往後滑脫"),
("ankyl/o","ankylo","僵硬、黏合","ankylosis","關節黏連僵直"),
("menisc/o","menisco","新月形（半月板）","meniscectomy","半月板切除術"),
("vascul/o","vasculo","血管","vasculitis","血管炎"),
("necr/o","necro","死亡","necrotic","壞死的"),
("femor/o","femoro","股骨","femoral artery","股動脈"),
("scoli/o","scolio","彎曲","kyphoscoliosis","脊椎後側彎"),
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
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 下篇：脊椎滑脫、僵直性脊椎炎、旋轉肌袖撕裂、半月板撕裂、股骨頭壞死與脊椎側彎<br><span class="small">{SYS_EN} · {date} · Part 2</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">骨科 X 光和磁振造影（MRI）報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。骨骼、關節與肌肉課程到此告一段落；下一課預告：腎臟與泌尿系統（Kidneys & Urinary System）。</p>'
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
