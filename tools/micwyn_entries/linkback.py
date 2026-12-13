"""The closing 'In Mister Translation' line for entries that cite no verse.

Every entry should link back to Mister Translation. An entry with no verse citation gets this line, spliced into
the built JSON above the sources (not into the body string, which would add the Bible-quotation credit).

Re-apply after rebuilding: python3 linkback.py <folder with the .json files> [slug ...]
"""
import json, os, sys

def _l(text, url): return f'[{text}](https://mistertranslation.com/{url})'

LINES = {
    'josephus': "the translator's notes draw on Josephus, for example at " + _l('Acts 21:38', 'acts-21.html#v21-38') + '.',
    'qumran': 'the Qumran scrolls are discussed at ' + _l('Isaiah 53:11', 'isaiah-53.html#v53-11') + '.',
    'polycarp': 'Polycarp comes up in the notes at ' + _l('1 Timothy 5:9', '1-timothy-5.html#v5-9') + ' and ' + _l('1 Timothy 6:10', '1-timothy-6.html#v6-10') + '.',
    'irenaeus': 'Irenaeus comes up in the notes at ' + _l('1 Timothy 4:3', '1-timothy-4.html#v4-3') + '.',
    'justin-martyr': 'Justin comes up in the notes at ' + _l('1 Thessalonians 5:26', '1-thessalonians-5.html#v5-26') + '.',
    'pliny-the-younger': "Pliny's letter comes up in the notes at " + _l('1 Timothy 3:11', '1-timothy-3.html#v3-11') + '.',
    'marcion': 'Marcion comes up in the notes at ' + _l('1 Timothy 6:20', '1-timothy-6.html#v6-20') + '.',
}

def splice(slug, folder='.'):
    """Add the line to <folder>/<slug>.json if it has one and lacks it. Returns True if the file changed."""
    if slug not in LINES:
        return False
    path = os.path.join(folder, slug + '.json')
    with open(path) as f:
        data = json.load(f)
    body = data['body']
    if 'In Mister Translation:' in body:
        return False
    i = body.index('## Sources')
    data['body'] = body[:i].rstrip() + '\n\n**In Mister Translation:** ' + LINES[slug] + '\n\n' + body[i:]
    with open(path, 'w') as f:
        json.dump(data, f, ensure_ascii=False)
    return True

if __name__ == '__main__':
    for slug in sys.argv[2:] or LINES:
        if os.path.exists(os.path.join(sys.argv[1], slug + '.json')):
            print(slug, 'added' if splice(slug, sys.argv[1]) else 'already there')
