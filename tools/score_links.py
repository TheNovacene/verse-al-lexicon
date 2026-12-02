#!/usr/bin/env python3
"""Score the first verse-al equation, I = s x c^2, from the lexicon's own links.

    verse-s     symbolic mass, read through its trace: "cited by".
                The number of other entries whose text links to this one.
    verse-c     charge: "what the entry reaches for".
                The number of other entries this one links to.
    verse-i     s x c^2
    verse-size  verse-i scaled to 30-300 for graph rendering:
                30 + 270 x sqrt(i / largest i), rounded.

Counting rules (see Foundational/Verse-al Metrics Convention.md):
  1. Only the files in Entries/ count. Maps, Foundational notes, the README
     and each entry's own frontmatter are not read.
  2. A link is a wikilink in an entry's body: [[target]], [[target|label]]
     or [[target#heading]].
  3. It counts when the target is the file name of another entry, matched
     without regard to case, as Obsidian resolves it. Links to an alias and
     links to terms that have no entry yet do not count.
  4. An entry's links to itself do not count. Several links from one entry
     to the same target count once.

Usage, from the vault's top folder (Python 3, standard library only):
    python3 tools/score_links.py --check
    python3 tools/score_links.py --write --date 2026-12-02
"""
import argparse, math, os, re, sys

FIELDS = ('verse-s', 'verse-c', 'verse-i', 'verse-size')
MAP_PATH = os.path.join('Maps', 'By Mass and Charge.md')
LINK = re.compile(r'\[\[([^\]]+)\]\]')


def read_entries(root):
    entries = {}
    folder = os.path.join(root, 'Entries')
    for name in sorted(os.listdir(folder)):
        if not name.endswith('.md'):
            continue
        with open(os.path.join(folder, name), encoding='utf-8', newline='') as fh:
            text = fh.read()
        m = re.match(r'---\r?\n(.*?\r?\n)---\r?\n', text, re.S)
        if not m:
            sys.exit('no frontmatter: ' + name)
        front, body = m.group(1), text[m.end():]
        release = re.search(r'^version:\s*"?v(\d+)', front, re.M)
        if not release:
            sys.exit('no version: ' + name)
        entries[name[:-3]] = dict(text=text, front_end=m.end(), body=body, release=int(release.group(1)))
    return entries


def score(entries):
    by_name = {slug.lower(): slug for slug in entries}
    for slug, e in entries.items():
        targets = set()
        for raw in LINK.findall(e['body']):
            target = raw.split('|')[0].split('#')[0].strip().lower()
            if target in by_name and by_name[target] != slug:
                targets.add(by_name[target])
        e['reaches'] = targets
    for slug, e in entries.items():
        e['cited_by'] = {other for other, o in entries.items() if slug in o['reaches']}
    per_release = {}
    for e in entries.values():
        per_release[e['release']] = per_release.get(e['release'], 0) + 1
    for e in entries.values():
        e['s'] = len(e['cited_by'])
        e['c'] = len(e['reaches'])
        e['i'] = e['s'] * e['c'] ** 2
        # horizons: who could cite it (same or later release), what it could reach (same or earlier)
        e['could_cite'] = sum(n for r, n in per_release.items() if r >= e['release']) - 1
        e['could_reach'] = sum(n for r, n in per_release.items() if r <= e['release']) - 1
    top = max(e['i'] for e in entries.values()) or 1
    for e in entries.values():
        e['size'] = round(30 + 270 * math.sqrt(e['i'] / top))
    return entries


def rewritten(e):
    front, rest = e['text'][:e['front_end']], e['text'][e['front_end']:]
    values = {'verse-s': e['s'], 'verse-c': e['c'], 'verse-i': e['i'], 'verse-size': e['size']}
    for field in FIELDS:
        front, n = re.subn(r'(?m)^' + re.escape(field) + r':[^\r\n]*', '%s: %d' % (field, values[field]), front)
        if n != 1:
            raise SystemExit('expected exactly one %s line' % field)
    return front + rest


def map_page(entries, date):
    order = sorted(entries, key=lambda s: (-entries[s]['s'], -entries[s]['c'], s))
    links = sum(e['c'] for e in entries.values())
    lines = [
        '---', 'title: "By Mass and Charge"', 'type: map', 'tags:', '  - map/mass-and-charge', '---', '',
        '# Entries by Mass and Charge', '',
        'Every entry with its figures for the first verse-al equation, **I = sc²**, counted from the lexicon\'s own links '
        'under the [[Verse-al Metrics Convention]]. Heaviest first.', '',
        '- **Cited by** (`verse-s`): symbolic mass, read through its trace. The number of other entries that link to this one.',
        '- **Reaches for** (`verse-c`): charge. The number of other entries this one links to.',
        '- **I** (`verse-i`): s × c².',
        '- **Could cite it** and **could reach**: the entry\'s two horizons. Earlier entries did not know about later ones, '
        'so an entry can be cited by those of its own release or later, and could reach for those of its own release or earlier. '
        'Read a count against its horizon before comparing entries of different ages.', '',
        'Scored %s: %d entries, %d links. This page is written by `tools/score_links.py`; do not edit it by hand.' % (date, len(entries), links), '',
        '| Entry | Release | Cited by | Could cite it | Reaches for | Could reach | I |',
        '|---|---|---:|---:|---:|---:|---:|',
    ]
    for slug in order:
        e = entries[slug]
        lines.append('| [[%s]] | v%d | %d | %d | %d | %d | %d |' % (slug, e['release'], e['s'], e['could_cite'], e['c'], e['could_reach'], e['i']))
    return '\n'.join(lines) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', default='.', help='the vault folder (default: current folder)')
    ap.add_argument('--write', action='store_true', help='write the figures into the entries and the map page')
    ap.add_argument('--check', action='store_true', help='report only (the default)')
    ap.add_argument('--date', default='', help='scoring date to print on the map page, e.g. 2026-12-02')
    args = ap.parse_args()
    entries = score(read_entries(args.root))
    changed = [slug for slug, e in entries.items() if rewritten(e) != e['text']]
    links = sum(e['c'] for e in entries.values())
    assert links == sum(e['s'] for e in entries.values())
    print('%d entries | %d links | never cited: %d | reach for nothing: %d | entries whose figures would change: %d'
          % (len(entries), links, sum(1 for e in entries.values() if e['s'] == 0), sum(1 for e in entries.values() if e['c'] == 0), len(changed)))
    for slug in sorted(entries, key=lambda s: -entries[s]['i'])[:5]:
        e = entries[slug]
        print('  %-28s s=%d c=%d i=%d size=%d' % (slug, e['s'], e['c'], e['i'], e['size']))
    if not args.write:
        return
    if not args.date:
        sys.exit('--write needs --date')
    for slug in changed:
        with open(os.path.join(args.root, 'Entries', slug + '.md'), 'w', encoding='utf-8', newline='') as fh:
            fh.write(rewritten(entries[slug]))
    with open(os.path.join(args.root, MAP_PATH), 'w', encoding='utf-8', newline='') as fh:
        fh.write(map_page(entries, args.date))
    print('written: %d entries and %s' % (len(changed), MAP_PATH))


if __name__ == '__main__':
    main()
