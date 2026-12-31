"""Refresh the profile from GitHub GraphQL. Run with GITHUB_TOKEN set."""
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
START, END = '<!-- activity:start -->', '<!-- activity:end -->'
QUERY = """
query($login: String!) {
  user(login: $login) {
    pinnedItems(first: 6, types: [REPOSITORY]) {
      nodes { ... on Repository { ...project } }
    }
    repositories(first: 20, privacy: PUBLIC, ownerAffiliations: [OWNER],
                 isFork: false, orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes { ...project }
    }
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { contributionCount date } } }
    }
  }
}
fragment project on Repository {
  nameWithOwner url isPrivate isArchived primaryLanguage { name }
}
"""


def fetch(login):
    body = json.dumps({'query': QUERY, 'variables': {'login': login}})
    request = Request('https://api.github.com/graphql', data=body.encode(), headers={
        'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN'],
        'Content-Type': 'application/json',
    })
    with urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get('errors') or not payload.get('data', {}).get('user'):
        raise RuntimeError('Cannot read GitHub profile. Keeping previous snapshot.')
    return payload['data']['user']


def chart(counts, theme):
    """Render one stepped column per week, with the newest week at right."""
    low, high = ('45366b', '77e4db') if theme == 'dark' else ('e3daf5', '106b79')
    peak = max(1, max(counts))
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="72" '
             'viewBox="0 0 720 72" role="img" aria-label="Weekly contributions">',
             f'  <title>Contributions by week: {", ".join(map(str, counts))}</title>']
    for i, count in enumerate(counts):
        levels = max(1, round(10 * count / peak)) if count else 0
        for row in range(10):
            color = high if row < levels else low
            parts.append(f'  <rect x="{i*30+2}" y="{64-row*7}" width="26" '
                         f'height="5" rx="1" fill="#{color}"/>')
    return '\n'.join(parts + ['</svg>', ''])


def render(user, login):
    lines = []
    for key in ('pinnedItems', 'repositories'):
        for repo in user[key]['nodes']:
            if not repo or repo['isPrivate'] or repo['isArchived']:
                continue
            name = repo['nameWithOwner']
            if name.lower() == f'{login}/{login}'.lower():
                continue
            language = (repo['primaryLanguage'] or {}).get('name')
            suffix = f' · {language}' if language else ''
            lines.append(f"- [{name}]({repo['url']}){suffix}")
            if len(lines) == 3:
                break
        if lines:
            break
    lines.extend(['', f'[Browse my repositories](https://github.com/{login}?tab=repositories)'])
    weeks = user['contributionsCollection']['contributionCalendar']['weeks'][-24:]
    counts = [sum(d['contributionCount'] for d in w['contributionDays']) for w in weeks]
    if len(counts) != 24 or not sum(counts):
        return '\n'.join(lines).strip(), {}
    first = weeks[0]['contributionDays'][0]['date']
    last = weeks[-1]['contributionDays'][-1]['date']
    lines.extend(['', '### GitHub activity', '',
                  f'**{sum(counts):,} contributions** · {first} to {last}', '',
                  '<div align="center">', '<picture>',
                  '  <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg" />',
                  '  <source media="(prefers-color-scheme: light)" srcset="./assets/activity-light.svg" />',
                  '  <img alt="Weekly contributions, oldest to newest, including the current week" src="./assets/activity-dark.svg" width="100%" />',
                  '</picture>', '</div>'])
    assets = {f'activity-{t}.svg': chart(counts, t) for t in ('dark', 'light')}
    return '\n'.join(lines), assets


def update(root, user, login):
    readme = root / 'README.md'
    source = readme.read_text()
    if source.count(START) != 1 or source.count(END) != 1 or source.index(END) < source.index(START):
        raise ValueError('Expected one activity block')
    content, assets = render(user, login)
    for name, svg in assets.items():
        (root / 'assets' / name).write_text(svg)
    readme.write_text(source.split(START)[0] + START + '\n' + content + '\n' +
                      END + source.split(END)[1])


if __name__ == '__main__':
    owner = os.environ.get('GITHUB_REPOSITORY_OWNER', 'Falsigo')
    update(ROOT, fetch(owner), owner)
