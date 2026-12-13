# Eye Part 2 — 2026-12-08
import asyncio,base64,os,html,shutil,edge_tts,sys,json,subprocess
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/workspace/daily-english/medical")
from diagram_svg import DIAGRAM_SVG_CSS, render_diagram_html
date=os.environ.get("LESSON_DATE","2026-12-08")
ROOT="/workspace/daily-english/medical";out=f"{ROOT}/{date}";os.makedirs(out,exist_ok=True)
LESSON_NO=11; SYS_KEY="eye"; SYS_EN="Eye"; SYS_ZH="眼睛"; ICON="👁️"
subprocess.run([sys.executable,f"{ROOT}/2026-12-08/eye-part2-fundus-gen.py"],check=True)
IMG_SVG=f"{ROOT}/2026-12-08/eye-part2-fundus.svg"
IMG=None
SVG_LABELS=None
IMG_CREDIT='圖片：本課繪製的右眼眼底放大特寫（就像眼科的眼底照：右邊是視神經盤與中央的視杯，左邊是黃斑部與中央小凹，上下弧形的是視網膜動脈與靜脈；非實際比例，供語言學習用）。點圖上的英文標籤就能聽發音 🔊。'
parts=[
("Optic disc","視神經盤"),
("Optic cup","視杯"),
("Neuroretinal rim","神經視網膜邊緣"),
("Fovea","中央小凹"),
("Retinal artery","視網膜動脈"),
("Retinal vein","視網膜靜脈"),
("Arteriovenous crossing","動靜脈交叉"),
("Peripheral retina","周邊視網膜"),
]
terms=[
("Dry eye disease","DED","draɪ aɪ dɪˈziːz","乾眼症",[("dry","乾"),("eye","眼"),("dis-","不"),("ease","舒適、自在")],"淚液分泌不夠或蒸發太快，眼睛乾澀、有異物感、怕光、容易累。長時間看螢幕、戴隱形眼鏡、更年期、乾燥症（Sjögren 症候群）都常見，多用人工淚液改善。","Assessment: Dry eye disease OU; Schirmer test 4 mm/5 min. Artificial tears prescribed.","評估：雙眼乾眼症；淚液分泌試驗 5 分鐘 4 毫米。開立人工淚液。"),
("Pterygium","","təˈrɪdʒiəm","翼狀胬肉",[("pteryg/o","翅膀"),("-ium","構造、組織")],"眼白上的結膜組織增生，像一片三角形的翅膀慢慢長進黑眼珠（角膜），多在靠鼻子那側；和長期紫外線、風沙有關。長到瞳孔附近會影響視力，可以手術切除，但有機會復發。注意：字首的 p 不發音。","Diagnosis: Nasal pterygium, right eye; s/p excision with conjunctival autograft.","診斷：右眼鼻側翼狀胬肉；已接受切除及自體結膜移植。"),
("Retinal vein occlusion","RVO","ˈrɛtɪnəl veɪn əˈkluːʒən","視網膜靜脈阻塞",[("retin/o","視網膜"),("-al","…的"),("oc-","對著、阻擋"),("clus","關閉"),("-ion","狀態")],"視網膜的靜脈被血栓堵住，血流不出去，造成出血和黃斑部水腫、視力變差。分支型（BRVO）常發生在動靜脈交叉處，中央型（CRVO）堵在視神經盤附近。高血壓、糖尿病、高血脂是主要危險因子，常用眼內注射抗 VEGF 藥物治療。","Impression: Branch retinal vein occlusion (BRVO), left eye, with macular edema.","印象：左眼分支視網膜靜脈阻塞，合併黃斑部水腫。"),
("Uveitis","","ˌjuːviˈaɪtɪs","葡萄膜炎",[("uve/o","葡萄膜（像葡萄皮的眼球中層）"),("-itis","發炎")],"眼球中間那層「葡萄膜」（虹膜、睫狀體、脈絡膜）發炎，常見眼紅、痛、怕光、視力模糊。前葡萄膜炎最常見，和僵直性脊椎炎（HLA-B27）等自體免疫疾病有關，用類固醇眼藥治療，容易復發。","Diagnosis: Acute anterior uveitis, right eye; HLA-B27 positive.","診斷：右眼急性前葡萄膜炎；HLA-B27 陽性。"),
("Amblyopia","","ˌæmbliˈoʊpiə","弱視",[("ambly/o","遲鈍、模糊"),("-opia","視力的狀況")],"小時候視覺發育期，一眼（或雙眼）一直看不清楚（例如斜視、兩眼度數差很多），大腦沒學會用這隻眼睛看，所以就算戴上眼鏡，矯正後視力還是不好。越早治療（配鏡、遮蓋好眼）效果越好，最好在學齡前後就開始。","Assessment: Anisometropic amblyopia, left eye; BCVA 0.4. Patching therapy started.","評估：左眼不等視性弱視；最佳矯正視力 0.4。開始遮眼治療。"),
("Posterior vitreous detachment","PVD","pɑːˈstɪriər ˈvɪtriəs dɪˈtætʃmənt","後玻璃體剝離（飛蚊症常見原因）",[("poster/o","後面"),("-ior","較…的"),("vitre/o","玻璃"),("-ous","…的"),("de-","分開"),("tach","附著"),("-ment","狀態")],"年紀漸長，眼球裡果凍狀的玻璃體變稀、從視網膜表面分開，會突然覺得飛蚊變多或看到閃光。大多是良性老化，高度近視的人會比較早發生；但需要散瞳檢查，排除拉出視網膜裂孔。","Fundus: Posterior vitreous detachment OD; no retinal tear or detachment.","眼底：右眼後玻璃體剝離；無視網膜裂孔或剝離。"),
]
report=[
("Best-corrected visual acuity (BCVA)","bɛst kəˈrɛktɪd ˈvɪʒuəl əˈkjuːəti","最佳矯正視力",[("cor-","完全"),("rect","直、正"),("vis/u","看"),("-al","…的"),("acu","尖銳、清楚"),("-ity","程度")],"BCVA: 1.0 OD, 0.6 OS (decimal).","最佳矯正視力：右眼 1.0，左眼 0.6（小數視力）。"),
("Optical coherence tomography (OCT)","ˈɑːptɪkəl koʊˈhɪrəns toʊˈmɑːɡrəfi","光學同調斷層掃描",[("opt/o","視覺、光"),("co-","一起"),("her","黏著"),("-ence","性質"),("tom/o","切面"),("-graphy","記錄、攝影")],"OCT: Cystoid macular edema, left eye; central macular thickness 420 μm.","光學同調斷層掃描：左眼囊狀黃斑部水腫；黃斑部中心厚度 420 微米。"),
("Drusen","ˈdruːzən","隱結（玻璃膜疣）",[("Druse","晶洞、小結石（德文）"),("-n","複數")],"Fundus: Multiple soft drusen at the macula OU, consistent with early dry AMD.","眼底：雙眼黃斑部多顆軟性隱結，符合早期乾性老年性黃斑部病變。"),
]
review=[
("pteryg/o","terigo","翅膀","pterygoid process","（顱骨）翼突"),
("uve/o","uveo","葡萄膜","uveal melanoma","葡萄膜黑色素瘤"),
("ambly/o","amblyo","遲鈍、模糊","amblyopic eye","弱視眼"),
("-opia","opia","視力的狀況","hyperopia","遠視"),
("poster/o","postero","後面","posterior wall","後壁"),
("vitre/o","vitreo","玻璃體","vitrectomy","玻璃體切除術"),
("clus","clus","關閉","occlusion","阻塞"),
("tom/o","tomo","切面","computed tomography","電腦斷層"),
("-graphy","graphy","記錄、攝影","angiography","血管攝影"),
("acu","acu","尖銳","acute","急性的"),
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
H+=f'<h1>🩺 醫學英文 第 {LESSON_NO} 課 · {SYS_ZH} 下篇（part2）：乾眼症、翼狀胬肉、視網膜靜脈阻塞、葡萄膜炎、弱視與後玻璃體剝離<br><span class="small">{SYS_EN} · {date} · Part 2</span></h1>'
H+=f'<h2>{ICON} 構造圖</h2><div class="card">{render_diagram_html(img=IMG, img64=img64, svg=IMG_SVG, parts=parts, labels=SVG_LABELS, alt=SYS_EN)}<div class="small">{IMG_CREDIT}</div><div class="grid" style="margin-top:8px">'
for i,(en,zh) in enumerate(parts,1): H+=f'<div class="lab">{btn(en,f"p{i}")}<span><b>{en}</b>　{zh}</span></div>'
H+='</div></div><h2>📋 常見病名</h2>'
def parts_html(ps): return '<div class="parts">'+" + ".join(f"<span><b>{a}</b> {b}</span>" for a,b in ps)+'</div>'
for i,(en,ab,ipa,zh,ps,ex,s,sz) in enumerate(terms,1):
  abt=f"（{ab}）" if ab else ""
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(en,f"t{i}")}<div><span class="t">{i}. {en}</span> {abt}<br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div style="margin-top:6px">💡 {ex}</div><div class="ex">{btn(s,f"s{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>📝 報告常見字</h2><p class="small">眼科病歷、視力檢查與 OCT／眼底檢查報告裡常看到的字。</p>'
for i,(en,ipa,zh,ps,s,sz,*aud) in enumerate(report,1):
  H+=f'<div class="card"><div style="display:flex;align-items:center">{btn(aud[0] if aud else en.split(" (")[0],f"w{i}")}<div><span class="t">{en}</span><br><span class="ipa">/{ipa}/</span>　<span class="zh">{zh}</span></div></div>'
  H+=parts_html(ps)+f'<div class="ex">{btn(s,f"ws{i}")}<div>{html.escape(s)}<br><span class="small">{sz}</span></div></div></div>'
H+='<h2>🧩 字根字首字尾複習</h2><div class="box"><table>'
for i,(p,sp,m,ex,exz) in enumerate(review,1):
  exc=f'<div style="display:flex;align-items:center">{btn(ex,f"rx{i}")}<span>{ex}<br><span class="small">{exz}</span></span></div>' if ex else ""
  H+=f'<tr><td><div style="display:flex;align-items:center">{btn(sp,f"r{i}")}<b>{p}</b></div></td><td>{m}</td><td>{exc}</td></tr>'
H+='</table></div><p class="small">內容僅供語言學習，不是醫療建議。眼睛課程到此告一段落 🎉 下一課：耳鼻喉。</p>'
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
