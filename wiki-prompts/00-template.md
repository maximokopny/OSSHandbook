# Инструкция для ИИ-ассистента: построение self-hosted wiki на GitHub Pages

> **Как использовать:** скопируйте этот файл целиком в новое окно/чат MultiTool и следуйте указаниям. Эта инструкция одиночная — она задаёт общий процесс. Чтобы получить wiki по конкретной теме, объедините этот шаблон с тематической инструкцией (01-криптовалюты, 02-нейросети, 03-дистрибутивы).

## Что вы должны построить

Статическую wiki-энциклопедию на английском языке, собираемую MkDocs + Material for MkDocs, публикуемую на GitHub Pages через GitHub Actions. Структура — четыре класса: **Career** (навыки, роли, уровни), **Theory** (теория/концепции), **Practice** (практические руководства), **Tools** (энциклопедия ПО).

## Ключевые архитектурные решения (проверены на практике)

### Структура репозитория

```
<repo>/
├── mkdocs.yml                 <- конфиг сборки (в КОРНЕ, не в docs/)
├── docs/                      <- docs_dir, только контент
│   ├── index.md               <- главная
│   ├── sections/
│   │   ├── career/index.md    <- лендинг секции Career
│   │   ├── theory/index.md    <- лендинг секции Theory
│   │   ├── practice/index.md  <- лендинг секции Practice
│   │   └── tools/index.md     <- лендинг секции Tools
│   ├── <domain>/
│   │   ├── index.md           <- домен (parent: <Секция>)
│   │   └── <category>/index.md <- категория (parent: <Домен>)
│   ├── guides/, roles/, learning-paths/
│   └── stylesheets/extra.css
├── overrides/partials/        <- правки темы (header, copyright)
├── scripts/gen_nav.py         <- генератор навигации
├── .github/workflows/pages.yml
└── README.md
```

**Критично:** `mkdocs.yml` лежит в корне, в `docs/` нет ни одного конфига сборки. GitHub Pages публикуется из Actions-артефакта, а не «ветка + папка /docs» — иначе MkDocs-конфиг в корне просто проигнорируется.

### Навигация: front matter → nav

Material for MkDocs строит меню из блока `nav:` в `mkdocs.yml`. Руками этот блок не правят: `scripts/gen_nav.py` собирает его из front matter страниц, поэтому единственный источник истины — метаданные.

Как выглядит front matter:

```yaml
---
title: Backend Developer
parent: Learning Paths (what to study)
nav_order: 1
---
```

Правила:

| Что | Как |
|---|---|
| Корень (секция) | `parent` не указывается, `nav_order` задаёт место в верхнем уровне |
| Лендинг секции | `docs/sections/<секция>/index.md` с `has_children: true` — заголовок становится кликабельным, дубля «Theory → Theory» не возникает |
| Вложенная страница | `parent:` — **точное** значение `title:` родителя, иначе страница выпадает из меню |
| Самоссылка | `parent` не должен указывать на саму страницу (иначе рекурсия в генераторе) |
| Порядок | `nav_order` по возрастанию, при равенстве — по алфавиту |

Глубина меню ограничена тремя уровнями. Если структура требует больше, regrouping делается категориями, а не вложенностью.

Проверка после генерации: `python scripts/gen_nav.py` печатает число строк nav и верхний уровень — по ним видно, не съехала ли иерархия.

### Конфиг `mkdocs.yml`

```yaml
site_name: <Название>
site_url: https://<USER>.github.io/<REPO-NAME>/
docs_dir: docs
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
  # генерируется scripts/gen_nav.py — не редактировать вручную
```

`site_url` обязателен и должен содержать имя репозитория: на project-pages сайт живёт по пути `/<REPO-NAME>/`, и без него ломаются ссылки и статика. Папка `site/` (результат сборки) — в `.gitignore`.

### Workflow публикации `.github/workflows/pages.yml`

```yaml
name: pages
on:
  push:
    branches: [main]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
concurrency:
  group: pages
  cancel-in-progress: false
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.x'
      - run: pip install mkdocs-material
      - run: mkdocs build
      - uses: actions/upload-pages-artifact@v3
        with:
          path: site
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

### ⚠️ Кодировка файлов — самое важное правило

**Никогда не используйте `Get-Content`/`Set-Content` на Windows (PowerShell 5.1) без явной кодировки** — это читает/пишет в Windows-1251 и ломает UTF-8 (тире `—`, стрелки `→`, символы рамок диаграмм превращаются в мусор «РІвЂќ»).

**Правило записи всех .md-файлов:**

```powershell
[System.IO.File]::WriteAllText($path, $text, (New-Object System.Text.UTF8Encoding($false)))
```

**И «чтения»:**
```powershell
$text = [System.Text.Encoding]::UTF8.GetString([System.IO.File]::ReadAllBytes($path))
```

- Никаких кириллических строк внутри PowerShell-команд (ломается парсер).
- Для массовых правок front matter (например, переименовать домен) используйте байтовые замены или Write-инструмент, а не `-replace` через Get-Content.
- Результат всегда проверяйте: `[regex]::Matches($text, '[\u0400-\u04FF]{2,}')` должно быть 0 (если контент не содержит легитимной кириллицы).
- В ASCII-диаграммах (код-блоки) используйте только символы `+ - | * /`, а не box-drawing (`─│┌└`) — они рискованны при чтении через консоль.

## Стандартный рабочий процесс

1. **Создайте репозиторий** на GitHub и сразу включите Pages: `Settings → Pages → Build and deployment → Source = GitHub Actions`. Вариант «Deploy from a branch» для этой сборки не подходит.
2. **Инициализируйте структуру**: папки доменов по TOC, `index.md` секций, главная.
3. **Положите в корень `mkdocs.yml`** и `scripts/gen_nav.py` (взять из OSSHandbook), соберите пустой nav.
4. **Наполняйте контент** по тематической инструкции, заполняя `title` / `parent` / `nav_order` в каждой странице.
5. **Проверяйте локально**:
   ```bash
   pip install mkdocs-material
   python scripts/gen_nav.py
   mkdocs serve
   ```
   URL: `http://127.0.0.1:8000/`
6. **Проверяйте целостность** (обязательный чек-лист перед push):
   - `mkdocs build --strict` завершается без ошибок и warning'ов о ссылках;
   - все относительные `.md`-ссылки существуют (сканер битых ссылок в выводе сборки);
   - каждый `parent:` в front matter имеет страницу с точно таким же `title:`;
   - ни одна страница не имеет `parent`, указывающего на саму себя;
   - всё в UTF-8, нет битых фрагментов (см. правило выше);
   - число собранных страниц совпадает с числом `.md` в `docs/`.
7. **Git-команды** (git для Windows уже установлен):
   ```bash
   git config user.name "Observant Jaguar"
   git config user.email "m.a.okopny@gmail.com"
   git add -A
   git commit -m "msg"
   git push origin main
   ```

## Итоговая проверка на GitHub Pages

- После push workflow `pages` собирает сайт (1–2 минуты). URL: `https://<USER>.github.io/<REPO-NAME>/`.
- Проверьте: главная рендерится с темой, навигация раскрывается (секции → домены → категории), ни одна страница не отдаёт 404.
- Проверьте отсутствие битой кодировки на HTML-странице (поиск `�` или кириллических «РІ» в английском контенте).
- Если деплой упал с ошибкой про Pages, почти всегда причина одна: Source в настройках Pages всё ещё «Deploy from a branch».
