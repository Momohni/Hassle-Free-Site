"""Bundle the multi-page site into ONE self-contained HTML file (hash-routed views)
for sharing as a preview link. Fonts and images are inlined as data URIs."""
import re, os, base64, html as H
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ["index", "services", "package-hub", "book", "about", "cancel", "privacy", "terms", "membership-terms", "accessibility", "questions"]
SRC = os.path.join(ROOT, "preview-src")
LEGAL = {"privacy", "terms", "membership-terms", "accessibility"}
view = lambda p: "home" if p == "index" else p

def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(os.path.join(ROOT, path), "rb").read()).decode()

def inline_assets(s):
    s = re.sub(r'url\((fonts/[^)]+\.woff2)\)', lambda m: f'url({b64("assets/"+m.group(1), "font/woff2")})', s)
    def img(m):
        p = m.group(1); mime = "image/webp" if p.endswith(".webp") else "image/png"
        return b64(p, mime)
    s = re.sub(r'(assets/img/[\w.-]+\.(?:webp|png))', img, s)
    return s

def fix_links(s, cur):
    def rep(m):
        href = m.group(1)
        if re.match(r'(https?:|mailto:|tel:|data:)', href): return m.group(0)
        if href.startswith("#"):
            h = href[1:]
            return f'href="#{cur}-{h}"' if cur in LEGAL else m.group(0)
        f, _, h = href.partition("#")
        pg = f[:-5] if f.endswith(".html") else f
        if h: return f'href="#{pg}-{h}"' if pg in LEGAL else f'href="#{h}"'
        return f'href="#{view(pg)}"'
    return re.sub(r'href="([^"]+)"', rep, s)

def prefix_ids(s, v):
    s = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{v}-{m.group(1)}"', s)
    s = re.sub(r'\bfor="([^"]+)"', lambda m: f'for="{v}-{m.group(1)}"', s)
    return s

src = {p: open(os.path.join(SRC, p + ".html")).read() for p in PAGES}
first = src["index"]
head_ld = "".join(re.findall(r'<script type="application/ld\+json">.*?</script>', first)[:1])
header = re.search(r'<header class="top">.*?</header>', first, re.S).group(0)
footer = re.search(r'<footer class="foot">.*?</footer>', first, re.S).group(0)
header = re.sub(r' aria-current="page"', '', header)

views, titles = [], {}
for p in PAGES:
    t = src[p]
    main = re.search(r'<main id="main">(.*)</main>', t, re.S).group(1)
    title = re.search(r'<title>(.*?)</title>', t).group(1)
    v = view(p)
    main = fix_links(main, p)
    if p in LEGAL: main = prefix_ids(main, p)
    views.append(f'<div class="view" id="view-{v}" data-title="{title}"{"" if v=="home" else " hidden"}>{main}</div>')

css = open(os.path.join(ROOT, "assets/site.css")).read()
js = open(os.path.join(ROOT, "assets/site.js")).read()
chatjs = "window.HF_BUNDLE=true;\n" + open(os.path.join(SRC, "chat-kb.js")).read() + open(os.path.join(ROOT, "assets/chat-widget.js")).read()
chatjs = chatjs.replace("assets/img/logo-mark.webp", b64("assets/img/logo-mark.webp", "image/webp"))
router = r'''{
  const views=[...document.querySelectorAll('.view')];
  const navLinks=[...document.querySelectorAll('#site-nav a')];
  function route(){
    const h=decodeURIComponent(location.hash.slice(1))||'home';
    let v=document.getElementById('view-'+h), target=null;
    if(!v){ target=document.getElementById(h); v=target?target.closest('.view'):document.getElementById('view-home'); }
    views.forEach(x=>x.hidden=(x!==v));
    document.title=H(v.dataset.title);
    navLinks.forEach(a=>{ if(a.getAttribute('href')==='#'+v.id.slice(5)) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); });
    if(target){ target.scrollIntoView(); if(target.tagName==='DETAILS') target.open=true; }
    else window.scrollTo(0,0);
  }
  function H(s){const d=document.createElement('textarea');d.innerHTML=s;return d.value;}
  window.addEventListener('hashchange',route); route();
}'''
out = f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hassle-Free Services Preview</title>
<meta name="description" content="Preview of the proposed new website for Hassle-Free Services.">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<style>{css}
.view[hidden]{{display:none}}</style>
<script>if(!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("motion")</script>
{head_ld}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<div class="preview-note">Preview of your new website. Forms aren't connected yet. Items tagged &ldquo;Needs your OK&rdquo; are <a href="#questions">questions for you</a>.</div>
{fix_links(header, "index")}
<main id="main">
{"".join(views)}
</main>
{fix_links(footer, "index")}
<script>{js}
{router}</script>
<script>{chatjs}</script>
</body>
</html>'''
out = re.sub(r' srcset="[^"]*"', '', out)
out = re.sub(r' sizes="[^"]*"', '', out)
out = inline_assets(out)
# skip link must not be hijacked by the router: point it at the main landmark without changing view
out = out.replace('<a class="skip" href="#main">', '<a class="skip" href="#main" onclick="event.preventDefault();document.getElementById(\'main\').focus();" >')
out = out.replace('<main id="main">', '<main id="main" tabindex="-1">')
os.makedirs(os.path.join(ROOT, "preview"), exist_ok=True)
open(os.path.join(ROOT, "preview/index.html"), "w").write(out)
print("preview bytes", len(out))
