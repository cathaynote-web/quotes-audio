# Brain & Nerves Part 2 — 2026-11-22
import asyncio,base64,os,html,shutil,edge_tts,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-11-22")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
# ===== DATA =====
LESSON_NO=7; SYS_KEY="brain-nerves"; SYS_EN="Brain & Nerves"; SYS_ZH="腦與神經"; ICON="🧠"
IMG=None
shutil.copy2("/tmp/brain2/d.svg", f"{out}/brain-nerves-closeup.svg")
shutil.copy2("/tmp/brain2/gen.py", f"{out}/brain-nerves-closeup-gen.py")
IMG_SVG=f"{out}/brain-nerves-closeup.svg"
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的腦部正中切面、腦底動脈環與手腕正中神經局部放大示意圖（供語言學習用，非實際比例）。點圖上的標籤就能聽發音 🔊。'
parts=[
("Dura mater","硬腦膜（腦膜最外層）"),
("Hippocampus","海馬迴（記憶）"),
("Substantia nigra","黑質（多巴胺）"),
("Circle of Willis","威利氏環（腦底動脈環）"),
("Peripheral nerves","周邊神經（手指分支）"),
("Transverse carpal ligament","腕橫韌帶（隧道的屋頂）"),
("Median nerve","正中神經"),
("Carpal bones","腕骨（隧道的地板）"),
]
terms=[
("Alzheimer's disease","AD","ˈɑːltshaɪmərz dɪˈziːz","阿茲海默症",[("Alzheimer","阿茲海默醫師（人名）"),("dis-","不、失去"),("ease","舒適")],"最常見的失智症原因。腦中類澱粉蛋白斑塊和 tau 蛋白纏結堆積，記憶中樞「海馬迴」通常最早受影響，近期記憶先退化。MRI 常見海馬迴／內側顳葉萎縮。","MRI: Bilateral hippocampal atrophy; findings consistent with Alzheimer's disease. MMSE 21/30.","MRI：雙側海馬迴萎縮；符合阿茲海默症。簡易智能量表 21/30 分。"),
("Parkinson's disease","PD","ˈpɑːrkɪnsənz dɪˈziːz","巴金森氏症",[("Parkinson","巴金森醫師（人名）"),("dis-","不、失去"),("ease","舒適")],"中腦「黑質」製造多巴胺的神經細胞退化，出現靜止時手抖、動作變慢、肌肉僵硬、步態不穩。主要靠臨床診斷，常用左旋多巴（levodopa）治療。","Diagnosis: Parkinson's disease with right-hand resting tremor, on levodopa.","診斷：巴金森氏症，右手靜止型顫抖，使用左旋多巴治療中。"),
("Cerebral aneurysm","","səˈriːbrəl ˈænjəˌrɪzəm","腦動脈瘤",[("cerebr/o","大腦"),("-al","…的"),("aneurysm","動脈瘤（希臘文：擴張）")],"腦動脈壁局部變薄、向外鼓出像小氣球，常長在威利氏環的分岔處（例如前交通動脈）。未破裂的大多沒症狀；一旦破裂會造成蜘蛛網膜下腔出血，非常危險。","CTA: A 4-mm saccular aneurysm at the anterior communicating artery; no subarachnoid hemorrhage.","電腦斷層血管攝影：前交通動脈 4 毫米囊狀動脈瘤；無蜘蛛網膜下腔出血。"),
("Meningioma","","məˌnɪndʒiˈoʊmə","腦膜瘤",[("mening/o","腦膜"),("-oma","腫瘤")],"從腦膜長出來的腫瘤，大多是良性（WHO 第 1 級）、長得很慢，常在影像檢查時意外發現。MRI 打顯影劑通常均勻增強，常見「硬腦膜尾徵」（dural tail）。","MRI: A 2.1-cm extra-axial mass along the left frontal convexity with homogeneous enhancement and a dural tail, suggestive of meningioma.","MRI：左額葉凸面 2.1 公分腦實質外腫塊，均勻顯影增強並有硬腦膜尾徵，疑似腦膜瘤。"),
("Carpal tunnel syndrome","CTS","ˈkɑːrpəl ˈtʌnəl ˈsɪndroʊm","腕隧道症候群",[("carp/o","腕"),("-al","…的"),("tunnel","隧道"),("syn-","一起"),("-drome","跑（症狀一起出現）")],"正中神經在手腕的腕隧道裡被壓迫，大拇指、食指、中指（和無名指靠拇指那半邊）麻木刺痛，晚上常更明顯。神經傳導檢查可以確認；嚴重時開刀切開腕橫韌帶減壓。","NCS: Prolonged right median distal motor latency, consistent with moderate carpal tunnel syndrome.","神經傳導檢查：右側正中神經遠端運動潛時延長，符合中度腕隧道症候群。"),
("Peripheral neuropathy","","pəˈrɪfərəl nʊˈrɑːpəθi","周邊神經病變",[("peri-","周圍"),("-al","…的"),("neur/o","神經"),("-pathy","病變")],"腦和脊髓以外的神經受損，典型是從腳趾開始、像穿襪子戴手套範圍的麻木刺痛。最常見的原因是糖尿病，其他還有酒精、維生素 B12 缺乏、化療藥物等。","Assessment: Diabetic peripheral neuropathy with decreased sensation in both feet in a stocking distribution.","評估：糖尿病周邊神經病變，雙腳呈襪套狀分布感覺減退。"),
]
report=[
("Atrophy","ˈætrəfi","萎縮",[("a-","沒有"),("troph/o","營養、生長"),("-y","狀態")],"Brain MRI: Mild diffuse cerebral atrophy, appropriate for age.","腦部 MRI：輕度瀰漫性大腦萎縮，與年齡相符。"),
("Contrast enhancement","ˈkɑːntræst ɪnˈhænsmənt","顯影增強",[("contrast","對比（顯影劑）"),("en-","使"),("hance","提高"),("-ment","名詞")],"Post-contrast images show homogeneous enhancement of the lesion.","打顯影劑後的影像顯示病灶均勻增強。"),
("Nerve conduction study (NCS / NCV)","nɜːrv kənˈdʌkʃən ˈstʌdi","神經傳導檢查",[("con-","一起"),("duct","引導"),("-ion","名詞")],"Nerve conduction study: Reduced sural sensory amplitudes bilaterally, suggestive of axonal polyneuropathy.","神經傳導檢查：雙側腓腸神經感覺波幅下降，暗示軸突型多發性神經病變。"),
]
review=[
("mening/o","meningo","腦膜","meningitis","腦膜炎"),
("cerebr/o","cerebro","大腦","cerebrovascular","腦血管的"),
("neur/o","neuro","神經","neurology","神經科"),
("-pathy","pathy","病變","nephropathy","腎病變"),
("a-","ah","沒有、無","aphasia","失語症"),
("troph/o","tropho","營養、生長","hypertrophy","肥大"),
("carp/o","carpo","腕","metacarpal","掌骨的"),
("peri-","perry","周圍","pericardium","心包膜"),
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
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 下篇：阿茲海默症、巴金森氏症、腦動脈瘤、腦膜瘤、腕隧道症候群與周邊神經病變<br><span class="small">{SYS_EN} · {date} · Part 2</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">病歷、影像（CT／MRI）與神經檢查報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。腦與神經課程到此告一段落；下一課預告：骨骼、關節與肌肉（Bones, Joints & Muscles）。</p>'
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
