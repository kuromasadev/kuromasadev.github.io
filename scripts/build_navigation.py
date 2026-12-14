"""Rebuild the static project sidebar after editing content/projects.json.

Run from any directory with Python 3. No third-party packages are required.
The sidebar is ordinary HTML and remains usable with JavaScript disabled.
"""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json
import re

ROOT = Path(__file__).resolve().parents[1]
GROUPS = json.loads((ROOT / 'content/projects.json').read_text(encoding='utf-8'))
START = '<!-- project-navigation:start -->'
END = '<!-- project-navigation:end -->'


def navigation(page):
    relative = page.relative_to(ROOT).as_posix()
    prefix = '../' * (len(page.relative_to(ROOT).parts) - 1)
    group = next((g for g in GROUPS if relative == g['path'] or page.stem in g['projects']), None)

    def link(target, label, current='page'):
        active = f' aria-current="{current}"' if relative == target else ''
        if current == 'location' and group and target == group['path']:
            active = ' aria-current="location"'
        return f'<a href="{prefix}{quote(target, safe="/")}"{active}>{escape(label)}</a>'

    sections = '\n        '.join(link(g['path'], g['name'], 'location') for g in GROUPS)
    projects = group['projects'] if group else [title for g in GROUPS for title in g['projects']]
    items = '\n        '.join('<li>' + link(f'Pages/cards/{title}.html', title) + '</li>' for title in projects)
    heading = 'Projects / ' + group['name'] if group else 'All projects'
    return f'''{START}
  <aside class="project-sidebar" aria-label="Portfolio navigation">
    {link('index.html', 'alberto rafael ponce').replace('<a ', '<a class="site-name" ', 1)}
    <p class="site-tagline">Urban planner &amp; analyst.<br>Community and world builder.</p>
    <nav class="section-nav" aria-label="Portfolio sections">
        {sections}
    </nav>
    <nav aria-labelledby="sidebar-projects-title">
      <h2 class="sidebar-heading" id="sidebar-projects-title">{heading}</h2>
      <ul class="project-list">
        {items}
      </ul>
    </nav>
    <nav class="sidebar-footer" aria-label="About and social links">
      {link('Pages/Hello World.html', 'About')}
      <a href="https://github.com/kuromasadev">GitHub</a>
      <a href="https://www.linkedin.com/in/albrponce/">LinkedIn</a>
    </nav>
  </aside>
  {END}'''


if __name__ == '__main__':
    count = 0
    for page in sorted(ROOT.rglob('*.html')):
        text = page.read_text(encoding='utf-8')
        if START not in text:
            continue
        text = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: navigation(page), text, flags=re.S)
        page.write_text(text, encoding='utf-8', newline='\n')
        count += 1
    print(f'Updated project navigation on {count} pages.')
