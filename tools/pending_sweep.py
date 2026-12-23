#!/usr/bin/env python3
"""Drop stale "not yet on these pages" tags (every chapter of both editions is now shipped).

normalize(text) removes a tag that is only a parenthetical, or the tail of a parenthetical, and
returns the text; residual() lists tags it could not remove so a human can rewrite them.
Used in place on source/mister_translation.html and source/es/*.html, and at import time at the
end of library_data.py (the dictionary/encyclopedia strings are patched by earlier replace calls
that match their exact old text, so they are normalized last, never edited in place)."""
import re, sys, glob

_EN_Q = r'(?:(?:the (?:last|second|first|Psalm)|those|both|the other|all|these)(?: \w+){0,2} )?'
_EN_T = r'(?:not|none|neither) yet on these pages'
_TA = r'todav(?:í|&iacute;|&#237;)a'
_PG = r'p(?:á|&aacute;|&#225;)ginas'
_ES_Q = r'(?:(?:ambos|ambas|(?:el|este) (?:último|segundo|primero)|los (?:cuatro |dos )?últimos|las (?:dos )?últimas|el Salmo|ninguno|ninguna|ninguno de los dos|ninguna de las dos|estos|estas|esos)(?: [^\s();,]+){0,3} )?'
_ES_T = _TA + r' no en estas ' + _PG

_YA = r'ya en estas ' + _PG + r'(?: en ingl(?:é|&eacute;)s)?, ' + _TA + r' no en espa(?:ñ|&ntilde;)ol'
_NONE_SENT = re.compile(r'\s*(?:(?:Apart from|Of) [^.<;]{0,90}?, )?(?:[Nn]one (?:of (?:&\w+;|[^.<;()&]){0,60}? )?is|[Nn]one) yet on these pages\.(?=\s|<|$)')
_ES_NONE = re.compile(r'\s*(?:(?:Del resto|Del demás|Salvo [^.<;]{0,80}|Aparte de [^.<;]{0,80}|Fuera de [^.<;]{0,80}), )?[Nn]inguno(?: de (?:&\w+;|[^.<;()&]){0,50}?)? (?:está |es |son )?(?:aún|todavía) en estas ' + _PG + r'\.(?=\s|<|$)')
def _acc(pat):
    from html.entities import codepoint2name
    out = []
    for ch in pat:
        if ord(ch) > 127 and ord(ch) in codepoint2name:
            out.append('(?:%s|&%s;|&#%d;)' % (ch, codepoint2name[ord(ch)], ord(ch)))
        else:
            out.append(ch)
    return ''.join(out)
_ES_MORE = [
    r'\s*\((?:ninguno|ninguna)(?:&\w+;|[^()<&]){0,60}? (?:todavía|aún) en estas páginas\)',
    r'[,;] ninguno(?: de (?:&\w+;|[^()<;&]){1,50}?)? (?:todavía|aún) en estas páginas(?=\))',
    r'(?<=[.>)\w]) (?:Ninguno|Ninguna) (?:de (?:&\w+;|[^.<;()&]){1,50}?) (?:está |están )?(?:todavía|aún) en estas páginas\.',
    r'(?<=[.>)\w]) (?:Varios de estos|Nada de esto) (?:no )?(?:está|están) (?:todavía|aún) en estas páginas\.',
    r'\s*\((?:Ninguno|Ninguna) de (?:&\w+;|[^()<&]){1,50}? (?:está |están )?(?:todavía|aún) en estas páginas\.\)',
    r'[,;]? (?:ninguno de los dos|ninguna de las dos|los dos últimos|las dos últimas) (?:todavía )?(?:no )?(?:están )?en estas páginas(?=[.)])',
    r'\s*\((?:aún|todavía) no (?:traducid[oa]s? a|en) estas páginas en español\)',
    r',? \((?:aún|todavía) no (?:traducid[oa]s? a|en) estas páginas en español\)',
]
_RULES = [
    (_ES_NONE, ''),
    (re.compile(r'\s*\((?:ninguno|ninguna)(?: de (?:&\w+;|[^()<;&]){1,50}?)? (?:todavía|aún) en estas ' + _PG + r'\)'), ''),
    (re.compile(r', ninguno(?: de (?:&\w+;|[^.<;()&]){1,40}?)? (?:todavía|aún) en estas ' + _PG + r'(?=\.)'), ''),
    (re.compile(r'\s*(?<=[.>)]) (?:Todavía no están|Aún no están|Todavía no está) en estas ' + _PG + r'\.'), ''),
    (_NONE_SENT, ''),
    (re.compile(r'\s*\((?:[Nn]one of (?:&\w+;|[^()<;&]){1,60}?|[Nn]either (?:&\w+;|[^()<;&]){1,60}?|[Nn]either psalm is|the three not all|none) (?:is |are )?yet on these pages\)\.?'), ''),
    (re.compile(r'\s*(?<=[.>)]) Not yet on these pages\.'), ''),
    (re.compile(r'\s\((?:Los de [^()]{1,40} están )?' + _YA + r'\.?\)'), ''),
    (re.compile(r'\s\(' + _YA + r'\)'), ''),
    (re.compile(r',? ' + _YA), ''),
    (re.compile(r'\s\(' + _EN_Q + _EN_T + r'\)'), ''),
    (re.compile(r'[,;] ' + _EN_Q + _EN_T + r'(?=\))'), ''),
    (re.compile(r'\s\(' + _ES_Q + _ES_T + r'\)'), ''),
    (re.compile(r'\((?:' + _EN_Q + _EN_T + r'|' + _ES_Q + _ES_T + r'); '), '('),
    (re.compile(r', (?:not|none|neither) yet on these pages(?=[.,;:\'"]|$)'), ''),
    (re.compile(r', ' + _ES_T + r'(?=[.,;:\'"]|$)'), ''),
    (re.compile(r'\s\(\d+:\d+ (?:' + _EN_T + r'|' + _ES_T + r')\)'), ''),
    (re.compile(r'[,;] ' + _ES_Q + _ES_T + r'(?=\))'), ''),
]
_RES = re.compile(_EN_T + '|' + _ES_Q + _ES_T)
_RULES += [(re.compile(x), '') for x in _ES_MORE]
_RULES = [(re.compile(_acc(rx.pattern)), rep) for rx, rep in _RULES]

def normalize(text):
    for rx, rep in _RULES:
        text = rx.sub(rep, text)
    return text

def residual(text, width=70):
    return [text[max(0, m.start() - width):m.end() + 40].replace('\n', ' ') for m in _RES.finditer(text)]

if __name__ == '__main__':
    write = '--write' in sys.argv
    files = ['source/mister_translation.html'] + sorted(glob.glob('source/es/*.html'))
    left = 0
    for f in files:
        s = open(f, encoding='utf-8').read()
        t = normalize(s)
        if write and t != s:
            open(f, 'w', encoding='utf-8').write(t)
        for r in residual(t):
            left += 1
            print(f, '|', r)
    print('residual', left, file=sys.stderr)
