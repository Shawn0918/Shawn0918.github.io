"""Check the rendered migration, including internal URLs and legacy redirects.

Run after `bundle exec jekyll build`. Uses only the Python standard library.
External URLs are deliberately not fetched: this is an offline build check.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import re
import sys


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.text = [], set(), []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag in ('a', 'link') and attrs.get('href'):
            self.links.append(attrs['href'])
        if tag in ('img', 'script', 'source') and attrs.get('src'):
            self.links.append(attrs['src'])

    def handle_data(self, text):
        self.text.append(text)


def check(root):
    documents = {p: Document(p.read_text()) for p in root.rglob('*.html')}
    errors = []
    count = 0
    for path, doc in documents.items():
        current = '/' + path.relative_to(root).as_posix()
        for value in doc.links:
            parsed = urlsplit(urljoin('https://shawn0918.github.io' + current, value))
            if parsed.scheme not in ('http', 'https') or parsed.netloc.lower() != 'shawn0918.github.io':
                continue
            count += 1
            target = root / unquote(parsed.path).lstrip('/')
            if target.is_dir():
                target /= 'index.html'
            if not target.is_file():
                errors.append(f'{current}: missing target {value}')
            elif parsed.fragment and target in documents and unquote(parsed.fragment) not in documents[target].ids:
                errors.append(f'{current}: missing anchor {value}')

    required = ['index.html', 'publications/index.html', 'research/index.html', 'projects/index.html',
                'teaching/index.html', 'essays/index.html', 'cv/index.html', '404.html',
                'about-me.html', 'resume.html', 'miscellaneous.html', 'sitemap.xml']
    required += [f'projects/{name}.html' for name in (
        'AIGC', 'Event_Boundary_perception', 'RL', 'Tagging', 'chatbot', 'pragLLM')]
    required += [f'essays/{name}.html' for name in (
        'Aphasia', 'Context effects', 'Hearing Impairment', 'Language Acquisition', 'neuro', 'speech_tech')]
    for name in required:
        if not (root / name).is_file():
            errors.append(f'Missing required page: {name}')

    content = lambda name: re.sub(r'\s+', ' ', ' '.join(documents[root / name].text))
    if all(root / name in documents for name in ('index.html', 'cv/index.html', 'teaching/index.html')):
        for name in ('index.html', 'cv/index.html'):
            for expected in ('third-year PhD student', 'John Hale', 'Jennifer Hu', 'Johns Hopkins University'):
                if expected.casefold() not in content(name).casefold():
                    errors.append(f'{name}: missing {expected}')
        for name in ('cv/index.html', 'teaching/index.html'):
            for expected in ('Natural Language Processing', 'Deep Learning and Cognitive Neuroscience',
                             'Seminar in Grammar Formalism', 'Cognitive Neuroscience', 'Sociophonetics', 'Language and Mind'):
                if expected not in content(name):
                    errors.append(f'{name}: missing course {expected}')
        for name in ('index.html', 'cv/index.html', 'publications/index.html'):
            if 'A Transparent Model of Syntactic and Semantic Cue-based Retrieval' not in content(name):
                errors.append(f'{name}: missing SCiL 2026 paper')
        for name in ('index.html', 'cv/index.html', 'research/index.html', 'publications/index.html'):
            for outdated in ('Undergraduate Student,', 'on track to graduate', 'Under Review', 'UH Manoa', 'Albert Einstein'):
                if outdated.casefold() in content(name).casefold():
                    errors.append(f'{name}: stale or demo content: {outdated}')

    if errors:
        print('\n'.join(errors))
        return 1
    print(f'Checked {len(documents)} HTML pages and {count} internal links/assets; all checks passed.')
    return 0


if __name__ == '__main__':
    raise SystemExit(check(Path(sys.argv[1] if len(sys.argv) > 1 else '_site').resolve()))
