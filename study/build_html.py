"""Render the study Markdown into offline HTML using the JupyterLab environment."""

from html import escape
from pathlib import Path
import re

from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer


STUDY = Path(__file__).resolve().parent
CHAPTER_ROW = re.compile(
    r"\| (\d{2})\. (.*?) \| \[개념\]\(([^)]+)\) \| \[실습\]\(([^)]+)\) \| (.*?) \|"
)


def highlight_code(source, language, _attributes):
    if language == "python":
        return highlight(source, PythonLexer(), HtmlFormatter(nowrap=True))
    return escape(source)


def page_url(markdown_path):
    if markdown_path == "README.md" or markdown_path.endswith("/README.md"):
        return markdown_path.removesuffix("README.md") + "index.html"
    return markdown_path.removesuffix(".md") + ".html"


def local_links(body):
    return re.sub(r'href="((?![a-z]+:)[^"]+\.md)"',
                  lambda match: f'href="{page_url(match[1])}"', body)


def chapter_cards(chapters):
    cards = []
    for number, name, concept, practice, duration in chapters:
        cards.append(f'''<li class="chapter-card">
  <div class="chapter-card-meta"><span>{number}</span><span>{escape(duration)}</span></div>
  <h3>{escape(name)}</h3>
  <div class="chapter-actions">
    <a href="{page_url(concept)}">개념<span class="sr-only"> · {escape(name)}</span></a>
    <a href="{page_url(practice)}">실습<span class="sr-only"> · {escape(name)}</span></a>
  </div>
</li>''')
    return '<ul class="chapter-grid">' + "\n".join(cards) + "</ul>"


def sidebar(chapters, current, kind):
    items = []
    for number, name, concept, practice, _duration in chapters:
        source = practice if kind == "practice" else concept
        selected = ' aria-current="page"' if current == number else ""
        items.append(f'<li><a href="../{page_url(source)}"{selected}>'
                     f'<span>{number}</span>{escape(name)}</a></li>')
    return ('<aside class="sidebar"><nav aria-label="챕터"><p class="sidebar-label">챕터</p><ol>'
            + "\n".join(items) + '</ol></nav></aside>')


def render():
    markdown = MarkdownIt("commonmark", {"highlight": highlight_code}).enable("table")
    chapters = CHAPTER_ROW.findall((STUDY / "README.md").read_text(encoding="utf-8"))
    if not chapters:
        raise ValueError("The study README contains no chapter rows")

    for source in sorted(STUDY.rglob("*.md")):
        raw = source.read_text(encoding="utf-8")
        title = raw.splitlines()[0].removeprefix("# ")
        fragments = raw.split("\n\n", 2)
        is_index = source.name == "README.md"
        prefix = "" if source.parent == STUDY else "../"
        side = ""
        if is_index:
            layout = "overview"
            body = local_links(markdown.render(raw))
            hero, body = body.split("<h2>챕터 목차</h2>", 1)
            body = body.split("</table>", 1)[1]
            body = f'''<section class="overview-hero">
{hero}
<a class="primary-link" href="01-python-pandas/concept.html#day-01-review">1일차 복습 보기 <span aria-hidden="true">↗</span></a>
</section>
<section class="overview-chapters" aria-labelledby="chapter-title">
<h2 id="chapter-title">챕터 목차</h2>
{chapter_cards(chapters)}
</section>
<div class="overview-details">{body}</div>'''
        elif source.parent == STUDY:
            layout = "lesson reference"
            note = local_links(markdown.render(raw.partition("\n\n")[2]))
            body = f'''<header class="lesson-header">
  <h1>{escape(title)}</h1>
</header>
<div class="lesson-content">{note}</div>'''
        else:
            layout = "lesson"
            number = source.parent.name.split("-", 1)[0]
            kind = source.stem
            alternate = "practice" if kind == "concept" else "concept"
            current_label = "개념" if kind == "concept" else "실습"
            alt_label = "실습" if kind == "concept" else "개념"
            side = sidebar(chapters, number, kind)
            body = local_links(markdown.render(fragments[2]))
            body = body.replace("<h2>1일차 대화 복습</h2>", '<h2 id="day-01-review">1일차 대화 복습</h2>')
            extra = ""
            if number == "01" and kind == "concept":
                extra = '\n    <a class="review-link" href="#day-01-review">1일차 대화 복습 ↓</a>'
            nav = local_links(markdown.renderInline(fragments[1]))
            body = f'''<header class="lesson-header">
  <p class="lesson-section">챕터 {number} <span>·</span> {current_label}</p>
  <h1>{escape(title.split(". ", 1)[1].rsplit(" · ", 1)[0])}</h1>
  <nav class="lesson-tabs" aria-label="학습 자료 유형">
    <a aria-current="page" href="{kind}.html">{current_label}</a>
    <a href="{alternate}.html">{alt_label}</a>{extra}
  </nav>
</header>
<div class="lesson-content">{body}</div>
<nav class="lesson-footer" aria-label="챕터 이동">{nav}</nav>'''
        body = body.replace("<table>", '<div class="table-scroll" tabindex="0"><table>')
        body = body.replace("</table>", "</table></div>")
        body = body.replace('<blockquote>\n<p><strong>약속 · ',
                            '<blockquote class="convention">\n<p><strong>약속 · ')
        page = f'''<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <link rel="icon" href="data:,">
  <link rel="stylesheet" href="{prefix}style.css">
</head>
<body>
  <a class="skip-link" href="#main">본문 바로가기</a>
  <header class="masthead">
    <div class="masthead-inner">
      <a class="brand" href="{prefix}index.html"><span class="brand-mark" aria-hidden="true">A</span>AICE Associate</a>
      <nav aria-label="교재">
        <a href="{prefix}index.html">목차</a>
        <a href="{source.name}">Markdown</a>
      </nav>
    </div>
  </header>
  <div class="page-grid {layout}">
{side}
    <main id="main" tabindex="-1">
{body}
    </main>
  </div>
</body>
</html>
'''
        source.with_name(page_url(source.name)).write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    render()
