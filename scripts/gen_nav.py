import io
import os
import re
import sys

DOCS = 'docs'
FRONT = re.compile(r'^---\s*$(.*?)^---\s*$', re.S | re.M)


def meta(path):
    with io.open(path, encoding='utf-8') as f:
        text = f.read()
    m = FRONT.search(text)
    block = m.group(1) if m else ''
    title = re.search(r'(?m)^title:\s*(.+)$', block)
    parent = re.search(r'(?m)^parent:\s*(.+)$', block)
    order = re.search(r'(?m)^nav_order:\s*(\d+)', block)
    clean = lambda s: s.group(1).strip().strip('"').strip("'") if s else ''
    return {
        'title': clean(title),
        'parent': clean(parent),
        'order': int(order.group(1)) if order else 999,
    }


pages = {}
for root, dirs, files in os.walk(DOCS):
    for name in files:
        if not name.endswith('.md'):
            continue
        full = os.path.join(root, name)
        rel = os.path.relpath(full, DOCS).replace('\\', '/')
        if rel.startswith('_site') or '.jekyll-cache' in rel:
            continue
        info = meta(full)
        info['path'] = rel
        info['dir'] = os.path.dirname(rel)
        info['is_index'] = os.path.basename(rel) == 'index.md'
        info['title'] = info['title'] or os.path.splitext(name)[0]
        pages[rel] = info

by_title = {}
for rel, info in pages.items():
    by_title.setdefault(info['title'], []).append(info)


def pick_parent(child, title):
    candidates = [c for c in by_title.get(title, []) if c['path'] != child['path']]
    if not candidates:
        return None
    candidates.sort(key=lambda c: (not c['is_index'], len(c['dir'])))
    same = [c for c in candidates if c['dir'] == child['dir']]
    if same:
        return same[0]
    prefix = [c for c in candidates if c['dir'] and child['dir'].startswith(c['dir'] + '/')]
    if prefix:
        return sorted(prefix, key=lambda c: -len(c['dir']))[0]
    return candidates[0]


children = {}
roots = []
seen_edges = set()
for rel, info in pages.items():
    if rel == 'index.md':
        continue
    target = None
    if info['parent']:
        target = pick_parent(info, info['parent'])
    if target and target['path'] != rel:
        key = (target['path'], rel)
        if key not in seen_edges:
            seen_edges.add(key)
            children.setdefault(target['path'], []).append(info)
    else:
        roots.append(info)

sort_key = lambda p: (p['order'], p['title'].lower())


def q(s):
    return "'" + str(s).replace("'", "''") + "'"


lines = ['  - Home: index.md']
visited = set()


def emit(page, depth):
    if page['path'] in visited:
        return
    visited.add(page['path'])
    pad = ' ' * depth
    kids = sorted(children.get(page['path'], []), key=sort_key)
    if kids:
        lines.append(f"{pad}- {q(page['title'])}:")
        lines.append(f"{pad}  - {q(page['path'])}")
        for kid in kids:
            emit(kid, depth + 2)
    else:
        lines.append(f"{pad}- {q(page['title'])}: {q(page['path'])}")


for page in sorted(roots, key=sort_key):
    emit(page, 2)

orphans = [p['path'] for p in pages.values() if p['path'] != 'index.md' and p['path'] not in visited]

config = '''site_name: OSS Handbook
site_url: https://maximokopny.github.io/OSSHandbook/
docs_dir: docs
exclude_docs: |
  _site/
  .jekyll-cache/
theme:
  name: material
  language: en
  features:
    - navigation.indexes
    - navigation.top
    - navigation.tracking
    - search.suggest
    - search.highlight
    - content.code.copy
markdown_extensions:
  - admonition
  - tables
  - toc:
      permalink: true
plugins:
  - search
extra_css:
  - stylesheets/extra.css
nav:
''' + '\n'.join(lines) + '\n'

with io.open('mkdocs.yml', 'w', encoding='utf-8', newline='\n') as f:
    f.write(config)

print('pages:', len(pages))
print('roots:', len(roots))
print('nav lines:', len(lines))
print('orphans:', len(orphans))
for o in orphans[:10]:
    print('  ', o)
