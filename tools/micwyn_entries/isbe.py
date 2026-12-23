import sys,re,html,urllib.request
def isbe(path):
    u=f"https://www.internationalstandardbible.com/{path}.html"
    t=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"curl/8.7.1"})).read().decode('utf-8-sig')
    t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>','',t)
    s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
    i=s.find('International Standard Bible Encyclopedia Online')
    s=s[i+len('International Standard Bible Encyclopedia Online'):] if i>=0 else s
    j=s.find('← ');s=s[:j] if j>0 else s
    j=s.find('⇒ See also the McClintock'); 
    return s.strip()
if __name__=="__main__":
    for p in sys.argv[1:]:
        try:
            s=isbe(p); open("isbe_"+p.replace('/','_')+".txt","w").write(s); print(p,len(s))
        except Exception as e: print(p,"ERR",e)
