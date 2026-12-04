"""Build a public-only GitHub Pages artifact from the reviewed portfolio."""
from pathlib import Path
import shutil
import subprocess
import sys
from html import escape
from urllib.parse import urlsplit, unquote
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / 'dist'
subprocess.run([sys.executable, str(ROOT / 'scripts/build_blog.py')], check=True)
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for name in ('index.html', 'styles.css', 'blog.js', 'rws-logo.svg', 'favicon.ico'):
    shutil.copy2(ROOT / name, OUT / name)
for name in ('assets', 'blog', 'posts'):
    shutil.copytree(ROOT / name, OUT / name)
(OUT / 'CNAME').write_text('www.robertszarek.com\n')
(OUT / '.nojekyll').touch()

# Retain useful old landing-page routes without duplicating portfolio content.
for route, destination in {
    'experience': '/#experience',
    'gallery': '/blog/',
    'projects/scorify': '/#projects',
}.items():
    target = OUT / route
    target.mkdir(parents=True, exist_ok=True)
    (target / 'index.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Robert W. Szarek</title><meta http-equiv="refresh" content="0;url={destination}"><link rel="canonical" href="https://www.robertszarek.com{destination}"><p><a href="{destination}">Continue to Robert Szarek’s website</a></p></html>')

home = (OUT / 'index.html').read_text()
head, tail = home.split('<main>', 1)
_, tail = tail.split('</main>', 1)
not_found = '<main class="blog-heading"><h1>Page not found</h1><p><a href="/">Return home</a> or <a href="/blog/">browse the blog</a>.</p></main>'
page = BeautifulSoup(head + not_found + tail, 'html.parser')
page.title.string = 'Page not found — Robert W. Szarek'
for tag in page.find_all(['a', 'link', 'script', 'img']):
    attribute = 'href' if tag.name in ('a', 'link') else 'src'
    value = tag.get(attribute)
    if value and not urlsplit(value).scheme and not value.startswith('/'):
        tag[attribute] = '/' + value
(OUT / '404.html').write_text(str(page))

errors = []
for path in OUT.rglob('*.html'):
    soup = BeautifulSoup(path.read_text(), 'html.parser')
    for tag in soup.find_all(['a', 'img', 'link', 'script']):
        url = tag.get('src') or tag.get('href', '')
        parts = urlsplit(url)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        target = (OUT / unquote(parts.path).lstrip('/')) if parts.path.startswith('/') else path.parent / unquote(parts.path)
        if not target.exists():
            errors.append(f'{path.relative_to(OUT)}: {url}')
        elif parts.fragment and tag.name == 'a':
            doc = target / 'index.html' if target.is_dir() else target
            if doc.suffix == '.html' and not BeautifulSoup(doc.read_text(), 'html.parser').find(id=parts.fragment):
                errors.append(f'{path.relative_to(OUT)}: missing anchor {url}')
if errors:
    raise RuntimeError('\n'.join(errors))
for private in ('content', 'scripts', 'README.md', '.git'):
    assert not (OUT / private).exists(), private
print(f'Public artifact ready: {OUT} ({sum(p.is_file() for p in OUT.rglob("*"))} files). All local links, images, scripts, and anchors verified.')
