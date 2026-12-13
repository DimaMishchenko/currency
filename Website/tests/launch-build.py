from html.parser import HTMLParser
from pathlib import Path
import json
import re
import shutil
import subprocess
import tempfile


class Page(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.store_links = []
        self.scripts = []
        self.badges = []
        self.feed(markup)

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if tag == 'a' and 'app-store-link' in attributes.get('class', '').split():
            self.store_links.append(attributes)
        if tag == 'script' and 'src' in attributes:
            self.scripts.append(attributes)
        if tag == 'img' and 'app-store-badge.svg' in attributes.get('src', ''):
            self.badges.append(attributes)


root = Path(__file__).resolve().parents[1]
locales = json.loads((root / 'locales/manifest.json').read_text())
store_url = 'https://apps.apple.com/app/id6816213577'
beacon = 'https://static.cloudflareinsights.com/beacon.min.js'

with tempfile.TemporaryDirectory(prefix='currency-launch-') as directory:
    temporary = Path(directory)
    source = temporary / 'Website'
    source.mkdir()
    for name in ['scripts', 'locales', 'index.html', 'support', 'privacy', 'terms']:
        original = root / name
        if original.is_dir():
            shutil.copytree(original, source / name)
        else:
            shutil.copy2(original, source / name)
    for badge in (root / 'assets').rglob('app-store-badge.svg'):
        target = source / badge.relative_to(root)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(badge, target)
    (source / 'tests').mkdir()
    (source / 'tests/private.js').write_text('PRIVATE SOURCE MUST NOT BE PUBLISHED')
    (temporary / 'Documentation').mkdir()
    for name in ['PrivacyPolicy.md', 'TermsOfUse.md']:
        shutil.copy2(root.parent / 'Documentation' / name, temporary / 'Documentation' / name)

    for production in [False, True]:
        for base in ['https://currency.dimasike.com/', 'https://example.org/project/']:
            output = temporary / ('production' if production else 'preview') / ('project' if '/project/' in base else 'root')
            command = ['python3', str(source / 'scripts/build.py'), '--output', str(output), '--base-url', base]
            if production:
                command.append('--production')
            output.mkdir(parents=True, exist_ok=True)
            for name in ['waitlist.js', 'waitlist.css']:
                (output / name).write_text('retired signup asset')
            subprocess.run(command, check=True)
            for name in ['scripts', 'tests', 'locales', 'README.md', 'launch.json', 'waitlist-worker', 'waitlist.js', 'waitlist.css']:
                assert not (output / name).exists(), name
            assert len(list(output.rglob('*.html'))) == 30
            for locale in locales:
                page = (output / locale['path'] / 'index.html').read_text()
                parsed = Page(page)
                assert len(parsed.store_links) == 3, locale['locale']
                assert len(parsed.badges) == 3, locale['locale']
                for link in parsed.store_links:
                    assert link['href'] == store_url, locale['locale']
                    assert not any(key.startswith('on') for key in link), locale['locale']
                for badge in parsed.badges:
                    badge_path = badge['src'].removeprefix('/project/').lstrip('/')
                    assert (output / badge_path).read_bytes() == (root / badge_path).read_bytes()
                if production:
                    graph = json.loads(page.split('<script type="application/ld+json">')[1].split('</script>')[0])['@graph']
                    app = next(item for item in graph if item['@type'] == 'MobileApplication')
                    assert app['downloadUrl'] == store_url
                    assert app['offers']['url'] == store_url
            for path in output.rglob('*.html'):
                page = path.read_text()
                assert 'launch-waitlist' not in page
                assert 'waitlist-config' not in page
                assert 'challenges.cloudflare.com' not in page
                assert 'currency-signup.dimasike.com' not in page
                assert '<form' not in page
                beacons = [s for s in Page(page).scripts if s['src'] == beacon]
                if production and base == 'https://currency.dimasike.com/':
                    assert len(beacons) == 1, path
                    config = json.loads(beacons[0]['data-cf-beacon'])
                    assert re.fullmatch(r'[0-9a-f]{32}', config['token']), path
                else:
                    assert not beacons, path

print('PASS: direct App Store links and official badges in 14 locales, launch metadata, no signup integration, private source exclusion and production-only analytics at root/project paths')
