import json,urllib.parse,sys,re
from head import *
sys.path.insert(0,"/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/dict-queue-1217b/tools/micwyn_entries")
from mk import build, MAMRE
def isbd(w,t,who=None): return cite('International Standard Bible Encyclopedia (ed. J. Orr, 1939), "'+t+'"'+(' ('+who+')' if who else ''),'https://www.internationalstandardbible.com/'+w+'.html')
def lex(word):
    u='https://www.sefaria.org/api/words/'+urllib.parse.quote(word)
    return {'bdb':f'"{word}", Brown–Driver–Briggs lexicon, via Sefaria: {u}',
            'klein':f'"{word}", E. Klein, *A Comprehensive Etymological Dictionary of the Hebrew Language*, via Sefaria: {u}',
            'jastrow':f'"{word}", M. Jastrow, *A Dictionary of the Targumim, the Talmud Babli and Yerushalmi, and the Midrashic Literature*, via Sefaria: {u}',
            'mamre':MAMRE}
def every(word_md,name,extra,drop=()):
    import vmap,shlex
    a=shlex.split([l for l in open('lists.sh') if f'> vl_{name}.md' in l][0])
    H,_=vmap.hits(re.compile(a[2]),re.compile(a[3]))
    keep=[x for x in H if (x[0],x[1],x[2]) not in drop]; assert len(H)-len(keep)==len(drop)
    md,linked,un=vmap.render(keep)
    assert sum(int(x) for x in re.findall(r'\*\* \((\d+)\):',md))==len(keep), name
    assert not [u for u in un if vmap.page(u.rsplit(' ',1)[0],int(u.rsplit(' ',1)[1].split(':')[0]))], (name,un)
    intro=(f"\n## Every verse\n\n{word_md} stands as a noun in {len(keep)} verses of the Hebrew Bible. {extra}"
           "They were found by searching the Masoretic text as published by Mechon Mamre for the noun's forms, with their prefixes and endings, and sorting out other words by their vowel points; each matched form was checked, not every verse.«mamre» "
           "A linked reference opens that verse on Mister Translation and follows its numbering. A reference without a link is to a chapter not yet translated there, and follows the Hebrew numbering.\n")
    return intro,md,len(keep)
def nolink(body):
    import os
    R="/Users/michaelkrewson/projects/misterlibrarian/.claude/worktrees/dict-queue-1217b/"
    def book(m):
        sl=re.sub(r"[^a-z0-9]+","-",m.group(1).lower()).strip("-")
        u=f"https://mistertranslation.com/{sl}-1.html" if os.path.exists(R+sl+"-1.html") else "https://mechon-mamre.org/"
        return f"- **[{m.group(1)}]({u})** ("
    body=re.sub(r"^- \*\*([^*\[]+)\*\* \(",book,body,flags=re.M)
    body=body.replace("Mechon Mamre","[Mechon Mamre](https://mechon-mamre.org/)")
    for q,url in [("Judge of all the earth","genesis-18.html#v18-25"),("fullness of all the earth","isaiah-6.html#v6-3"),("dust returns to the earth","ecclesiastes-12.html#v12-7")]:
        body=body.replace(q,q[:-5]+f"[earth](https://mistertranslation.com/{url})")
    for q,w,url in [("a wind over the earth","earth","genesis-8.html#v8-1"),("humankind on the earth","earth","genesis-6.html#v6-6"),
                    ("works done under the sun","sun","ecclesiastes-1.html#v1-14"),
                    ("The earth was filled with violence","earth","genesis-6.html#v6-11"),("the earth is filled with violence","earth","genesis-6.html#v6-13"),
                    ("his soul hates","soul","psalms-11.html#v11-5"),("the kings of the earth","earth","psalms-2.html#v2-2"),
                    ("An altar of earth","earth","exodus-20.html#v20-24"),("heights of the earth","earth","deuteronomy-32.html#v32-13"),
                    ("rod of iron","iron","psalms-2.html#v2-9"),("horns of iron","iron","1-kings-22.html#v22-11"),
                    ("until the sun went down","sun","exodus-17.html#v17-12"),
                    ("articles of silver","silver","exodus-12.html#v12-35"),("articles of gold","gold","exodus-12.html#v12-35"),
                    ("the meek of the earth","earth","isaiah-11.html#v11-4"),("humble of the earth","earth","zephaniah-2.html#v2-3"),
                    ("from all the earth","earth","isaiah-25.html#v25-8"),("burden of earth","earth","2-kings-5.html#v5-17"),
                    ("one nation in the earth","earth","2-samuel-7.html#v7-23"),("redeem my soul","soul","psalms-49.html#v49-15"),
                    ("the heavens and the earth were finished","earth","genesis-2.html#v2-1"),("the sun of righteousness","sun","malachi-4.html#v4-2"),
                    ("with silver","silver","genesis-13.html#v13-2"),("with gold","gold","genesis-13.html#v13-2"),
                    ("keeps his soul","soul","proverbs-19.html#v19-16"),
                    ("let his soul see","soul","ecclesiastes-2.html#v2-24"),("at the new moon","moon","psalms-81.html#v81-3"),("at the full moon","moon","psalms-81.html#v81-3"),("In Joshua the sun stands still","sun","joshua-10.html#v10-13"),("boundaries of the earth","earth","psalms-74.html#v74-17"),("gold, and silver","gold","exodus-25.html#v25-3"),("and silver, and bronze","silver","exodus-25.html#v25-3"),("the silver and gold","silver","ezra-8.html#v8-25"),("and gold and vessels","gold","ezra-8.html#v8-25"),("ends of the earth","earth","isaiah-40.html#v40-28"),("of silver and gold","silver","1-kings-15.html#v15-19"),("and gold. Go","gold","1-kings-15.html#v15-19"),("no profit under the sun","sun","ecclesiastes-2.html#v2-11"),("toils under the sun","sun","ecclesiastes-5.html#v5-18"),("done under the sun","sun","ecclesiastes-9.html#v9-6"),("toiling under the sun","sun","ecclesiastes-9.html#v9-9"),("pen of iron","iron","jeremiah-17.html#v17-1")]:
        body=body.replace(q,q.replace(w,f"[{w}](https://mistertranslation.com/{url})"))
    def anchor(m):
        t=open(R+m.group(1)+".html",encoding="utf-8").read()
        for a in (m.group(2),m.group(2).split("-",1)[1]):
            if f'id="v{a}"' in t: return f"https://mistertranslation.com/{m.group(1)}.html#v{a}"
        raise AssertionError(m.group(0))
    body=re.sub(r"https://mistertranslation\.com/([a-z0-9-]+)\.html#v(\d+-\d+)",anchor,body)
    return body
def pubd(slug,title,sub,body,fixed,intro,md):
    build(body+intro,fixed,md+"\n"+CREDIT,title,sub,slug)
    j=json.load(open(slug+".json")); j["body"]=nolink(j["body"]); json.dump(j,open(slug+".json","w"),ensure_ascii=False)
    j=j["body"]; open(slug+".md","w").write(j); print(slug,len(j),"raw marks:",j.count("«"),"h2:",j.count("\n## "))
