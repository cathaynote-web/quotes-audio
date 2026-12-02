# Brain & Nerves Part 1 — 2026-11-20
import asyncio,base64,os,html,shutil,edge_tts,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-11-20")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=7; SYS_KEY="brain-nerves"; SYS_EN="Brain & Nerves"; SYS_ZH="腦與神經"; ICON="🧠"
IMG=f"{out}/brain-diagram.png"
shutil.copy2("/tmp/brain/d2.png", IMG)
shutil.copy2("/tmp/brain/d.svg", f"{out}/brain-diagram.svg")
IMG_SVG=f"{out}/brain-diagram.svg"
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的腦部側面示意圖（臉朝左，供語言學習用，非實際比例）。點圖上的英文標籤就能聽發音。'
parts=[
("Frontal lobe","額葉"),
("Middle cerebral artery","中大腦動脈"),
("Temporal lobe","顳葉"),
("Parietal lobe","頂葉"),
("Occipital lobe","枕葉"),
("Cerebellum","小腦"),
("Brainstem","腦幹"),
("Spinal cord","脊髓"),
]
terms=[
("Cerebral infarction","ischemic stroke","səˈriːbrəl ɪnˈfɑːrkʃən","腦梗塞（缺血性腦中風）",[("cerebr/o","大腦"),("-al","…的"),("in-","在裡面"),("farct","塞住"),("-ion","狀態")],"腦血管被血栓堵住，那一區腦組織缺血壞死。是最常見的中風類型，約佔八成；常見後遺症有半側無力、說話不清。","MRI: Acute infarction in the left MCA territory on diffusion-weighted imaging.","磁振造影：擴散加權影像顯示左側中大腦動脈供應區急性梗塞。"),
("Intracerebral hemorrhage","ICH","ˌɪntrəsəˈriːbrəl ˈhɛmərɪdʒ","腦內出血（出血性腦中風）",[("intra-","在…之內"),("cerebr/o","大腦"),("hem/o","血"),("-rrhage","大量流出")],"腦內的小血管破裂出血，最常見原因是長期高血壓控制不好，好發在基底核、視丘一帶。","CT: Acute intracerebral hemorrhage in the right basal ganglia with perihematomal edema.","電腦斷層：右側基底核急性腦內出血，血腫周圍水腫。"),
("Transient ischemic attack","TIA","ˈtrænziənt ɪˈskiːmɪk əˈtæk","暫時性腦缺血發作（小中風）",[("transi","經過"),("-ent","…的"),("isch","阻擋"),("-emia","血液狀態"),("-ic","…的")],"腦部短暫缺血，出現類似中風的症狀，但通常幾分鐘到一小時內就完全恢復，影像上也沒有梗塞。它是中風的重要警訊。","History: TIA in 2023 with transient right-hand weakness, fully resolved.","病史：2023 年曾發生暫時性腦缺血，右手短暫無力，已完全恢復。"),
("Epilepsy","","ˈɛpɪˌlɛpsi","癲癇",[("epi-","在…之上"),("-lepsy","抓住、發作")],"腦神經細胞不正常放電，造成反覆的發作（抽搐、失神或意識改變）。多數靠規則服藥就能控制得很好。","Assessment: Epilepsy, seizure-free for 2 years on levetiracetam.","評估：癲癇，服用 levetiracetam 後已兩年無發作。"),
("Migraine","","ˈmaɪɡreɪn","偏頭痛",[("mi-（← hemi-）","一半"),("-graine（← cranium）","頭顱")],"反覆發作的搏動性頭痛，常在頭的一側，會伴隨噁心、怕光、怕吵；部分人發作前有視覺「預兆」（aura）。腦部影像通常正常。","Diagnosis: Migraine without aura; brain MRI unremarkable.","診斷：無預兆型偏頭痛；腦部磁振造影無特殊發現。"),
("Dementia","","dɪˈmɛnʃə","失智症",[("de-","離開、失去"),("ment","心智"),("-ia","狀態")],"記憶、判斷等認知功能持續退化，影響日常生活。最常見的是阿茲海默症，其次是血管性失智。病歷常用 CDR 分期（0.5 可疑、1 輕度、2 中度、3 重度）。","Impression: Mild dementia, MMSE 22/30, CDR 1.","印象：輕度失智症，簡易智能量表 22/30 分，臨床失智評估量表 1 分。"),
]
report=[
("Lacunar infarct","ləˈkjuːnər ˈɪnfɑːrkt","腔隙性梗塞",[("lacun","小洞、小池"),("-ar","…的"),("infarct","梗塞")],"MRI: An old lacunar infarct in the left basal ganglia.","磁振造影：左側基底核一處陳舊性腔隙性梗塞。"),
("White matter hyperintensity","waɪt ˈmætər ˌhaɪpərɪnˈtɛnsəti","白質高訊號（白質病變）",[("hyper-","過多"),("intens","強"),("-ity","性質")],"MRI: Scattered white matter hyperintensities, likely chronic small-vessel ischemic change.","磁振造影：散在的白質高訊號，可能為慢性小血管缺血變化。"),
("Midline shift","ˈmɪdlaɪn ʃɪft","中線偏移",[("mid-","中間"),("line","線"),("shift","移動")],"CT: Large hematoma with a 6-mm midline shift to the left.","電腦斷層：大型血腫，中線向左偏移 6 毫米。"),
]
review=[
("cerebr/o","sair uh bro","大腦","cerebrovascular","腦血管的"),
("intra-","intra","在…之內","intracranial","顱內的"),
("hem/o","hee mo","血","hematoma","血腫"),
("-rrhage","rij","大量流出","hemorrhage","出血"),
("isch-","isk","阻擋","ischemia","缺血"),
("epi-","eppy","在…之上","epidural","硬腦膜外的"),
("-lepsy","lepsy","發作","narcolepsy","猝睡症"),
("ment","ment","心智","mental","心智的、精神的"),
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
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 上篇：中風、癲癇、偏頭痛與失智<br><span class="small">{SYS_EN} · {date} · Part 1</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">腦部電腦斷層（CT）、磁振造影（MRI）報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。下篇預告：阿茲海默症、巴金森氏症、腦動脈瘤、腦膜瘤、腕隧道症候群與周邊神經病變。</p>'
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
pending='''PART 2 PLAN — Brain & Nerves (腦與神經) 下篇
================================
status: pending
organ / SYS_KEY: brain-nerves
SYS_EN: Brain & Nerves
SYS_ZH: 腦與神經
LESSON_NO: 7
ICON: 🧠
title: 第 7 課 · 腦與神經 下篇：阿茲海默症、巴金森氏症、腦動脈瘤、腦膜瘤、腕隧道症候群與周邊神經病變

This is PART 2 of 2. Part 1 was built on 2026-11-20
(/workspace/daily-english/medical/2026-11-20/medical-english-2026-11-20.html),
built by /workspace/daily-english/medical/build-2026-11-20.py (adapt it; part-2 style see build-2026-11-18-part2.py).

NEW DIAGRAM NEEDED: draw a fresh close-up relevant to part 2, e.g. two panels:
  (1) brain coronal/midsagittal close-up: hippocampus, substantia nigra, meninges (dura mater),
      circle of Willis / cerebral aneurysm site;
  (2) hand/wrist + peripheral nerve: median nerve, carpal tunnel (transverse carpal ligament), peripheral nerve.
  Part 1 diagram (lateral brain) for style reference: /workspace/daily-english/medical/2026-11-20/brain-diagram.svg
  Generator for style: /tmp/brain/gen.py (may be gone; copy saved as 2026-11-20/brain-diagram-gen.py)

Part 1 already taught — DO NOT REPEAT:
  Cerebral infarction, Intracerebral hemorrhage, Transient ischemic attack, Epilepsy, Migraine, Dementia
  Report words: Lacunar infarct, White matter hyperintensity, Midline shift

Part 2 diagnoses (these 6, in this order):
  1. Alzheimer's disease (AD)  阿茲海默症
  2. Parkinson's disease (PD)  巴金森氏症
  3. Cerebral aneurysm  腦動脈瘤
  4. Meningioma  腦膜瘤
  5. Carpal tunnel syndrome (CTS)  腕隧道症候群
  6. Peripheral neuropathy  周邊神經病變

Part 2 report words (these 3):
  1. Atrophy  萎縮
  2. Contrast enhancement  顯影增強
  3. Nerve conduction study (NCS / NCV)  神經傳導檢查

Output filename: medical-english-YYYY-MM-DD-part2.html in that day's folder.
After part 2 is built, clear this pending-part2.txt. The organ after this is bones, joints and muscles.
'''
open(f"{ROOT}/pending-part2.txt","w").write(pending)
print("pending-part2.txt written")
