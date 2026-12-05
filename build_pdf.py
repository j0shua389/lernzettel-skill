"""Render a Lernzettel markdown file to an A4 PDF for GoodNotes/Notability.

Usage: python build_pdf.py <lernzettel.md> [--lang de|en|fr|es] [--aids "FS,Buch"] [--narrow] [--out file.pdf]

- ```latex blocks are typeset with KaTeX (the Docs PDF export prints them as raw TeX).
- <details><summary>Q</summary> answer </details> blocks: the question stays in place,
  the answer moves to a solutions section at the end, so the PDF works for active recall.
- Paragraphs starting with a bold label (Merke:, Fehlerfalle:, ...) become coloured boxes.
- ![caption](C:/path/img.png) local images are embedded; ![caption|60](...) sets the width to 60%.
- Code blocks over 30 lines are set in two columns. --narrow uses 10 mm margins.
- Prints the page count, so a page limit can be checked.
- Source tags like [Notizen 12.11.] or [Buch S. 204] are set small and grey; tags that start with an
  allowed exam aid (--aids, e.g. "FS,Buch") are teal, so they read as "look it up there".
Works offline: marked and KaTeX are bundled in vendor/. Prints with Edge, Chrome or Chromium if one is
installed, otherwise with Playwright (pip install playwright; playwright install chromium).
"""
import argparse, base64, glob, json, mimetypes, os, re, shutil, subprocess, sys, tempfile

p = argparse.ArgumentParser()
p.add_argument("md")
p.add_argument("--lang", default="de")
p.add_argument("--aids", default="", help="comma list of allowed exam aids, e.g. FS,Buch")
p.add_argument("--narrow", action="store_true", help="10 mm margins instead of a notes margin")
p.add_argument("--out")
a = p.parse_args()

md = open(a.md, encoding="utf-8").read()
base = os.path.dirname(os.path.abspath(a.md))


def embed(m):
    alt, src = m.group(1), m.group(2)
    w = re.match(r"(.*)\|(\d{1,3})$", alt)
    path = src if os.path.isabs(src) else os.path.join(base, src)
    if not os.path.isfile(path):
        return m.group(0)
    mime = mimetypes.guess_type(path)[0] or "image/png"
    data = base64.b64encode(open(path, "rb").read()).decode()
    if w:  # ![Titel|60](...) -> 60 % of the text width
        t = w.group(1).replace('"', "&quot;")
        return f'<img src="data:{mime};base64,{data}" alt="{t}" title="{t}" style="width:{w.group(2)}%">'
    return f"![{alt}](data:{mime};base64,{data})"


md = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", embed, md)
title = next((l[2:].strip() for l in md.splitlines() if l.startswith("# ")), "Lernzettel")
sol_title = {"de": "Lösungen", "en": "Answers", "fr": "Solutions", "es": "Soluciones"}.get(a.lang, "Lösungen")

vendor = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor")


def read_vendor(name):
    return open(os.path.join(vendor, name), encoding="utf-8").read()


def font_uri(m):
    data = base64.b64encode(open(os.path.join(vendor, "fonts", m.group(1)), "rb").read()).decode()
    return f"url(data:font/woff2;base64,{data})"


# Everything is inlined so the page needs no network and no file:// font access (blocked by CORS).
css = re.sub(r"url\(fonts/([^)]+\.woff2)\)", font_uri, read_vendor("katex.min.css"))
js = (read_vendor("katex.min.js") + "\n" + read_vendor("marked.min.js")).replace("</script", "<\\/script")
assets = f"<style>{css}</style>\n<script>{js}</script>"

html = """<!DOCTYPE html><html lang="%(lang)s"><head><meta charset="utf-8"><title>%(title)s</title>
%(assets)s
<style>
@page { size: A4; margin: %(margin)s; @bottom-right { content: counter(page) " / " counter(pages); font: 9pt system-ui; color: #888; } }
/* text width = 210mm minus left/right margin: measure on screen at the printed width */
body { margin: 0; } #c { width: %(width)s; }
pre { font-size: 8.5pt; line-height: 1.35; background: #f6f7fa; padding: 4pt 6pt; border-radius: 4pt; white-space: pre-wrap; }
pre.cols { column-count: 2; column-gap: 6mm; column-rule: 0.5pt solid #d0d0d6; font-size: 8pt; }
body { font: 10.5pt/1.5 "Segoe UI", system-ui, "Noto Sans", "DejaVu Sans", sans-serif; color: #1d1d1f; }
h1 { font-size: 20pt; margin: 0 0 4pt; } h2 { font-size: 14pt; margin: 18pt 0 6pt; padding-bottom: 2pt; border-bottom: 1.5pt solid #3b6fd8; break-after: avoid; }
h3 { font-size: 11.5pt; margin: 12pt 0 4pt; break-after: avoid; }
p, li { margin: 3pt 0; } ul, ol { padding-left: 16pt; } ul > li { list-style-type: "–  "; }
table { border-collapse: collapse; width: 100%%; margin: 6pt 0; font-size: 9.5pt; } tr { break-inside: avoid; }
th, td { border: 0.6pt solid #c8c8cc; padding: 3pt 5pt; text-align: left; vertical-align: top; } th { background: #eef2fb; }
.math { margin: 6pt 0; padding: 4pt 8pt; background: #f6f7fa; border-radius: 4pt; overflow: hidden; break-inside: avoid; }
.katex-display { margin: 2pt 0; } .katex { font-size: 1.05em; }
blockquote { margin: 6pt 0; padding: 4pt 10pt; border-left: 2pt solid #999; color: #333; }
img { max-width: 100%%; break-inside: avoid; }
.box { padding: 4pt 8pt; border-radius: 4pt; border-left: 3pt solid; break-inside: avoid; }
.merke { background: #eaf1fd; border-color: #3b6fd8; } .lehrer { background: #f3ecfb; border-color: #8a4fd0; }
.formul { background: #eaf7ee; border-color: #2e9e5b; } .falle { background: #fdeeee; border-color: #d64545; }
.buch { background: #fdf6d8; border-color: #d9a400; } .extra { background: #f4f4f6; border-color: #9a9aa3; color: #444; }
strong.lab { padding: 0 2pt; border-radius: 2pt; } .mark { padding: 0 2pt; border-radius: 2pt; font-size: 0.92em; }
strong.lab.merke, .mark.merke { background: #d4e3fb; } strong.lab.lehrer, .mark.lehrer { background: #e6d8f7; }
strong.lab.formul, .mark.formul { background: #d3efdc; } strong.lab.falle, .mark.falle { background: #f9d6d6; }
strong.lab.buch, .mark.buch { background: #f8e9a8; } strong.lab.extra, .mark.extra { background: #e4e4e8; }
.src { color: #8a8a90; font-size: 0.82em; white-space: nowrap; } .src.aid { color: #0f8a8a; font-weight: 600; }
.q { margin: 3pt 0; } .q .ref { color: #888; font-size: 9pt; }
.sol { margin: 4pt 0 8pt; break-inside: avoid; } .sol-h { font-weight: 600; }
li input[type=checkbox] { margin-right: 5pt; } li:has(> input[type=checkbox]), li:has(> p > input[type=checkbox]) { list-style: none; margin-left: -14pt; }
</style></head><body><main id="c"></main>
<script id="src" type="application/json">%(src)s</script>
<script>
const md = JSON.parse(document.getElementById('src').textContent);
const c = document.getElementById('c');
c.innerHTML = marked.parse(md);
c.querySelectorAll('code.language-latex').forEach(code => {
  const d = document.createElement('div'); d.className = 'math';
  katex.render(code.textContent, d, {displayMode: true, throwOnError: false});
  code.closest('pre').replaceWith(d);
});
const labels = [
  [/^(Merke|Remember|À retenir|Recuerda)\\b/, 'merke'],
  [/^(Lehrerhinweis|Teacher's note|Remarque du prof|Nota del profesor)\\b/, 'lehrer'],
  [/^(Klausur-Formulierung|Exam phrases?|Formulation|Expresión útil)\\b/, 'formul'],
  [/^(Fehlerfalle|Trap|Piège|Trampa)\\b/, 'falle'],
  [/^(Nur im Buch|Book only|Seulement dans le manuel|Solo en el libro)\\b/, 'buch'],
  [/^(Zusatzwissen|Extra knowledge|Pour aller plus loin|Información extra)\\b/, 'extra']];
const kind = t => (labels.find(([re]) => re.test(t.trim())) || [])[1];
c.querySelectorAll('strong').forEach(s => {
  const k = kind(s.textContent); if (!k) return;
  s.classList.add('lab', k);
  const p = s.parentElement;
  if (p.tagName === 'P' && p.firstChild === s && p.textContent.trim() !== s.textContent.trim() && !p.closest('li, td, th')) p.classList.add('box', k);
});
const marks = {'(nur Buch)': 'buch', '(book only)': 'buch', '(manuel)': 'buch', '(solo libro)': 'buch',
               '(Zusatz)': 'extra', '(extra)': 'extra', '(en plus)': 'extra'};
const walker = document.createTreeWalker(c, NodeFilter.SHOW_TEXT); const hits = [];
while (walker.nextNode()) if (Object.keys(marks).some(m => walker.currentNode.nodeValue.includes(m))) hits.push(walker.currentNode);
hits.forEach(n => { const span = document.createElement('span');
  span.innerHTML = n.nodeValue.replace(/[&<]/g, ch => ch === '&' ? '&amp;' : '&lt;')
    .replace(/\\((nur Buch|book only|manuel|solo libro|Zusatz|extra|en plus)\\)/g, m => `<span class="mark ${marks[m]}">${m}</span>`);
  n.replaceWith(span); });
const aids = %(aids)s.map(t => t.toLowerCase());
const tw = document.createTreeWalker(c, NodeFilter.SHOW_TEXT, {acceptNode: n =>
  n.parentElement.closest('.katex, code, pre') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT});
const tagRe = /\\[(?=[A-Za-zÄÖÜäöüÀ-ÿ])[^\\[\\]\\n]{1,40}\\]/g; const tagged = [];
while (tw.nextNode()) if (tw.currentNode.nodeValue.search(tagRe) >= 0) tagged.push(tw.currentNode);
tagged.forEach(n => { const span = document.createElement('span');
  span.innerHTML = n.nodeValue.replace(/[&<]/g, ch => ch === '&' ? '&amp;' : '&lt;').replace(tagRe, m => {
    const t = m.slice(1, -1).toLowerCase();
    return `<span class="src${aids.some(x => t.startsWith(x)) ? ' aid' : ''}">${m}</span>`; });
  n.replaceWith(span); });
const sols = [];
let section = '';
c.querySelectorAll('h2, details').forEach(el => {
  if (el.tagName === 'H2') { section = el.textContent; return; }
  const sum = el.querySelector('summary'); const q = sum ? sum.innerHTML : '';
  if (sum) sum.remove();
  const n = sols.length + 1;
  sols.push(`<div class="sol"><div class="sol-h">${n}. ${section} · ${q}</div>${el.innerHTML}</div>`);
  const li = el.closest('li'), node = li && li.children.length === 1 ? li : el;
  // "Lösung 1" toggles only hide an answer: drop them; a real question stays in place.
  if (/^(Lösung|Musterlösung|Solution|Model answer|Answer|Corrigé)\\b/i.test(sum ? sum.textContent : '')) { node.remove(); return; }
  const div = document.createElement('div'); div.className = 'q';
  div.innerHTML = `${q} <span class="ref">→ ${n}</span>`;
  node.replaceWith(div);
});
if (sols.length) c.insertAdjacentHTML('beforeend', `<h2 style="break-before: page">%(sol)s</h2>` + sols.join(''));
c.querySelectorAll('pre').forEach(pre => { if (pre.textContent.split('\\n').length > 30) pre.classList.add('cols'); });
// Shrink display formulas that would run past the margin.
document.fonts.ready.then(() => {
  c.querySelectorAll('.math').forEach(m => {
    const k = m.querySelector('.katex-display > .katex') || m.firstElementChild; if (!k) return;
    const avail = m.clientWidth - 16, w = k.scrollWidth;
    if (w > avail) k.style.fontSize = (1.05 * avail / w).toFixed(3) + 'em';
  });
  document.title = 'ready';
});
</script></body></html>""" % {"lang": a.lang, "title": title, "sol": sol_title, "assets": assets,
                              "margin": "10mm 10mm 12mm 10mm" if a.narrow else "14mm 24mm 16mm 16mm",
                              "width": "190mm" if a.narrow else "170mm",
                              "aids": json.dumps([x.strip() for x in a.aids.split(",") if x.strip()]),
                              "src": json.dumps(md).replace("</", "<\\/")}

out = a.out or os.path.splitext(os.path.abspath(a.md))[0] + ".pdf"
tmp = os.path.join(tempfile.gettempdir(), "lernzettel_print.html")
open(tmp, "w", encoding="utf-8").write(html)
browsers = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
browsers += [shutil.which(n) for n in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "msedge")]
# Playwright's own Chromium, if installed (e.g. in cloud sandboxes).
browsers += sorted(glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium*/chrome-linux*/chrome")), reverse=True)
exe = next((b for b in browsers if b and os.path.isfile(b)), None)
if os.path.isfile(out):
    os.remove(out)
if exe:
    subprocess.run([exe, "--headless", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
                    "--virtual-time-budget=20000", f"--print-to-pdf={out}", "file:///" + tmp.replace("\\", "/").lstrip("/")],
                   check=True, capture_output=True)
else:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("No Edge/Chrome/Chromium found. Install one, or: pip install playwright && playwright install chromium")
    with sync_playwright() as pw:
        b = pw.chromium.launch(args=["--no-sandbox"])
        page = b.new_page()
        page.goto("file:///" + tmp.replace("\\", "/").lstrip("/"))
        page.wait_for_function("document.title === 'ready'", timeout=30000)
        page.pdf(path=out, prefer_css_page_size=True, print_background=True)
        b.close()
with open(out, "rb") as f:
    pdf = f.read()
assert pdf[:5] == b"%PDF-", "PDF not written"
print(out)
print("Seiten:", len(re.findall(rb"/Type\s*/Page\b", pdf)))
