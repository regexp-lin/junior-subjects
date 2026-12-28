import re,sys,pathlib
s=pathlib.Path(sys.argv[1]).read_text()
h="""<meta charset=utf-8><style>@page{size:A4;margin:16mm 16mm}body{margin:0;color:#24374a;font:14px/1.65 'PingFang SC'}h1{font-size:25px;border-top:5px solid #14756e;padding-top:10px;margin:0 0 8px}h2{font-size:18px;color:#116860;margin:17px 0 6px}h3{font-size:16px;color:#935324;margin:14px 0 5px}table{width:100%;border-collapse:collapse;font-size:13px;line-height:1.52}td{padding:5px 7px;border-bottom:1px solid #cededc}td:first-child{white-space:nowrap}tr:first-child{background:#18566a;color:white;white-space:nowrap}tr:nth-child(even){background:#eff6f6}p{margin:8px 0}a,b{color:#116860}hr{break-after:page;border:0;margin:0}*{-webkit-print-color-adjust:exact}</style>"""
t=False
for l in s.splitlines():
 if not l:continue
 l=re.sub(r'\[(.*?)\]\((.*?)\)',r'<a href="\2">\1</a>',l)
 l=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',l)
 if l.startswith('|'):
  if l.startswith('| ---'):continue
  if not t:h+='<table>';t=True
  h+='<tr><td>'+'</td><td>'.join(l.strip('|').split('|'))+'</td></tr>';continue
 if t:h+='</table>';t=False
 n=len(l)-len(l.lstrip('#'));k='h'+str(n) if n else 'p'
 h+='<hr>' if l=='---' else f'<{k}>{l[n:]}</{k}>'
pathlib.Path('a.html').write_text(h.replace('href="题目图片/', 'href="'+pathlib.Path(sys.argv[1]).parent.as_uri()+'/题目图片/'))
