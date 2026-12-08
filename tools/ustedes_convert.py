# -*- coding: utf-8 -*-
"""Convert the Spanish verse text of a book from *vosotros* to *ustedes*.

House rule (Michael, 2026-09-25): Spanish verse text addresses a plural "you" as *ustedes*, never
*vosotros* (les digo, saben, Dejen, su Padre). Convert a whole book at a time.

    python3 tools/ustedes_convert.py report genesis          # show every change, flag what needs a human
    python3 tools/ustedes_convert.py apply genesis           # rewrite the verse lines in source/es/genesis-N.html
    python3 tools/ustedes_convert.py quotes genesis          # list note/library quotes of the OLD verse wording

Only the verse line (<div class="esp"> ... <a class="notelink">) is touched. Notes, Hebrew, and the
shelf quotations (RV 1909 / RV60 print *vosotros*, and must stay exact) are never rewritten here.
Anything the rules do not know is printed as FLAG and left alone for a human to decide.
"""
import glob
import html
import re
import sys

A = "áéíóúÁÉÍÓÚñÑüÜ"
LET = r"[^\W\d_]"
WORD = re.compile(LET + "+")

# --- accented-letter entities are decoded inside verse lines only (rendering is identical) ---------
ENT = re.compile(r"&([aeiouAEIOUnN])(acute|tilde|uml);")


def unesc(s):
    return ENT.sub(lambda m: html.unescape(m.group(0)), s)


# --- explicit forms (vosotros -> ustedes) ----------------------------------------------------------
# present / subjunctive forms with a stem change or irregularity (the generic -ais/-eis/-is rules are
# NOT applied blindly: a form must be listed here or match a safe future/imperfect/preterite pattern)
FORMS = {
    # present indicative
    "sabéis": "saben", "tenéis": "tienen", "venís": "vienen", "decís": "dicen", "queréis": "quieren",
    "podéis": "pueden", "hacéis": "hacen", "veis": "ven", "sois": "son", "estáis": "están",
    "vais": "van", "dais": "dan", "oís": "oyen", "ponéis": "ponen", "salís": "salen",
    "habéis": "han", "conocéis": "conocen", "vendéis": "venden", "contendéis": "contienden",
    "escucháis": "escuchan", "buscáis": "buscan", "camináis": "caminan", "ayunáis": "ayunan",
    "apartáis": "apartan", "altercáis": "altercan", "acercáis": "acercan", "alzáis": "alzan",
    "apremiáis": "apremian", "dejáis": "dejan", "deleitáis": "deleitan", "desecháis": "desechan",
    "guardáis": "guardan", "habitáis": "habitan", "halláis": "hallan", "llamáis": "llaman",
    "maltratáis": "maltratan", "murmuráis": "murmuran", "rebeláis": "rebelan", "rebeléis": "rebelen", "rehusáis": "rehúsan",
    "robáis": "roban", "tentáis": "tientan", "traspasáis": "traspasan", "entráis": "entran",
    "compráis": "compran", "contrariáis": "contrarían", "tembléis": "tiemblan", "teméis": "temen",
    "muráis": "mueran", "anduáis": "andan",
    # present subjunctive
    "acerquéis": "acerquen", "acordéis": "acuerden", "apresuréis": "apresuren", "bebáis": "beban",
    "comáis": "coman", "confiéis": "confíen", "contaminéis": "contaminen", "cortéis": "corten",
    "crucéis": "crucen", "déis": "den", "dejéis": "dejen", "elevéis": "eleven", "engañéis": "engañen",
    "enseñéis": "enseñen", "entréis": "entren", "erréis": "yerren", "escuchéis": "escuchen",
    "estéis": "estén", "extendáis": "extiendan", "hagáis": "hagan", "hayáis": "hayan",
    "levantéis": "levanten", "multipliquéis": "multipliquen", "murmuréis": "murmuren",
    "pequéis": "pequen", "perezcáis": "perezcan", "plantéis": "planten", "podáis": "puedan",
    "pongáis": "pongan", "poseáis": "posean", "preparéis": "preparen", "provoquéis": "provoquen",
    "quebrantéis": "quebranten", "quedéis": "queden", "rasguéis": "rasguen", "reunáis": "reúnan",
    "saquéis": "saquen", "segéis": "sieguen", "sepáis": "sepan", "salgáis": "salgan", "seáis": "sean",
    "seaáis": "sean", "subáis": "suban", "temáis": "teman", "toméis": "tomen", "toquéis": "toquen",
    "traigáis": "traigan", "vayáis": "vayan", "volváis": "vuelvan", "apresuréis ": "apresuren",
    "cumpláis": "cumplan", "ofrezcáis": "ofrezcan", "metáis": "metan", "mezáis": "mezan",
    "busquéis": "busquen", "bebisteis": "bebieron", "elevéis ": "eleven", "enseñéis ": "enseñen",
    "habitéis": "habiten", "apartéis": "aparten", "mováis": "muevan", "aprendáis": "aprendan",
    "pasáis": "pasan", "tengáis": "tengan", "vengáis": "vengan", "digáis": "digan", "veáis": "vean",
    "oigáis": "oigan", "hagais": "hagan", "hareís": "harán", "aminoréis": "aminoren", "cargáis": "cargan", "recogéis": "recogen", "resistís": "resisten", "retrocedáis": "retrocedan", "sembráis": "siembran", "tramáis": "traman", "despertéis": "despierten", "sufrís": "sufren", "cometéis": "cometen", "defraudáis": "defraudan", "neguéis": "nieguen", "defraudéis": "defrauden", "reconocéis": "reconocen", "enmendéis": "enmienden", "volvéis": "vuelven", "perdonáis": "perdonan", "dudáis": "dudan", "moráis": "moran", "debáis": "deban", "extrañéis": "extrañen", "debéis": "deben", "cruzáis": "cruzan", "expulséis": "expulsen", "armáis": "arman", "turbéis": "turben", "andéis": "anden", "hiciéreis": "hicieren", "armáreis": "armaren", "oíd": "oigan",
    # preterite / pluperfect irregulars
    "fuisteis": "fueron", "hicisteis": "hicieron", "dijisteis": "dijeron", "trajisteis": "trajeron",
    "tuvisteis": "tuvieron", "visteis": "vieron", "disteis": "dieron", "estuvisteis": "estuvieron",
    "quisisteis": "quisieron", "pudisteis": "pudieron", "supisteis": "supieron", "pusisteis": "pusieron",
    "vinisteis": "vinieron", "salisteis": "salieron",
    "pudierais": "pudieran", "quedaríais": "quedarían", "muriáis": "mueran", "habitabais": "habitaban",
    # irregular futures
    "haréis": "harán", "diréis": "dirán", "tendréis": "tendrán", "podréis": "podrán", "pondréis": "pondrán",
    "sabréis": "sabrán", "saldréis": "saldrán", "querréis": "querrán", "habréis": "habrán",
    "vendréis": "vendrán", "compondréis": "compondrán", "daréis": "darán", "seréis": "serán",
    "iréis": "irán", "veréis": "verán", "estaréis": "estarán", "huiréis": "huirán",
}

# imperatives (vosotros -> ustedes, which is the present subjunctive); anything not listed is left alone
IMPER = {
    "oíd": "oigan", "esperadnos": "espérennos",
    "abrid": "abran", "acampad": "acampen", "afirmad": "afirmen", "alabad": "alaben", "alzad": "alcen",
    "amad": "amen", "apartad": "aparten", "aprended": "aprendan", "armad": "armen", "atad": "aten",
    "aullad": "aúllen", "ayunad": "ayunen", "bebed": "beban", "besad": "besen", "buscad": "busquen",
    "caed": "caigan", "cantad": "canten", "clamad": "clamen", "coced": "cuezan", "colocad": "coloquen",
    "confiad": "confíen", "considerad": "consideren", "consolad": "consuelen", "cortad": "corten",
    "dad": "den", "decid": "digan", "defended": "defiendan", "degollad": "degüellen", "dejad": "dejen",
    "derramad": "derramen", "desmontad": "desmonten", "enderezad": "enderecen", "enmendad": "enmienden",
    "enviad": "envíen", "escuchad": "escuchen", "esperad": "esperen", "estad": "estén",
    "fortaleced": "fortalezcan", "gritad": "griten", "guardad": "guarden", "habitad": "habiten",
    "hablad": "hablen", "haced": "hagan", "id": "vayan", "juzgad": "juzguen", "levantad": "levanten",
    "llenad": "llenen", "matad": "maten", "meted": "metan", "mirad": "miren", "ofreced": "ofrezcan",
    "partid": "partan", "pasad": "pasen", "perdonad": "perdonen", "poned": "pongan",
    "preguntad": "pregunten", "preparad": "preparen", "presentad": "presenten", "prestad": "presten",
    "publicad": "publiquen", "quedad": "queden", "quitad": "quiten", "recoged": "recojan",
    "rogad": "rueguen", "sabed": "sepan", "sacad": "saquen", "salid": "salgan", "santificad": "santifiquen",
    "servid": "sirvan", "subid": "suban", "tomad": "tomen", "traed": "traigan", "ved": "vean",
    "venid": "vengan", "vivid": "vivan", "volved": "vuelvan", "vomitad": "vomiten",
}

# infinitive/gerund + os
ENCL = {"despertaros": "despertarlos", "recordaros": "recordarles", "imponeros": "imponerles", "deciros": "decirles",
        "daros": "darles", "salvaros": "salvarlos", "saciaros": "saciarse", "apartándoos": "apartándose",
        "postraros": "postrarse", "alejaros": "alejarlos", "purificaros": "purificarlos", "contaminaros": "contaminarse",
        "manteneros": "mantenerse", "acercaros": "acercarlos", "haceros": "hacerlos"}

# reflexive imperatives (verb + os)
REFL = {
    "acercaos": "acérquense", "acordaos": "acuérdense", "alegraos": "alégrense", "alzaos": "álcense",
    "apartaos": "apártense", "consagraos": "conságrense", "cuidaos": "cuídense", "dejaos": "déjense",
    "edificaos": "edifíquense", "embriagaos": "embriáguense", "esforzaos": "esfuércense",
    "espantaos": "espántense", "guardaos": "guárdense", "horrorizaos": "horrorícense",
    "lavaos": "lávense", "levantaos": "levántense", "limpiaos": "límpiense", "llevaos": "llévense",
    "purificaos": "purifíquense", "quedaos": "quédense", "regocijaos": "regocíjense",
    "revolcaos": "revuélquense", "santificaos": "santifíquense", "tomaos": "tómense",
    "volveos": "vuélvanse", "multiplicaos": "multiplíquense",
}

# generic, unambiguous patterns
GENERIC = [
    (re.compile(r"^(\w+(?:ar|er|ir))éis$", re.I), r"\1án"),          # futuro: guardaréis -> guardarán
    (re.compile(r"^(\w+)asteis$", re.I), r"\1aron"),                   # pretérito: escuchasteis
    (re.compile(r"^(\w+)isteis$", re.I), r"\1ieron"),                  # pretérito: comisteis
    (re.compile(r"^(\w+)abais$", re.I), r"\1aban"),                    # imperfecto
    (re.compile(r"^(\w+)aríais$", re.I), r"\1arían"),                  # condicional
    (re.compile(r"^(\w+)íais$", re.I), r"\1ían"),                      # imperfecto -er/-ir
]
# verbs where a generic pattern would be wrong
GEN_SKIP = {"sphragís", "euangelís", "elpís", "aspís", "moichalís", "atmís", "asís", "kephalís", "rhaphís", "splanjnistheís", "orgistheís", "apotís", "opís", "nepheláis", "aquís", "tís", "país", "anís", "dieciséis", "veintiséis", "ríos", "tíos"}

NOUN_AD = re.compile(r"(?:dad|tad)$")  # -dad/-tad nouns are never imperatives

# 'os' clitic. After the verb has been converted to 3rd person, the NEXT word decides
# se (reflexive / reciprocal / benefactive), les (dative) or los (direct object).
OS_SE = set("""aminoren esforzaron nieguen defrauden vuelven hacen sentarán rebelaron rebelan rebeléis contaminen contaminarán acerquen acercan apresuren acuerden acordarán
engañen enseñorearán levanten levantarán alzan apartan armaren hagan harán volverán vuelvan pondrán postrarán
lanzarán regocijarán sonrojarán acostarán deleitan sonrojan quedarán van rebelen dejan dejen quedan extrañen arman nieguen defrauden vuelven hacen sentarán acercaron reúnan saciarán saciaréis la lo""".split())
OS_LOS = set("""arrojaré tenga librará arroje saqué sacó saca sacaré saquen llevo llevé llevaré traje hice libró libraré redimiré tomaré mataré
echará levantaré desecharé heriré castigaré esparciré abominará hostigan oprime rodean aborrecen persiga
espante privarán reducirán consumirá alcanzará afligirán visitará consagrará salvará santifica santifico dejo
dejaré dejará deje vomite vomitó multiplicaré acercó escuchará dirán haya han_apartado engañaron""".split())
OS_LES = set("""pidió parece saludan importa perdonará enseñen será serán son es basta dé dará doy da dio di dicen dijo digan hable hablo envío mandó hará haga sobre
sobrare devolverán quebrante quedó crece caerá sobrevengan servirá atiendo hemos dan abriré destruirá traeré salga
profetizan están digo sean baste aparecerá""".split())
OS_PART_SE = {"vuelto", "rebelado", "levantado", "alzado", "apartado_se", "acordado", "contaminado", "inclinado", "postrado"}
OS_PART_LES = {"nacido", "dicho", "dado", "mandado", "hablado", "enviado", "ordenado", "prometido"}


def cap_like(src, dst):
    if len(src) > 1 and src.isupper():
        return dst.upper()
    if src[:1].isupper() and not dst[:1].isupper():
        return dst[:1].upper() + dst[1:]
    return dst


def conv_word(w, flags):
    lw = w.lower()
    if lw in GEN_SKIP:
        return w
    if lw in FORMS:
        return cap_like(w, FORMS[lw])
    if lw in IMPER:
        return cap_like(w, IMPER[lw])
    if lw in REFL:
        return cap_like(w, REFL[lw])
    if lw in ENCL:
        return cap_like(w, ENCL[lw])
    if lw in ("vosotros", "vosotras"):
        return cap_like(w, "ustedes")
    if lw in ("vuestro", "vuestra"):
        return cap_like(w, "su")
    if lw in ("vuestros", "vuestras"):
        return cap_like(w, "sus")
    for pat, rep in GENERIC:
        m = pat.match(lw)
        if m:
            if lw.endswith("éis") and not re.search(r"(?:ar|er|ir)éis$", lw):
                break
            return cap_like(w, pat.sub(rep, lw))
    if re.search(r"(áis|éis|ís|aís|eís)$", lw) and lw not in GEN_SKIP:
        flags.append("forma sin regla: " + w)
    return w


SED_NOUN_PREV = {"la", "de", "con", "su", "mi", "tu", "una", "sin", "por", "tengo", "tuve", "tenía", "tiene", "tienes",
                 "tendrá", "tendrán", "tendrás", "mueran", "muera", "morir", "mató", "matar", "y", "su", "la"}


def _sed_pass(s, flags):
    toks = [m for m in re.finditer(r"<[^>]+>|&[a-z]+;|" + LET + "+", s) if not m.group(0).startswith(("<", "&"))]
    words = [m.group(0) for m in toks]
    out = []
    for i, m in enumerate(toks):
        if m.group(0).lower() != "sed":
            continue
        prev = words[i - 1].lower() if i else ""
        before = s[max(0, m.start() - 24):m.start()]
        for ent, ch in (("&laquo;", "«"), ("&mdash;", "—"), ("&iquest;", "¿"), ("&iexcl;", "¡"), ("&ldquo;", "“"), ("&lsquo;", "‘"), ("&hellip;", "…")):
            before = before.replace(ent, ch)
        before = re.sub(r"<[^>]+>|&[a-z]+;", "", before)
        nxt = words[i + 1].lower() if i + 1 < len(words) else ""
        ADJ = {"santos", "fuertes", "perfectos", "sabios", "misericordiosos", "benignos", "imitadores", "prudentes", "mansos", "firmes", "hacedores", "sobrios", "pacientes", "constantes", "fieles", "amables"}
        clause_start = (i == 0) or bool(re.search(r"[:;,.¡!¿?«“—(\-]\s*$", before)) or (bool(re.search(r"(^|\s)(y|pero|entonces|oh)\s*$", before.lower())) and nxt in ADJ)
        if clause_start and nxt not in ("y", "ni", "o", "de", "en", "para", "que", "con", "a"):
            out.append((m.start(), m.end(), cap_like(m.group(0), "sean")))
            flags.append("sed -> sean (revisar: %s)" % (" ".join(words[max(0, i - 2):i + 3])))
    for st, en, rep in reversed(out):
        s = s[:st] + rep + s[en:]
    return s


def _os_pass(s, flags):
    # 'os' clitic: walk the word tokens (tags skipped) so two 'os' in a row are both seen
    toks = [m for m in re.finditer(r"<[^>]+>|&[a-z]+;|" + LET + "+", s) if not m.group(0).startswith(("<", "&"))]
    words = [m.group(0) for m in toks]
    out = []
    for i, m in enumerate(toks):
        if m.group(0).lower() != "os":
            continue
        v1 = words[i + 1].lower() if i + 1 < len(words) else ""
        v2 = words[i + 2].lower() if i + 2 < len(words) else ""
        prev = words[i - 1].lower() if i else ""
        if prev == "se":
            new = "les"
        elif v1 == "haré":
            new = "los" if v2 in ("fructificar", "caminar", "crecer", "temblar") else "les"
        elif v1 == "hemos" and v2 == "de":
            new = "les"
        elif v1 in ("ha", "he", "han", "hemos", "habían", "había"):
            new = "les" if v2 in OS_PART_LES else ("se" if v2 in OS_PART_SE else "los")
        elif v1 in ("lo", "la", "los", "las"):
            new = "se"
        elif v1 in OS_SE:
            new = "se"
        elif v1 in OS_LES:
            new = "les"
        elif v1 in OS_LOS:
            new = "los"
        else:
            flags.append("'os' + %s %s  ##%s" % (v1 or "?", v2, re.sub(r"<[^>]+>", "", s[max(0, m.start() - 50):m.end() + 60])))
            continue
        out.append((m.start(), m.end(), cap_like(m.group(0), new)))
    for st, en, rep in reversed(out):
        s = s[:st] + rep + s[en:]
    s = re.sub(r"\b(hacer)los (mal|daño)\b", r"\1les \2", s)
    return s


def convert_text(text):
    """Convert one verse line (text already has accented entities decoded). Returns (new, flags)."""
    flags = []
    text = re.sub(r"&#\d+;", lambda m: html.unescape(m.group(0)) if int(m.group(0)[2:-1]) > 255 else m.group(0), text)
    # protect tags
    parts = re.split(r"(<[^>]+>)", text)
    res = []
    for part in parts:
        if part.startswith("<"):
            res.append(part)
            continue
        res.append(_convert_plain(part, flags))
    return _sed_pass(_os_pass("".join(res), flags), flags), flags


def _convert_plain(s, flags):
    def sub(m):
        w = m.group(0)
        b = s[m.start() - 1] if m.start() else ""
        a = s[m.end()] if m.end() < len(s) else ""
        if (b and b in "'’-") or (a and a in "'’-") or s[max(0, m.start() - 7):m.start()] == "&rsquo;" or s[m.end():m.end() + 7] == "&rsquo;":
            return w
        return conv_word(w, flags)
    s = WORD.sub(sub, s)
    return s


ESP = re.compile(r'(<div class="esp">)(.*?)(<a class="notelink")', re.S)
BLOCK = re.compile(r"(</?(?:p|div|li|h[1-6]|ol|ul|section|table|tr|td|th|body|head|html|br|blockquote)\b[^>]*>|<script.*?</script>|<style.*?</style>|<!--.*?-->)", re.S | re.I)
SHELF_TAG = re.compile(r'<span class="tag t-(?:rv|rv60|tnm|nvi)\b[^>]*>.*?</span>|(?<![A-Za-z])(?:RV60|RV(?:&nbsp;| )?1909|RV|TNM(?:&nbsp;| )?(?:1987|2019)?|NVI|Reina-Valeras?(?: de 1909| de 1960| 1909| 1960)?)(?![A-Za-z])', re.S)
OPENQ = re.compile(r"«|“|&laquo;|&ldquo;|\"")
CLOSEQ = {"«": ("»", "&raquo;"), "“": ("”", "&rdquo;"), "&laquo;": ("»", "&raquo;"), "&ldquo;": ("”", "&rdquo;"), '"': ('"',)}


def _protect(region):
    """Replace every quotation that belongs to a Spanish-shelf tag by a placeholder: all quoted strings from the
    shelf tag up to the next version tag of any kind, a sentence boundary, or the end of the block."""
    saved = []
    ranges = []
    anytag = list(re.finditer(r'<span class="tag t-[a-z0-9]+[^>]*>', region))
    for m in SHELF_TAG.finditer(region):
        nxt = [x.start() for x in anytag if x.start() >= m.end()]
        end = nxt[0] if nxt else len(region)
        sb = re.search(r"\.\s+(?=[A-ZÁÉÍÓÚ¿¡])|:\s+(?=[A-ZÁÉÍÓÚ])", region[m.end():end])
        if sb:
            end = m.end() + sb.start()
        pos = m.end()
        while True:
            q = OPENQ.search(region, pos, end)
            if not q:
                break
            closers = CLOSEQ[q.group(0)]
            e = min([i for i in (region.find(c, q.end()) for c in closers) if i != -1] or [-1])
            if e == -1 or e - q.end() > 600:
                break
            ce = e + len(next(c for c in closers if region.startswith(c, e)))
            ranges.append((q.start(), ce))
            pos = ce
    ranges.sort()
    merged = []
    for s_, e_ in ranges:
        if merged and s_ <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e_))
        else:
            merged.append((s_, e_))
    out = []
    pos = 0
    for s_, e_ in merged:
        out.append(region[pos:s_])
        out.append("\x01%d\x01" % len(saved))
        saved.append(region[s_:e_])
        pos = e_
    out.append(region[pos:])
    return "".join(out), saved


def _restore(s, saved):
    for i, v in enumerate(saved):
        s = s.replace("\x01%d\x01" % i, v)
    return s


def _dec(s):
    return re.sub(r"&#\d+;", lambda m: html.unescape(m.group(0)) if int(m.group(0)[2:-1]) > 255 else m.group(0), s)


def convert_page(html_text, refname="", hunks=None, flags_out=None):
    parts = BLOCK.split(html_text)
    res = []
    n_changed = 0
    for part in parts:
        if BLOCK.fullmatch(part) or not part.strip() or not re.search(r"[A-Za-z]", part):
            res.append(part)
            continue
        prot, saved = _protect(part)
        u = unesc(prot)
        new, flags = convert_text(u)
        if new != _dec(u):
            n_changed += 1
            if hunks is not None:
                hunks.append((refname, re.sub(r"<[^>]+>", "", _restore(u, saved)), re.sub(r"<[^>]+>", "", _restore(new, saved))))
            res.append(_restore(new, saved))
        else:
            res.append(part)
        if flags:
            for f in flags:
                if flags_out is not None:
                    flags_out.append((refname, f, re.sub(r"<[^>]+>", "", u)[:200]))
    return "".join(res), n_changed


def chapters(book):
    return sorted(glob.glob("source/es/%s-[0-9]*.html" % book), key=lambda f: int(re.search(r"-(\d+)\.html$", f).group(1)))


import difflib


def _show_hunks(ref, old, new, ctx=3):
    a = old.split()
    b = new.split()
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        print("%s  %s [%s -> %s] %s" % (ref, " ".join(a[max(0, i1 - ctx):i1]), " ".join(a[i1:i2]), " ".join(b[j1:j2]), " ".join(a[i2:i2 + ctx])))


COMPACT = True


def process_file(path, write=False):
    t = open(path, encoding="utf-8").read()
    hunks, flags = [], []
    ref = path.split("/")[-1][:-5]
    t2, n = convert_page(t, ref, hunks, flags)
    if COMPACT:
        for r, o, nw in hunks:
            _show_hunks(r, o, nw)
    else:
        for r, o, nw in hunks:
            print("%s\n  - %s\n  + %s" % (r, o[:500], nw[:500]))
    for r, f, ctx in flags:
        print("  FLAG %s: %s | %s" % (r, f, ctx))
    if write and t2 != t:
        open(path, "w", encoding="utf-8").write(t2)
    return n, flags


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return
    cmd, book = sys.argv[1], sys.argv[2]
    global COMPACT
    COMPACT = "--full" not in sys.argv
    files = chapters(book)
    if not files:
        print("no chapters for", book)
        return
    if cmd in ("report", "apply"):
        tot = 0
        fl = 0
        for f in files:
            c, flg = process_file(f, write=(cmd == "apply"))
            tot += c
            fl += len(flg)
        print("\n%s: %d verse(s) %s, %d flag(s)" % (book, tot, "rewritten" if cmd == "apply" else "would change", fl))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
