#!/usr/bin/env python3
"""2026-12-31 collect 新增素材预览；只处理本轮素材。"""
import json, subprocess, shutil, re, html
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from bs4 import BeautifulSoup
from PIL import Image

L=Path(__file__).resolve().parent.parent
T=L/'_tools'/'_tmp'; T.mkdir(exist_ok=True)
P=L/'_previews'
C=shutil.which('google-chrome') or shutil.which('chromium')
idx=json.loads((L/'index.json').read_text())
A=[a for a in idx['assets'] if a.get('collected_at')=='2026-12-31' and '2026-12-31 collect' in a.get('notes','')]
M={a['name'].split('_')[1]:a for a in A}
labels={'server':'服务器','activity':'实时负载监控','key-round':'API 密钥','webhook':'Webhook 回调','user-cog':'用户与角色配置','file-spreadsheet':'报表与电子表格','kpi-sparkline':'KPI 指标趋势卡','detail-panel':'右侧详情抽屉','saas-columns':'全宽多栏订阅页脚'}

BASE='''
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--ui-surface);color:var(--ui-text);font-family:var(--ui-font);-webkit-font-smoothing:antialiased}
body,.preview,header,h1,h2,section,.box{font-family:var(--ui-font)}
.preview{padding:36px}
header{display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:28px}
h1{font-size:30px;line-height:1.25;margin:0 0 8px;letter-spacing:0}
header p,.sub{margin:0;color:var(--ui-text-3);font-size:15px}
.tag{font-size:14px;color:var(--ui-text-2);border:1px solid var(--ui-border);padding:8px 14px;border-radius:var(--ui-radius-full)}
h2{font-size:18px;margin:0 0 14px}
section{margin-top:26px}
.icons{display:grid;grid-template-columns:repeat(6,1fr);gap:14px}
.box{background:var(--ui-bg);border:1px solid var(--ui-border);border-radius:var(--ui-radius-lg);min-width:0}
.icon{padding:18px 6px 14px;text-align:center}
.icon .glyph{height:76px;display:flex;align-items:center;justify-content:center;color:var(--ui-text)}
.icon .glyph svg{width:56px;height:56px}
.icon strong{display:block;font-size:16px;margin:8px 0 5px}
.icon code{display:block;font-family:var(--ui-font);font-size:11px;color:var(--ui-text-3);overflow-wrap:normal;line-height:1.5}
.icon .lic{display:block;font-size:12px;color:var(--ui-text-2);margin-top:5px}
.split{display:grid;grid-template-columns:minmax(0,2.15fr) minmax(0,1fr);gap:18px;align-items:stretch}
.panelbox{padding:18px 20px 20px;margin-bottom:18px}
.panelbox:last-child{margin-bottom:0}
.caption{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:0;margin:0 0 14px;font-size:15px;font-weight:500}
.caption span{font-size:12px;color:var(--ui-text-3);font-weight:400;overflow-wrap:anywhere;text-align:right}
.mount{display:block}
.split>.box{margin:0}
.theme{padding:26px;background:var(--ui-surface);color:var(--ui-text);border-radius:var(--ui-radius-lg);border:1px solid var(--ui-border)}
.states{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.state{padding:14px 12px}
.state h3{font-size:14px;margin:0 0 8px;color:var(--ui-text-2);font-weight:500}
.themes{display:grid;grid-template-columns:1fr 1fr;gap:18px}
'''

BASE += '''
.footer-split{grid-template-columns:minmax(0,2.05fr) minmax(0,1fr)}
.footer-split>.box{display:flex;flex-direction:column}
.footer-split>.box>.mount{flex:1;display:flex;flex-direction:column;justify-content:center}
.kpi-caption{display:flex}
'''

BASE += '''
.balanced{align-items:stretch}
.balanced>.stack{display:flex;flex-direction:column}
.balanced>.box,.balanced>.stack>.box{display:flex;flex-direction:column;flex:1;margin:0}
.balanced .mount{flex:1}
'''


BASE += """
.lower{grid-template-columns:minmax(0,2.05fr) minmax(0,1fr);align-items:stretch}
.lower>.box{display:flex;flex-direction:column;margin:0}
.lower .mount{flex:1}
"""

def mount(a,zoom=1,state='default',extra=''):
 s=BeautifulSoup((L/a['file']).read_text(),'html.parser')
 style=s.find('style').get_text()
 body=''.join(str(x) for x in s.body.contents if getattr(x,'name',None)!='script')
 b=BeautifulSoup(body,'html.parser')
 root=b.find(attrs={'data-state':True})
 root['data-state']=state
 if state=='disabled':
  for e in b.select('button,input,select'): e['disabled']=''
 payload={'css':' :host{display:block;background:transparent;font-family:var(--ui-font);font-size:var(--kit-text-sm);color:var(--ui-text);line-height:1.5}'+re.sub(r'html,body\s*\{[^}]*\}','',re.sub(r'(?m)^body\s*\{[^}]*\}','',style))+f' :host{{zoom:{zoom};}}','html':str(b)}
 if extra == 'stretch':
  payload['css'] += """
  :host { height:100%; }
  :host > div { height:100%; }
  .ui-kpi-sparkline { height:100%; }
  .ui-kpi-sparkline .panel { display:flex; flex-direction:column; }
  .ui-kpi-sparkline .spark { flex:0 0 auto; width:100%; height:auto; max-height:none; margin:auto 0; }
   .ui-kpi-sparkline .panel { justify-content:space-between; gap:8px; }
   .ui-saas-columns { max-width:none; }
  .ui-detail-panel { height:100%; max-width:none; }
  .ui-detail-panel .drawer { height:100%; max-height:none; }
  """
 if a['type']=='icon': pass
 payload['css'] += """
 .ui-kpi-sparkline{max-width:none}
 .ui-saas-columns{max-width:none}
 """
 if extra == 'footer':
  payload['css'] += """
  :host,:host>div,.ui-saas-columns{height:100%}
  .ui-saas-columns{display:flex;flex-direction:column;justify-content:space-between;border-top:0;padding-top:8px;gap:24px}
  .ui-saas-columns .top{grid-template-columns:1fr 1.4fr;gap:28px;flex:1;align-items:center}
  .ui-saas-columns .links{gap:16px}
  .ui-saas-columns li+li{margin-top:20px}
  .ui-saas-columns .subscribe{gap:12px;margin-top:28px}
  .ui-saas-columns .bottom{margin-top:0;padding-top:20px}
  """
 return '<div class="mount" data-payload="'+html.escape(json.dumps(payload,ensure_ascii=False),quote=True)+'"></div>'

def short_label(n):
 return n

BASE += '''
.leftstack{display:flex;flex-direction:column;gap:16px;min-width:0}
.leftstack>.panelbox{margin:0}
.split>.panelbox{margin:0}
.icons.compact{grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(2,1fr);gap:12px;flex:1}
.compact .icon{display:grid;grid-template-columns:42px minmax(0,1fr);column-gap:12px;text-align:left;align-content:center;padding:12px 14px}
.compact .glyph{grid-row:1/4;height:44px!important}
.compact .glyph svg,.compact .darkglyph svg{width:38px;height:38px}
.compact strong{margin:0 0 2px;font-size:14px}
.compact code{font-size:11px;line-height:1.4}
.compact .lic{margin:0;font-size:11px;line-height:1.4}
'''

def box(
k,zoom=1,state='default',single=False,extra=''):
 a=M[k]
 cap='' if single else f'<div class="caption">{labels[k]}<span>{a["name"]}</span></div>'
 return '<div class="box panelbox">'+cap+mount(a,zoom,state,extra)+'</div>'

def doc(theme,body):
 return f'''<!doctype html><html lang="zh-CN" class="{ 'dark' if theme=='dark' else '' }"><head><meta charset="utf-8"><title>preview</title>
<link rel="stylesheet" href="{(L/'00-tokens/tokens.css').as_uri()}"><style>{BASE}</style></head><body><div class="preview">{body}</div>
<script>
document.querySelectorAll('.mount').forEach(function(e){{var p=JSON.parse(e.dataset.payload);var r=e.attachShadow({{mode:'open'}});var s=document.createElement('style');s.textContent=p.css;r.appendChild(s);var d=document.createElement('div');d.innerHTML=p.html;r.appendChild(d);}});
document.documentElement.setAttribute('data-height',Math.ceil(document.querySelector('.preview').getBoundingClientRect().height));
</script></body></html>'''

def render(name,content,out,w=1440,scale=1):
 f=T/(name+'.html');f.write_text(content)
 cmd=[C,'--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files']
 d=subprocess.run(cmd+[f'--window-size={w},1000','--dump-dom',f.as_uri()],capture_output=True,text=True,timeout=90,check=True).stdout
 h=int(re.search(r'data-height="(\d+)"',d).group(1))
 subprocess.run(cmd+[f'--window-size={w},{h}',f'--force-device-scale-factor={scale}',f'--screenshot={out}',f.as_uri()],capture_output=True,text=True,timeout=90,check=True)
 print(out,Image.open(out).size)

def overview():
 ic=''
 for a in A:
  if a['type']=='icon':
   k=a['name'].split('_')[1]
   ic+=f'<div class="box icon"><div class="glyph">{(L/a["file"]).read_text()}</div><strong>{labels[k]}</strong><code>{short_label(a["name"])}</code><span class="lic">{a["source"]} · {a["license"]}</span></div>'
 body=f'''<header><div><h1>UI 素材库 · 开源收集 2026-12-31</h1><p>面向下一期「Web 后台」新增 {len(A)} 个素材 · 6 个线性图标与 3 个组件</p></div><div class="tag">当前共 {idx["count"]} 个素材</div></header>
 <div class="split"><div class="leftstack"><div class="icons compact">{ic}</div>{box('kpi-sparkline')}</div>{box('detail-panel',extra='stretch')}</div>
 <section style="margin-top:18px">{box('saas-columns')}</section>
'''
 return doc('light',body)

def comparison():
 state_names=[('default','默认'),('hover','悬停'),('pressed','按下'),('disabled','禁用')]
 dark=''
 for a in A:
  if a['type']=='icon':
   k=a['name'].split('_')[1]
   dark+=f'<div class="box icon"><div class="glyph" style="height:48px">{(L/a["file"]).read_text().replace("width=\"24\" height=\"24\"","width=\"40\" height=\"40\"")}</div><strong>{labels[k]}</strong></div>'
 dark=dark.replace('<div class="glyph"','<div class="glyph darkglyph"')
 body=f'''<style>.darkglyph svg{{width:40px;height:40px}}</style>
 <header><div><h1>UI 素材库 · 暗色组件与交互状态</h1><p>2026-12-31 开源收集 · 默认 / 悬停 / 按下 / 禁用，亮色与暗色对照</p></div><div class="tag">Web 后台</div></header>
 <div class="theme dark"><h2>暗色主题</h2><div class="split"><div class="leftstack"><div class="icons compact">{dark}</div>{box('kpi-sparkline')}</div>{box('detail-panel',extra='stretch')}</div>
 <div style='margin-top:18px'>{box('saas-columns')}</div></div>'''
 for theme,label in [('light','亮色主题'),('dark','暗色主题')]:
  cards=''
  for st,cn in state_names:
   cards+=f'<div class="box state"><h3>{cn} · {st}</h3>'+state_sample(st)+'</div>'
  body+=f'<section class="theme {"dark" if theme=="dark" else ""}" style="margin-top:18px"><h2>{label} · 四态对照（取自新增组件）</h2><div class="states">{cards}</div></section>'
 return doc('light',body)

def state_sample(state):
 # Extract actual footer controls and style them with the component's own CSS.
 a=M['saas-columns']
 s=BeautifulSoup((L/a['file']).read_text(),'html.parser')
 root=s.body.find(attrs={'data-state':True})
 cls=root['class'][0]
 k=BeautifulSoup((L/M['kpi-sparkline']['file']).read_text(),'html.parser')
 btn=str(k.select_one('[data-detail]'))
 select=str(s.select_one('.language'))
 parts=f'''<div class="sub-row" style="display:flex;flex-direction:column;gap:8px">
 <button class="btn primary" type="button">编辑实例</button>
 {btn}
 <input class="field" type="email" value="name@company.com" aria-label="邮箱">
 <div style="display:flex;align-items:center;justify-content:space-between;gap:8px"><a href="#">开发者文档</a>{select}</div>
 </div>'''
 b=BeautifulSoup(f'<div class="{cls}" data-state="{state}">{parts}</div>','html.parser')
 if state=='disabled':
  for e in b.select('button,input,select'):e['disabled']=''
 css=s.find('style').get_text()
 css=re.sub(r'html,body\s*\{[^}]*\}','',css)
 css=re.sub(r'(?m)^body\s*\{[^}]*\}','',css)
 css+=f' :host{{display:block;font-family:var(--ui-font)}} .{cls}{{padding:4px 2px 2px;border:0}} .{cls} .field{{width:100%}}'
 payload={'css':css,'html':str(b)}
 return '<div class="mount" data-payload="'+html.escape(json.dumps(payload,ensure_ascii=False),quote=True)+'"></div>'

def main():
 jobs=[
 ('sheet_collect_2026-12-31',overview(),P/'sheet_collect_2026-12-31.png',1440,1),
 ('sheet_collect_2026-12-31_dark',comparison(),P/'sheet_collect_2026-12-31_dark.png',1440,1)
 ]
 for a in A:
  k=a['name'].split('_')[1]
  if a['type']=='icon':
   body=f'<style>body{{background:var(--ui-bg)}}.preview{{padding:28px;display:flex;justify-content:center;align-items:center}}svg{{width:96px;height:96px}}</style>{(L/a["file"]).read_text()}'
   jobs.append((a['name'],doc('light',body),P/(a['name']+'.png'),160,2))
  else:
   w={'kpi-sparkline':900,'detail-panel':480,'saas-columns':1160}[k]
   body='<style>body{background:var(--ui-bg)}.preview{padding:20px}</style>'+mount(a)
   jobs.append((a['name'],doc('light',body),P/(a['name']+'.png'),w,1))
 with ThreadPoolExecutor(4) as ex:
  list(ex.map(lambda j:render(*j),jobs))
if __name__=='__main__':main()
