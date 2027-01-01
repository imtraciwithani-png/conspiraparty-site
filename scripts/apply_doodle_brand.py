"""Apply Conspiraparty Brand Kit v2 to generated HTML pages."""
import re, sys, zlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from doodle_css import convert_html_styles

names={
'agent':'Agent Shh','pigeon':'Agent Coo','bigfoot':'Boogie Bigfoot','alien':'Beam',
'cat':'Agent Mittens','lizard':'Larry the Lizard','mothman':'Mothy','red-string':'Ruby Strings'}
say={
'agent':'Shh! The pigeons are listening.',
'pigeon':'Agent Coo has seen the guest list.',
'bigfoot':'Boogie Bigfoot saved you a dance.',
'alien':'Beam came for the snacks.',
'cat':'Agent Mittens brought the checklist.',
'lizard':'Larry insists he is perfectly normal.',
'mothman':'Mothy always finds the party lights.',
'red-string':'Ruby Strings connected a few dots.'}

dims={'agent': (553, 760), 'pigeon': (588, 760), 'bigfoot': (549, 760), 'alien': (554, 760), 'cat': (600, 753), 'lizard': (535, 760), 'mothman': (600, 757), 'red-string': (476, 760)}
word=(613, 150)

def choose(f):
 k=f.lower()
 rules=[
 (r'pigeon|bird|crumb|pond|meme', 'pigeon'),
 (r'bigfoot|cryptid|sasquatch|forest', 'bigfoot'),
 (r'ufo|alien|roswell|area-51|space','alien'),
 (r'cat|gift|valentine|galentine|free-printable','cat'),
 (r'lizard|office|money|follow-the','lizard'),
 (r'moth|christmas|halloween|winter|holiday|stonehenge|point-pleasant','mothman'),
 (r'powerpoint|ppt|quiz|field-guide|case-file|glossary|theory','red-string'),
 ]
 for pat,n in rules:
  if re.search(pat,k):return n
 cycle=list(names)
 return cycle[zlib.crc32(f.encode())%len(cycle)]

def is_q(f):
 return bool(re.search(r'(^|[/\-_])(q|anon|anons|which-anon)([/\-_.]|$)',f.lower())) or 'whos-q' in f.lower() or 'anon' in f.lower()

def art(n,cls,prefix='/',eager=False):
 w,h=dims[n]
 load='fetchpriority="high"' if eager else 'loading="lazy"'
 return f'<img class="{cls}" src="{prefix}assets/doodle/v2/{n}.webp" alt="" aria-hidden="true" width="{w}" height="{h}" {load} decoding="async">'

def wordmark():
 return '<img src="/img/brand/eye-wordmark.png" alt="Conspiraparty" width="617" height="150">'

def intro(f,n):
 q=is_q(f)
 title='Welcome, friends. Glad you’re here.' if q else say[n]
 label='Conspiraparty' if q else names[n]
 tone=zlib.crc32((f+'tone').encode())%4
 second=''
 if n=='agent':second=art('pigeon','hf-art hf-side')
 return f'<div class="hf-intro no-print" data-tone="{tone}" aria-hidden="true"><div class="hf-intro-copy"><span class="hf-label">{label}</span><span class="hf-intro-title">{title}</span></div><div class="hf-intro-art"><span class="hf-spark">✦</span>{art(n,"hf-art",eager=True)}{second}</div></div>'

footer_art='<div class="hf-footer-cast no-print" aria-hidden="true">'+art('agent','hf-art')+art('pigeon','hf-art')+'<span>Conspiraparty</span></div>'

def bust(s):
 def link(m):
  tag=m.group(0)
  if 'stylesheet' not in tag or 'doodle.css' in tag:return tag
  def href(h):
   u=h.group(2)
   if '.css' not in u or u.startswith(('http:','https:','//')):return h.group(0)
   base=u.split('?')[0]
   return 'href='+h.group(1)+base+'?v=doodles-v2'+h.group(1)
  return re.sub(r'href=(["\'])([^"\']+)\1',href,tag)
 return re.sub(r'<link\b[^>]*>',link,s,flags=re.I)

def add_letter_gang(f,s):
 if 'cp-letter-gang-footer' in s:
  return s
 if '</head>' not in s or '</body>' not in s:
  return s
 fm=re.search(r'<footer(?:\s[^>]*)?>\s*<div\b[^>]*class=["\']wrap["\'][^>]*>',s,re.I)
 attrs='alt="" aria-hidden="true"' if f=='index.html' else 'alt="Conspiraparty spelled out by doodle letter characters"'
 strip=('<div class="cp-letter-gang cp-letter-gang-footer no-print"><picture>'
        '<source srcset="/img/letter-gang/letter-gang-900.webp" type="image/webp">'
        '<img src="/img/letter-gang/letter-gang-900.png" '+attrs+' width="900" height="107" loading="lazy" decoding="async">'
        '</picture></div>')
 if fm:
  s=s[:fm.end()]+strip+'\n'+s[fm.end():]
 elif f.startswith('weird-news/s/'):
  footer='<footer class="cp-letter-gang-story-footer no-print">'+strip+'</footer>\n'
  pos=s.rfind('<p class="bot-invite"')
  if pos<s.rfind('</main>'):
   pos=s.rfind('</body>')
  s=s[:pos]+footer+s[pos:]
 else:
  return s
 return s.replace('</head>','<link rel="stylesheet" href="/css/letter-gang.css?v=1"></head>',1)


def update_brand_identity(s):
 if '<html' not in s.lower() or '</head>' not in s:
  return s
 def image(m):
  t=m.group(0)
  if not re.search(r'\bsrc=["\'][^"\']*assets/doodle/v2/wordmark\.png(?:\?[^"\']*)?["\']',t):
   return t
  t=re.sub(r'\bsrc=(["\']).*?\1','src="/img/brand/eye-wordmark.png"',t)
  t=re.sub(r'\bwidth=(["\']).*?\1','width="617"',t)
  t=re.sub(r'\bheight=(["\']).*?\1','height="150"',t)
  return t
 s=re.sub(r'<img\b[^>]*>',image,s,flags=re.I)
 if '/img/brand/eye-32.png' not in s:
  icons=('<link rel="icon" type="image/png" sizes="32x32" href="/img/brand/eye-32.png">'
         '<link rel="icon" type="image/png" sizes="512x512" href="/img/brand/eye-512.png">'
         '<link rel="apple-touch-icon" sizes="180x180" href="/img/brand/eye-180.png">')
  s=re.sub(r'<link\b[^>]*\brel=["\'](?:shortcut icon|icon|apple-touch-icon)["\'][^>]*>','',s,flags=re.I)
  s=s.replace('</head>',icons+'</head>',1)
 s=re.sub(r'<meta\b[^>]*>',default_social,s,flags=re.I)
 s=s.replace('https://conspiraparty.com/assets/img/logo.png','https://conspiraparty.com/img/brand/eye-512.png')
 return s

def default_social(m):
 t=m.group(0)
 if re.search(r'(?:property|name)=["\'](?:og:image|twitter:image)["\']',t,re.I):
  t=re.sub(r'https://conspiraparty\.com/assets/(?:og/index|og/blog)\.jpg','https://conspiraparty.com/img/brand/og-letter-gang.jpg',t)
 return t

def _transform_page(f,s):
 if 'data-brand="doodles"' in s:return add_letter_gang(f,s)
 # Preserve every original link and existing content; only style and decorative artwork change.
 s=convert_html_styles(s)
 n=choose(f)
 if is_q(f):n='agent' if zlib.crc32(f.encode())%2==0 else 'cat'

 s=re.sub(r'<html\b([^>]*)>',lambda m:'<html id="hf-site"'+m.group(1)+'>',s,count=1,flags=re.I)
 def body(m):
  attrs=m.group(1)
  if f=='index.html':
   if 'cp-doodle' not in attrs:
    attrs=re.sub(r'class="([^"]*)"',lambda c:'class="'+c.group(1)+' cp-doodle"',attrs)
  return '<body data-brand="doodles"'+attrs+'>'
 s=re.sub(r'<body\b([^>]*)>',body,s,count=1,flags=re.I)

 # Remove old font preloads and replace with the shared stylesheet.
 s=re.sub(r'<link\b(?=[^>]*\brel=["\']preload["\'])(?=[^>]*(?:Anton|Inter-|SpecialElite|Gochi))[^>]*>\s*','',s,flags=re.I)
 s=re.sub(r'<link\b[^>]*href=["\'][^"\']*css/doodle\.css[^"\']*["\'][^>]*>\s*','',s,flags=re.I)
 s=s.replace('</head>','<link rel="stylesheet" href="/css/doodle.css?v=2">\n</head>',1)
 s=re.sub(r'(<meta\b[^>]*name=["\']theme-color["\'][^>]*>)',lambda m:re.sub(r'content=["\'][^"\']*["\']','content="#FEF6EC"',m.group(1)),s,flags=re.I)

 def header(m):
  h=m.group(0)
  def imgtag(im):
   t=im.group(0)
   if not re.search(r'assets/img/logo\.png',t):return t
   t=re.sub(r'\bsrc=(["\']).*?\1','src="/assets/doodle/v2/wordmark.png"',t)
   t=re.sub(r'\bwidth=(["\']).*?\1',f'width="{word[0]}"',t)
   t=re.sub(r'\bheight=(["\']).*?\1',f'height="{word[1]}"',t)
   return t
  return re.sub(r'<img\b[^>]*>',imgtag,h)
 s=re.sub(r'<header\b[^>]*class=["\'][^"\']*\btop\b[^"\']*["\'][^>]*>.*?</header>',header,s,flags=re.S|re.I)

 # Replace the earlier cartoon mascot and incidental sticker art with current doodles.
 def decor(m):
  t=m.group(0)
  cm=re.search(r'\bclass=["\']([^"\']*)["\']',t)
  cl=cm.group(1).split() if cm else []
  if any(c in cl for c in ['pl-intro-mascot','plx-mascot','pl-mascot']):
   chosen='agent' if f=='index.html' else n
   t=re.sub(r'\bsrc=(["\']).*?\1',f'src="/assets/doodle/v2/{chosen}.webp"',t)
   t=re.sub(r'\bwidth=(["\']).*?\1',f'width="{dims[chosen][0]}"',t)
   t=re.sub(r'\bheight=(["\']).*?\1',f'height="{dims[chosen][1]}"',t)
  elif 'cp-icon' in cl:
   t=re.sub(r'\bsrc=(["\']).*?\1','src="/assets/doodle/v2/sparkle.svg"',t)
  return t
 s=re.sub(r'<img\b[^>]*>',decor,s)

 if f=='index.html':
  m=re.search(r'(<div class="pl pl-center pl-hero">.*?)(<span class="pl-bubble)',s,re.S)
  if not m:raise RuntimeError('homepage hero missing')
  s=s[:m.end(1)]+art('pigeon','hf-hero-pigeon',eager=True)+s[m.end(1):]
  cast='<section class="hf-cast no-print" aria-labelledby="hf-cast-title"><div class="hf-cast-inner"><p class="hf-label">The usual suspects</p><h2 id="hf-cast-title">Meet the party.</h2><div class="hf-cast-grid">'
  for c,label in names.items():
   cast+=f'<figure>{art(c,"hf-art")}<figcaption>{label}</figcaption></figure>'
  cast+='</div></div></section>'
  pos=s.index('<section class="v2-hero" id="kit">')
  end=s.index('</section>',pos)+len('</section>')
  s=s[:end]+'\n'+cast+s[end:]
 else:
  m=re.search(r'<main\b[^>]*>',s,re.I)
  if not m:raise RuntimeError('no main '+f)
  addition=intro(f,n)
  if f.startswith('weird-news/s/') or f=='privacy.html':
   addition='<a class="hf-share-brand logo" href="/">'+wordmark()+'</a>'+addition
  s=s[:m.end()]+'\n'+addition+'\n'+s[m.end():]

 fm=re.search(r'<footer(?:\s[^>]*)?>\s*<div\b[^>]*class=["\']wrap["\'][^>]*>',s,re.I)
 if fm:
  s=s[:fm.end()]+'\n'+footer_art+'\n'+s[fm.end():]
 elif f.startswith('weird-news/s/'):
  pass

 s=bust(s)
 # Meta and remaining CSS references to the old red.
 s=re.sub(r'#c8102e\b','#E66455',s,flags=re.I)
 return add_letter_gang(f,s)


def transform_page(f,s):
 return update_brand_identity(_transform_page(f,s))


if __name__ == "__main__":
 root=Path(__file__).resolve().parents[1]
 paths=[Path(p).resolve() for p in sys.argv[1:]] if len(sys.argv)>1 else sorted(root.rglob("*.html"))
 count=0
 for p in paths:
  if ".git" in p.parts:continue
  s=p.read_text(encoding="utf-8")
  if "</head>" not in s or not re.search(r"<body\b",s):continue
  t=transform_page(p.relative_to(root).as_posix(),s)
  if t!=s:
   p.write_text(t,encoding="utf-8");count+=1
 print(f"Styled {count} pages.")
