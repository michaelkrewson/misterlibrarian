# mk.py: (import it, see claude-docs/micwyn_entries.md) build an article payload from a draft with «key» cites auto-numbered by first use.
# «bdb» «klein» «jastrow» «mtdict» «mamre» «src:Title|URL»  «mt:Exodus 5:14» (Mister Translation verse)
import re,json,sys
def slug(b): return re.sub(r"[^a-z0-9]+","-",b.lower()).strip("-")
def build(head,fixed,verses,title,subtitle,out,pictures=None):
    order=[];text=head
    def sub(m):
        k=m.group(1)
        if k not in order: order.append(k)
        return f"[{order.index(k)+1}]"
    text=re.sub(r"«([^»]+)»",sub,text)
    lines=[]
    for i,k in enumerate(order,1):
        if k.startswith("mt:"):
            m=re.match(r"mt:(.+?) (\d+):(\d+)$",k); b,c,v=m.groups()
            lines.append(f"{i}. {b} {c}, Mister Translation: https://mistertranslation.com/{slug(b)}-{c}.html#v{c}-{v}")
        elif k.startswith("src:"):
            lines.append(f"{i}. {k[4:].replace('|',': ',1)}")
        else: lines.append(f"{i}. {fixed[k]}")
    body=text.rstrip()+"\n\n"+verses.rstrip()+"\n\n## Sources\n\n"+"\n".join(lines)+"\n"
    json.dump({"title":title,"subtitle":subtitle,"body":body,"link_skip":["world","politics","tech","places","markets","health","bitcoin","science","culture","history","sports","business"],"pictures":pictures or []},open(out+".json","w"),ensure_ascii=False)
    open(out+".md","w").write(body)
    return order
MAMRE='The Hebrew Bible, Masoretic text, Mechon Mamre: https://mechon-mamre.org/p/pt/pt0.htm'
