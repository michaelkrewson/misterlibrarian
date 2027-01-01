"""Shared by the scroll-view scripts: the verse lines exactly as manuscript.js reads them on a page."""
import os, re
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SUFFIX = {"h": "", "e": "", "s": ".es", "f": ".fr"}
CLASSES = {"h": "heb", "e": "eng", "s": "esp", "f": "fra"}


GREEK_BOOKS = ("matthew", "mark", "luke", "john", "romans", "corinthians", "ephesians", "philippians",
               "colossians", "titus", "hebrews", "james", "peter", "revelation")


def greek(chapter):
    """A New Testament page is compared with its Greek; "41" (Isaiah) and "genesis-1" with their Hebrew."""
    return any(b in str(chapter) for b in GREEK_BOOKS)


def page(chapter):
    """"41" is Isaiah 41; anything else is the page's own name, "john-1" or "genesis-1"."""
    return f"isaiah-{chapter}" if str(chapter).isdigit() else str(chapter)
SKIP = {"notelink", "xrefs", "pe", "v-tools", "v-note", "v-editor"}
VOID = {"br", "img", "hr", "wbr", "input", "meta", "link", "source"}


class Lines(HTMLParser):
    def __init__(self, want):
        super().__init__(convert_charrefs=True)
        self.want, self.stack, self.out, self.verse = want, [], {}, None

    def handle_starttag(self, tag, attrs):
        if tag == "br" and any(k == "line" for _, k in self.stack):
            self.out.setdefault(self.verse, []).append(" ")    # a line break parts the words on either side
        if tag in VOID:
            return
        a = dict(attrs)
        cls = set((a.get("class") or "").split())
        kind = None
        if "vrs" in cls and a.get("id", "").startswith("v"):
            self.verse, kind = a["id"].split("-")[-1].lstrip("v"), "vrs"
        elif self.want in cls and self.verse and any(k == "vrs" for _, k in self.stack):
            kind = "line"
        elif cls & SKIP:
            kind = "skip"
        self.stack.append((tag, kind))

    def handle_endtag(self, tag):
        if tag in VOID:         # <br/> arrives as a start and an end; it opened nothing, so it closes nothing
            return
        while self.stack:
            t, _ = self.stack.pop()
            if t == tag:
                break

    def handle_data(self, data):
        kinds = [k for _, k in self.stack]
        if "line" in kinds and "skip" not in kinds[kinds.index("line"):]:
            self.out.setdefault(self.verse, []).append(data)


def words(text, k, greek=False):
    """The same words manuscript.js finds: Python's \\p{L}\\p{M} stand-in is 'word characters but not digits or _'."""
    if k == "h" and greek:
        return [w for w in re.findall(r"[^\s.,;·:!?()\[\]«»“”\"—\-]+", text) if re.search("[\u0370-\u03ff\u1f00-\u1fff]", w)]
    if k == "h":
        return [w for w in re.findall(r"[^\s\-־]+", text) if re.search("[א-ת]", w)]
    letter = r"(?:[^\W\d_]|[̀-ͯ])"
    return re.findall(f"{letter}+(?:’{letter}+)?", text)


def verses(chapter, k):
    is_greek = greek(chapter)
    p = Lines("grk" if is_greek and k == "h" else CLASSES[k])
    p.feed(open(os.path.join(ROOT, page(chapter) + SUFFIX[k] + ".html"), encoding="utf-8").read())
    return {v: words("".join(t), k, is_greek) for v, t in p.out.items()}


def letters(h):
    """Consonants only, final forms folded."""
    return "".join(c for c in h if "א" <= c <= "ת").translate(str.maketrans("ךםןףץ", "כמנפצ"))
