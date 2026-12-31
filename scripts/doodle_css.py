import re, colorsys, collections

CREAM='#FEF6EC'; INK='#1A1A1A'; RED='#E66455'; YELLOW='#FED43B'; BLUE='#65B5E4'; TEAL='#167E87'

COLOR=re.compile(r'(?<![\w&])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{4}|[0-9a-fA-F]{3})(?![\w-])|rgba?\([^()]*\)|\b(?:white|black)\b',re.I)
VAR=re.compile(r'var\(\s*(--[\w-]+)\s*(?:,[^()]*(?:\([^()]*\)[^()]*)*)?\)')

def parse_color(c):
 c=c.lower()
 if c=='white':return (255,255,255,1)
 if c=='black':return (0,0,0,1)
 if c.startswith('#'):
  h=c[1:]
  if len(h) in (3,4):h=''.join(x*2 for x in h)
  try:
   return (int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(h[6:8],16)/255 if len(h)==8 else 1)
  except:return None
 try:
  nums=re.findall(r'[\d.]+%?',c)
  if len(nums)<3:return None
  vals=[float(n[:-1])*2.55 if n.endswith('%') else float(n) for n in nums[:3]]
  a=1
  if len(nums)>3:a=float(nums[3][:-1])/100 if nums[3].endswith('%') else float(nums[3])
  return (*vals,a)
 except:return None

def kind(c):
 p=parse_color(c)
 if not p:return None
 r,g,b,a=p
 h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255)
 mx=max(r,g,b);mn=min(r,g,b)
 if mx-mn>45:
  hh=h*360
  if hh<20 or hh>=330: k='red'
  elif hh<70:k='yellow'
  elif hh<165:k='green'
  elif hh<260:k='blue'
  else:k='blue'
  if l>.86:k='light'
 elif l<.28:k='dark'
 elif l<.65:k='mid'
 elif l>.985:k='white'
 else:k='light'
 return k,a,l

SECONDARY=r'\.alt\b|kofi-btn|x-follow-btn|aq-lightbtn|bs-secondary|secondary|share-copy'
BUTTON=r'(?:^|[\s>+~,])(?:a|button)?(?:\.[\w-]+)*\.(?:btn|bs-primary|aq-primary|cp-primary|menu-btn)\b|\.sticky-cta\b|\.menu-btn\b'
CARD=r'card|folder|\.panel|\.box|blockquote|details|\.v2-tile|\.v2-door|\.plan-sheet|\.aq-trait|dialog|\.toast|\.modal'

def last_selector(sel):
 # subject compounds, only approximate
 parts=re.split(r',(?![^()]*\))',sel)
 out=[]
 for p in parts:
  p=p.strip()
  bits=re.split(r'\s+(?![^()]*\))|[>+~](?![^()]*\))',p)
  out.append(bits[-1] if bits else p)
 return ','.join(out)

def is_button(sel):
 s=last_selector(sel)
 if '::' in s:return False
 return bool(re.search(r'\.(?:btn|bs-primary|aq-primary|aq-lightbtn|aq-btn|cp-primary|menu-btn|sticky-cta|x-follow-btn|kofi-btn|wq-buy|bs-buy)(?![\w-])',s))

def split_top(s,delim=';'):
 out=[];start=0;q=None;depth=0;i=0
 while i<len(s):
  c=s[i]
  if q:
   if c=='\\':i+=1
   elif c==q:q=None
  elif s.startswith('/*',i):
   j=s.find('*/',i+2)
   i=len(s)-1 if j<0 else j+1
  elif c in ('"',"'"):q=c
  elif c in '([':depth+=1
  elif c in ')]':depth=max(0,depth-1)
  elif c==delim and depth==0:
   out.append(s[start:i]);start=i+1
  i+=1
 out.append(s[start:])
 return out

def alpha_color(rgb,a):
 return f'rgba({rgb},{a:g})'

def map_literal(c,p,sel):
 kinfo=kind(c)
 if not kinfo:return c
 k,a,l=kinfo
 if a==0:return c
 bg=p in ('background','background-color','background-image') or p.startswith('--bg') or p in ('--paper','--paper-2','--panel')
 text=p in ('color','-webkit-text-fill-color','caret-color','text-decoration-color','--text','--text-dim','--muted','--muted-2')
 border=p.startswith('border') or p.startswith('outline') or p in ('column-rule','column-rule-color')
 shadow='shadow' in p or p=='filter'
 overlay=bool(re.search(r'lightbox|backdrop|overlay',last_selector(sel),re.I))
 if shadow:
  if p=='text-shadow':return INK
  if a<1:return alpha_color('26,26,26',min(a,.18))
  return INK
 if k=='red':
  if a<1:
   if border:return INK
   return alpha_color('230,100,85',a)
  if text:
   return TEAL if not is_button(sel) else RED
  return RED
 if text:
  if is_button(sel) and k in ('white','light') and a>.5:return '#FFFFFF'
  if a<.9 and k in ('white','light','dark','mid'):
   return INK
  return INK
 if bg:
  if overlay and k=='dark':return c
  if a<1:
   if a<.4:
    return alpha_color('26,26,26',min(.12,max(.05,a*.5)))
   return CREAM
  if k=='dark':return CREAM
  if k in ('white','light'):
   return '#FFFFFF' if re.search(CARD,last_selector(sel),re.I) or k=='white' else CREAM
  if k=='yellow':return YELLOW
  if k in ('blue','green'):return BLUE
  if k=='mid':return CREAM
 if border:
  if a<.5:return alpha_color('26,26,26',.28)
  return INK
 if p in ('fill','stroke','accent-color'):
  if k=='dark':return INK
  if k in ('white','light'):return '#FFFFFF'
  if k=='yellow':return YELLOW
  if k in ('blue','green'):return BLUE
 return INK

V_RED={'--red','--red-deep','--red-soft','--red-on-dark','--kraft','--sunset','--sunset-2'}

def map_var(m,p,sel):
 name=m.group(1)
 text=p in ('color','-webkit-text-fill-color','caret-color','text-decoration-color')
 bg=p in ('background','background-color','background-image')
 border=p.startswith('border') or p.startswith('outline')
 if name in V_RED:
  if text:return TEAL
  return RED
 if name in ('--text','--text-dim','--muted','--muted-2'):
  if bg:return CREAM
  return INK
 if name in ('--ink','--ink-2','--ink-3'):
  if bg:return CREAM
  return INK
 if name in ('--bg','--bg-2','--bg-3','--panel','--paper','--paper-2'):
  if text:
   return INK
  if bg and re.search(CARD,last_selector(sel),re.I):return '#FFFFFF'
  if border:return INK
  return CREAM
 if name in ('--line','--line-dark'):
  return 'rgba(26,26,26,.28)' if border else m.group(0)
 return m.group(0)

FONT_RE=re.compile(r'''["']?(?:Special Elite|Gochi Hand|Anton|Inter|Arial Narrow|Courier New|Impact|Nickainley|Arial|Helvetica|Georgia|Times New Roman|Roboto|Noto Sans|system-ui)["']?''',re.I)

def convert_font(p,v):
 imp=re.search(r'\s*!important\s*$',v,re.I)
 suffix=''
 if imp:
  suffix=' !important';v=v[:imp.start()].rstrip()
 lead=v[:len(v)-len(v.lstrip())]
 core=v.strip()
 if p in ('font-family','--font-body','--font-display','--font-accent'):
  if core in ('inherit','initial','unset','revert','revert-layer'):return v+suffix
  return lead+'Poppins, sans-serif'+suffix
 if p=='font':
  if core in ('inherit','initial','unset','revert'):return v+suffix
  m=re.search(r'''(?:var\(--font-[\w-]+[^)]*\)|["']?(?:Special Elite|Gochi Hand|Anton|Inter|Poppins|Arial|Courier New|Impact|Georgia|system-ui|ui-monospace|monospace|sans-serif)["']?)''',core,re.I)
  if m:
   return lead+core[:m.start()]+'Poppins, sans-serif'+suffix
 return v+suffix

def convert_decl(d,sel,printing=False):
 m=re.match(r'(\s*(?:/\*.*?\*/\s*)*)([\w-]+)(\s*:\s*)(.*?)(\s*)$',d,re.S)
 if not m:return d
 before,p,colon,v,after=m.groups()
 pl=p.lower()
 if printing:
  vv=re.sub(r'#c8102e\b',RED,v,flags=re.I)
  vv=re.sub(r'rgba?\(\s*200\s*,\s*16\s*,\s*46',lambda x:x.group(0).split('(')[0]+'(230,100,85',vv)
  if pl in ('font','font-family','--font-body','--font-display','--font-accent'):
   vv=convert_font(pl,vv)
  return before+p+colon+vv+after

 if pl in ('font','font-family','--font-body','--font-display','--font-accent'):
  return before+p+colon+convert_font(pl,v)+after

 impm=re.search(r'\s*!\s*important\s*$',v,re.I)
 imp=' !important' if impm else ''
 core=v[:impm.start()] if impm else v
 if pl.startswith('--bg-') and pl not in ('--bg','--bg-2','--bg-3','--bg-tile-size'):
  if pl.endswith('-image') or pl.endswith('-pattern'):return before+p+colon+'none'+imp+after
  return before+p+colon+CREAM+imp+after
 if pl in ('background','background-image') and re.search(r'var\(--bg-(?:dark|paper)|cipher3-tile|red-string|linear-gradient|radial-gradient',core):
  if pl=='background-image':
   if 'url(' in core and not re.search(r'cipher3-tile|red-string|data:image/svg',core):
    return d
   return before+p+colon+'none'+imp+after
  if re.search(r'var\(--bg-(?:dark|paper)',core):
   return before+p+colon+CREAM+imp+after

 # Preserve URLs while converting colors
 tokens=[]
 def protect(mm):
  tokens.append(mm.group(0))
  return f'__URL{len(tokens)-1}__'
 core=re.sub(r'url\((?:"[^"]*"|\'[^\']*\'|[^)])*\)',protect,core)

 colorprops=pl in ('color','background','background-color','background-image','fill','stroke','accent-color','caret-color','text-decoration','text-decoration-color','box-shadow','text-shadow','outline','outline-color','-webkit-text-fill-color','scrollbar-color','column-rule') or pl.startswith('border') or pl.startswith('outline') or pl.startswith('--')
 if colorprops:
  if pl.startswith('--'):
   mapping={
    '--red':RED,'--red-deep':RED,'--red-soft':RED,'--red-on-dark':RED,
    '--bg':CREAM,'--bg-2':CREAM,'--bg-3':CREAM,'--panel':'#FFFFFF',
    '--ink':INK,'--ink-2':INK,'--ink-3':INK,'--paper':CREAM,'--paper-2':'#FFFFFF',
    '--kraft':RED,'--muted':INK,'--muted-2':INK,'--text':INK,'--text-dim':INK,
    '--line':'rgba(26,26,26,.28)','--line-dark':'rgba(26,26,26,.28)',
    '--sunset':RED,'--sunset-2':RED}
   if pl in mapping:
    core=mapping[pl]
   elif pl.startswith('--shadow'):
    core='none'
   else:
    core=COLOR.sub(lambda mm:map_literal(mm.group(0),pl,sel),core)
  else:
   core=VAR.sub(lambda mm:map_var(mm,pl,sel),core)
   core=COLOR.sub(lambda mm:map_literal(mm.group(0),pl,sel),core)
   core=re.sub(r'rgba?\(\s*200\s*,\s*16\s*,\s*46\s*',lambda mm:mm.group(0).split('(')[0]+'(230, 100, 85',core)

 for i,t in enumerate(tokens):core=core.replace(f'__URL{i}__',t)
 core=re.sub(r'#c8102e\b',RED,core,flags=re.I)
 if impm:core=core.rstrip()+imp
 return before+p+colon+core+after

def convert_decls(s,sel='',printing=False):
 return ';'.join(convert_decl(d,sel,printing) for d in split_top(s))

def find_block(s,start):
 q=None;depth=1;i=start
 while i<len(s):
  c=s[i]
  if q:
   if c=='\\':i+=1
   elif c==q:q=None
  elif s.startswith('/*',i):
   j=s.find('*/',i+2);i=len(s)-1 if j<0 else j+1
  elif c in ('"',"'"):q=c
  elif c=='{':depth+=1
  elif c=='}':
   depth-=1
   if depth==0:return i
  i+=1
 return len(s)

def convert_css(s,printing=False):
 out=[];i=0
 while i<len(s):
  # find next opening brace outside comments/quotes
  j=i;q=None
  while j<len(s):
   c=s[j]
   if q:
    if c=='\\':j+=1
    elif c==q:q=None
   elif s.startswith('/*',j):
    k=s.find('*/',j+2);j=len(s) if k<0 else k+2;continue
   elif c in ('"',"'"):q=c
   elif c=='{':break
   j+=1
  if j>=len(s):
   out.append(s[i:]);break
  end=find_block(s,j+1)
  prelude=s[i:j];body=s[j+1:end]
  clean=re.sub(r'/\*.*?\*/','',prelude,flags=re.S).strip()
  # remove preceding statements such as @import
  clean=clean.split(';')[-1].strip()
  if clean.lower().startswith('@font-face'):
   # Remove old downloadable font faces; font files themselves remain available.
   lead=prelude[:len(prelude)-len(prelude.lstrip())]
   if 'poppins' in body.lower():out.append(prelude+'{'+body+'}')
  elif clean.startswith('@'):
   pr=printing or bool(re.match(r'@media\s+print\b',clean,re.I))
   if clean.startswith(('@keyframes','@-webkit-keyframes')):
    converted=body
   else:
    converted=convert_css(body,pr)
   out.append(prelude+'{'+converted+'}')
  else:
   if '{' in body:
    converted=convert_css(body,printing)
   else:
    converted=convert_decls(body,clean,printing)
   out.append(prelude+'{'+converted+'}')
  i=end+1
 return ''.join(out)

def convert_html_styles(s):
 def style(m):
  return m.group(1)+convert_css(m.group(2))+m.group(3)
 s=re.sub(r'(<style\b[^>]*>)(.*?)(</style\s*>)',style,s,flags=re.S|re.I)
 def tag(m):
  t=m.group(0)
  cm=re.search(r'\bclass\s*=\s*"([^"]*)"',t,re.I)
  tm=re.match(r'<([\w-]+)',t)
  sel=(tm.group(1) if tm else '')+''.join('.'+c for c in (cm.group(1).split() if cm else []))
  def st(a):
   return a.group(1)+a.group(2)+convert_decls(a.group(3),sel)+a.group(2)
  return re.sub(r'(\sstyle\s*=\s*)(["\'])(.*?)\2',st,t,flags=re.S|re.I)
 # Avoid modifying scripts
 pieces=re.split(r'(<script\b[^>]*>.*?<\/script\s*>)',s,flags=re.S|re.I)
 for i in range(0,len(pieces),2):
  pieces[i]=re.sub(r'<[a-zA-Z][^<>]*\sstyle\s*=[^<>]*>',tag,pieces[i])
 return ''.join(pieces)
