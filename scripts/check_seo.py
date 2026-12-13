#!/usr/bin/env python3
"""Check generated SEO invariants after rebuilding the static site."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://zyrostyle.com'


class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.title = ''; self.h1 = 0; self.meta = {}; self.canonical = []; self.json = []; self.links = []; self.mode = ''; self.buf = ''
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title' or tag == 'script' and a.get('type') == 'application/ld+json':
            self.mode = tag; self.buf = ''
        if tag == 'h1': self.h1 += 1
        if tag == 'meta': self.meta[a.get('name') or a.get('property')] = a.get('content')
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical.append(a.get('href'))
        if tag in ('a', 'script', 'img'): self.links.append(a.get('href', a.get('src', '')))
    def handle_data(self, data):
        if self.mode: self.buf += data
    def handle_endtag(self, tag):
        if tag == self.mode:
            if tag == 'title': self.title = self.buf
            else: self.json.append(json.loads(self.buf))
            self.mode = ''


def check():
    titles = []; descriptions = []; urls = set(); pages = list(ROOT.glob('*/index.html')) + [ROOT/'index.html', ROOT/'404.html']
    for file in pages:
        s = file.read_text(); p = Page(); p.feed(s)
        slug = '' if file.parent == ROOT else file.parent.name + '/'
        if file.name == '404.html':
            assert not p.canonical and not p.json and 'noindex' in p.meta['robots'], file
        else:
            assert p.canonical == [BASE + '/' + slug] and p.json, file
            assert 'noindex' not in p.meta.get('robots', '').lower(), file
        assert p.h1 == 1 and p.title and p.meta.get('description'), file
        for prefix in ("og", "twitter"):
            assert p.meta[f"{prefix}:title"] == p.title, file
            assert p.meta[f"{prefix}:description"] == p.meta["description"], file
            assert p.meta[f"{prefix}:image:alt"], file
        assert p.meta["og:image"] == p.meta["twitter:image"], file
        image = urlsplit(p.meta["og:image"])
        assert image.scheme == "https" and image.netloc == urlsplit(BASE).netloc, file
        assert image.path.startswith("/assets/img/social/"), file
        assert (ROOT / image.path.lstrip("/")).is_file(), (file, image.path)
        assert p.meta["og:image:type"] == "image/jpeg", file
        assert (p.meta["og:image:width"], p.meta["og:image:height"]) == ("1200", "630"), file
        assert p.meta["og:type"] in ("website", "article"), file
        assert p.meta.get("og:url") == (p.canonical[0] if p.canonical else None), file
        assert p.meta["twitter:card"] == "summary_large_image", file
        assert 'https://www.zyrostyle.com' not in s, file
        assert 'award-winning' not in s.lower(), file
        assert s.count('js/measurement.js') == 1, file
        if file.name != '404.html':
            assert 30 <= len(p.title) <= 60, (file, 'title length', len(p.title))
            assert len(p.meta['description']) <= 155, (file, 'description length')
        titles.append(p.title); descriptions.append(p.meta['description'])
        if file.name != '404.html': urls.add(p.canonical[0])
        for href in p.links:
            u = urlsplit(href)
            if u.hostname in ('zyrostyle.com', 'www.zyrostyle.com'):
                assert u.hostname == 'zyrostyle.com' and u.scheme != 'http', (file, href)
            if u.netloc and u.hostname != 'zyrostyle.com' or u.scheme and u.scheme not in ('http', 'https'): continue
            if not u.path: continue
            target = ROOT / unquote(u.path.lstrip('/')) if u.path.startswith('/') or u.netloc else file.parent / unquote(u.path)
            if target.is_dir(): target /= 'index.html'
            assert target.exists(), (file, href)
    for image in (ROOT/'assets/img/photos').glob('*.webp'):
        assert image.stat().st_size <= 100_000, (image, 'image over 100 kB')
    assert max(Counter(titles).values()) == 1
    assert max(Counter(descriptions).values()) == 1
    sm = ET.parse(ROOT/'sitemap.xml'); ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    locations = [n.text for n in sm.findall('.//s:loc', ns)]
    assert len(locations) == len(urls) and set(locations) == urls
    for node in sm.findall('.//{http://www.google.com/schemas/sitemap-image/1.1}loc'):
        assert (ROOT / urlsplit(node.text).path.lstrip('/')).is_file(), ('sitemap image missing', node.text)
    assert not sm.findall('.//s:lastmod', ns), 'Do not use build dates as content modification dates'
    assert f'Sitemap: {BASE}/sitemap.xml' in (ROOT/'robots.txt').read_text()
    print(f'Passed SEO checks on {len(pages)} pages and {len(urls)} sitemap URLs')


if __name__ == '__main__': check()
