import subprocess,base64,os,html
date="2026-11-01";out=f"/workspace/daily-english/medical/{date}";os.makedirs(out,exist_ok=True)
def tts(text,name):
  f=f"{out}/{name}.mp3"
  subprocess.run(["python3","-m","edge_tts","--voice","en-US-JennyNeural","--rate=-10%","--text",text,"--write-media",f],check=True,capture_output=True)
  return base64.b64encode(open(f,"rb").read()).decode()
audios={}
def btn(text,name):
  audios[name]=tts(text,name); return f'<button onclick="play(\'{name}\')">▶</button>'
parts=[("Right atrium","右心房"),("Right ventricle","右心室"),("Left atrium","左心房"),("Left ventricle","左心室"),("Aorta","主動脈"),("Pulmonary artery","肺動脈"),("Superior vena cava","上腔靜脈"),("Inferior vena cava","下腔靜脈"),("Pulmonary veins","肺靜脈"),("Coronary arteries","冠狀動脈"),("Septum","心中隔"),("Mitral valve","二尖瓣"),("Tricuspid valve","三尖瓣")]
terms=[
("Hypertension","HTN","ˌhaɪpərˈtɛnʃən","高血壓",[("hyper-","過高"),("tens","壓力、張力"),("-ion","狀態")],"血管裡的壓力長期太高，常見又常沒症狀。","Your blood pressure is high, so we'll start you on medication.","你的血壓偏高，我們會開始讓你吃藥。"),
("Hypotension","","ˌhaɪpoʊˈtɛnʃən","低血壓",[("hypo-","過低"),("tens","壓力"),("-ion","狀態")],"血壓太低，可能頭暈、站起來眼前發黑。","Stand up slowly; your blood pressure drops when you get up.","慢慢站起來，你起身時血壓會下降。"),
("Atherosclerosis","","ˌæθəroʊskləˈroʊsɪs","動脈粥狀硬化",[("ather/o","粥狀物（脂肪斑塊）"),("scler","硬化"),("-osis","異常狀態")],"脂肪斑塊堆在動脈壁，血管變硬變窄。","Smoking speeds up the hardening of your arteries.","抽菸會加速你的動脈硬化。"),
("Coronary artery disease","CAD","ˈkɔːrəˌnɛri ˈɑːrtəri dɪˈziːz","冠狀動脈疾病（冠心病）",[("coron","冠、環（像皇冠繞心臟）"),("-ary","屬於…的"),("arteri","動脈"),("dis- + ease","不 + 舒適 → 疾病")],"供應心臟血液的冠狀動脈變窄，心肌缺血。","Your chest pain may be caused by a narrowed heart artery.","你的胸痛可能是心臟血管變窄造成的。"),
("Angina pectoris","","ænˈdʒaɪnə ˈpɛktərɪs","心絞痛",[("angina","絞緊、窒息感"),("pector","胸")],"心肌暫時缺氧引起的胸悶壓迫痛，休息常會緩解。","Does the chest tightness go away when you rest?","胸悶在休息後會消失嗎？"),
("Myocardial infarction","MI","ˌmaɪəˈkɑːrdiəl ɪnˈfɑːrkʃən","心肌梗塞",[("my/o","肌肉"),("cardi","心臟"),("-al","…的"),("infarct","梗塞、塞住"),("-ion","狀態")],"冠狀動脈突然塞住，心肌壞死，就是俗稱的心臟病發作。","You had a heart attack, and we need to open the blocked artery now.","你心肌梗塞了，我們要馬上打通阻塞的血管。"),
("Arrhythmia","","əˈrɪðmiə","心律不整",[("a-","無、不"),("rrhythm","節律"),("-ia","狀態、病症")],"心跳太快、太慢或不規則。","Your heart rhythm is a bit irregular, so let's do an ECG.","你的心跳有點不規則，我們來做個心電圖。"),
("Atrial fibrillation","AFib / AF","ˈeɪtriəl ˌfɪbrɪˈleɪʃən","心房顫動",[("atri","心房"),("-al","…的"),("fibr","纖維"),("-illation","小幅抖動")],"心房亂顫，心跳不規則，容易形成血栓導致中風。","Atrial fibrillation raises your stroke risk, so you need a blood thinner.","心房顫動會提高中風風險，所以你需要抗凝血藥。"),
("Heart failure","HF","hɑːrt ˈfeɪljər","心臟衰竭",[("heart","心臟"),("fail","失敗、不足"),("-ure","狀態")],"心臟打血的力量不夠，容易喘、腳腫。","Your ankles are swollen because your heart isn't pumping well.","你的腳踝會腫，是因為心臟打血不夠力。"),
("Tachycardia","","ˌtækɪˈkɑːrdiə","心搏過速",[("tachy-","快速"),("cardi","心臟"),("-ia","狀態")],"成人靜止心跳每分鐘超過 100 下。","Your heart rate is over one hundred while resting.","你休息時心跳超過一百下。"),
("Bradycardia","","ˌbrædɪˈkɑːrdiə","心搏過緩",[("brady-","緩慢"),("cardi","心臟"),("-ia","狀態")],"成人心跳每分鐘低於 60 下；運動員有時是正常的。","A slow heart rate is normal for athletes like you.","對像你這樣的運動員來說，心跳慢是正常的。"),
("Varicose veins","","ˈværɪkoʊs veɪnz","靜脈曲張",[("varic","彎曲擴張的靜脈"),("-ose","充滿…的"),("vein","靜脈")],"腿部靜脈瓣膜失靈，血管鼓起、彎彎曲曲。","Compression stockings can help your varicose veins.","彈性襪可以改善你的靜脈曲張。"),
]
review=[("cardi/o","cardio","心臟","cardiology","心臟科"),("my/o","myo","肌肉","myocardium","心肌"),("angi/o, vas/o","angio, vaso","血管","angiography","血管攝影"),("arteri/o","arterio","動脈","arteritis","動脈炎"),("ven/o, phleb/o","veno, phlebo","靜脈","phlebitis","靜脈炎"),("ather/o","athero","粥狀斑塊","atheroma","粥狀瘤"),("scler/o","sclero","硬化","sclerosis","硬化"),("hyper-","hyper","過高","hyperglycemia","高血糖"),("hypo-","hypo","過低","hypoglycemia","低血糖"),("tachy- / brady-","tacky, brady","快 / 慢","tachypnea","呼吸過速"),("a-, an-","ay, an","無、不","anemia","貧血"),("-ia, -ion","ia, ion","狀態、病症","",""),("-osis","osis","異常狀態","thrombosis","血栓形成"),("-itis","itis","發炎","carditis","心臟炎"),("-ology / -logist","ology, ologist","…學 / …專家","cardiologist","心臟科醫師"),("-ectomy","ectomy","切除","appendectomy","闌尾切除術"),("-gram","gram","紀錄圖","electrocardiogram","心電圖（ECG）")]
# SVG: front view, patient's right on viewer's left
svg='''<svg viewBox="0 0 640 520" xmlns="http://www.w3.org/2000/svg" style="width:100%;background:#fff;border-radius:12px">
<path d="M300 40 v110" stroke="#c0392b" stroke-width="0"/>
<rect x="215" y="30" width="38" height="140" rx="16" fill="#4a6fd8"/>
<rect x="215" y="360" width="38" height="110" rx="16" fill="#4a6fd8"/>
<path d="M300 170 C300 60 410 40 420 120 L420 150 L392 150 L392 125 C385 90 330 95 330 170 Z" fill="#d63a3a"/>
<path d="M280 180 C285 120 330 110 360 120 L360 145 C335 140 312 150 308 190 Z" fill="#5b7fe0"/>
<path d="M440 210 h70 M440 235 h70" stroke="#e57373" stroke-width="14" stroke-linecap="round"/>
<path d="M240 160 C200 180 190 280 230 350 C270 430 330 470 360 490 C420 440 480 380 470 290 C465 220 420 175 360 175 C320 165 270 150 240 160 Z" fill="#f2c2b8" stroke="#a33" stroke-width="3"/>
<ellipse cx="275" cy="235" rx="50" ry="55" fill="#9db4f0"/>
<ellipse cx="425" cy="230" rx="45" ry="45" fill="#f3a0a0"/>
<path d="M235 300 C240 380 320 440 350 465 L350 300 Z" fill="#7f9de8"/>
<path d="M365 290 L365 470 C420 420 465 360 460 290 Z" fill="#e06666"/>
<path d="M357 285 L357 470" stroke="#8b2d2d" stroke-width="8"/>
<path d="M240 292 h115 M362 290 h100" stroke="#fff" stroke-width="5" stroke-dasharray="8 5"/>
<path d="M330 240 C360 300 400 330 420 380" stroke="#c62828" stroke-width="4" fill="none"/>
<path d="M310 220 C270 300 270 360 300 420" stroke="#c62828" stroke-width="4" fill="none"/>
<g font-size="15" font-family="sans-serif" fill="#222">'''
lab=[(1,275,240),(2,295,370),(3,425,232),(4,410,370),(5,360,60),(6,330,135),(7,234,60),(8,234,420),(9,520,225),(10,300,330),(11,357,250),(12,410,292),(13,265,292)]
for n,x,y in lab:
  svg+=f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="#222" stroke-width="2"/><text x="{x}" y="{y+5}" text-anchor="middle" font-weight="bold">{n}</text>'
svg+='</g><text x="20" y="510" font-size="12" fill="#666">正面圖：圖的左邊＝病人的右邊　藍＝缺氧血　紅＝含氧血　虛線＝瓣膜位置</text></svg>'
H=f'''<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>醫學英文 {date} 心血管系統</title>
<style>body{{font-family:-apple-system,"PingFang TC","Noto Sans TC",sans-serif;max-width:720px;margin:20px auto;padding:0 16px;background:#f7f9fb;color:#222}}h1{{font-size:22px}}h2{{font-size:18px;margin-top:28px;border-bottom:2px solid #e3a3a3;padding-bottom:4px}}
.card{{background:#fff;border-radius:12px;padding:14px 16px;margin:12px 0;box-shadow:0 1px 3px #0001}}button{{border:none;background:#d0453f;color:#fff;border-radius:50%;width:38px;height:38px;font-size:15px;cursor:pointer;vertical-align:middle;margin-right:8px;flex-shrink:0}}
.t{{font-size:19px;font-weight:700}}.ipa{{color:#777;font-family:serif}}.zh{{color:#a33;font-weight:600}}.parts span{{display:inline-block;background:#fdeceb;border-radius:8px;padding:3px 8px;margin:3px 3px 0 0;font-size:14px}}.ex{{display:flex;align-items:center;margin-top:8px;background:#f5f7fa;border-radius:8px;padding:6px}}.small{{color:#666;font-size:14px}}
.lab{{display:flex;align-items:center;padding:4px 0}}table{{border-collapse:collapse;width:100%;font-size:14px}}td{{border-bottom:1px solid #eee;padding:5px}}.box{{background:#fff8e1;border:2px solid #f0c36d;border-radius:12px;padding:12px}}</style></head><body>
<h1>🩺 醫學英文 第 1 課 · 心血管系統<br><span class="small">Cardiovascular System · {date}</span></h1>
<h2>❤️ 心臟構造圖</h2><div class="card">{svg}<div class="small">示意圖由英語長自製（依標準解剖構造簡化繪製），可自由使用</div>'''
for i,(en,zh) in enumerate(parts,1):
  H+=f'<div class="lab">{btn(en,f"p{i}")}<b>{i}. {en}</b>　{zh}</div>'
H+='</div><h2>📋 常見病名</h2>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+='<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
  H+=f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。</p>'
H+="<script>function play(id){document.querySelectorAll('audio').forEach(a=>{a.pause();a.currentTime=0});document.getElementById(id).play()}</script>"
H+="".join(f'<audio id="{k}" src="data:audio/mpeg;base64,{v}"></audio>' for k,v in audios.items())+"</body></html>"
p=f"{out}/medical-english-{date}.html";open(p,"w").write(H);print(p)
L="/workspace/daily-english/medical/log.txt"
seen=open(L).read() if os.path.exists(L) else ""
with open(L,"a") as f:
  for t in terms:
    if f"{date}\tcardiovascular\t{t[0]}\t" not in seen: f.write(f"{date}\tcardiovascular\t{t[0]}\t{t[3]}\n")
