import io
import os
import re

DOCS = 'docs'
FRONT = re.compile(r'^---\s*$(.*?)^---\s*$', re.S | re.M)

GROUPS = [
    ('Platform', ['Operating Systems', 'Virtualization and Compute',
                  'Containers and Runtimes', 'Cluster Orchestration']),
    ('Infrastructure', ['Networking', 'Security', 'Storage']),
    ('Data', ['Databases', 'Message Brokers']),
    ('Build and Operate', ['Development', 'Infrastructure Automation',
                           'Observability and Monitoring']),
    ('Business', ['Communications', 'Engineering and Business Systems']),
]
GROUPED_PARENT = 'sections/tools/index.md'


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


lines = []
visited = set()


def emit(page, depth):
    if page['path'] in visited:
        return
    visited.add(page['path'])
    pad = ' ' * depth
    kids = sorted(children.get(page['path'], []), key=sort_key)
    if not kids:
        lines.append(f"{pad}- {q(page['title'])}: {q(page['path'])}")
        return
    lines.append(f"{pad}- {q(page['title'])}:")
    lines.append(f"{pad}  - {q(page['path'])}")
    if page['path'] == GROUPED_PARENT:
        grouped = set()
        for name, members in GROUPS:
            present = [k for k in kids if k['title'] in members]
            if not present:
                continue
            lines.append(f"{pad}  - {q(name)}:")
            for kid in present:
                grouped.add(kid['path'])
                emit(kid, depth + 4)
        for kid in kids:
            if kid['path'] not in grouped:
                emit(kid, depth + 2)
    else:
        for kid in kids:
            emit(kid, depth + 2)


for page in sorted([r for r in roots if r['title'] != 'Reference'], key=sort_key):
    emit(page, 2)

config = '''site_name: OSS Handbook
site_url: https://maximokopny.github.io/OSSHandbook/
docs_dir: docs
exclude_docs: |
  _site/
  .jekyll-cache/
theme:
  name: material
  language: en
  custom_dir: overrides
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

print('nav lines:', len(lines))
print('top level:', [l for l in lines if l.startswith('  - ')])
