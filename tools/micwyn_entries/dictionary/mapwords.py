"""mapwords.py <worktree> rows.json : rows = [[key, name, thread, pointed, gloss, at(0/1)]]; adds mt_entries + word_entries lines."""
import json,sys,os
os.chdir(sys.argv[1]); rows=json.load(open(sys.argv[2]))
p='functions/_lib/word_entries.js';s=open(p).read()
i=s.index('\n  "he:')+1; add=''
for k,n,t,w,g,at in rows:
    assert 10<=len(g)<=120,(n,len(g)); assert f'"he:{k}"' not in s,k; assert f'en: "{n}"' not in s,n
    add+='  "he:%s": { lang: "he", key: "%s", thread: %d, name: "%s", word: "%s", en: "%s", %sgloss: "%s" },\n'%(k,k,t,n,w,n,'at: "%s-hebrew", '%n if at else '',g)
open(p,'w').write(s[:i]+add+s[i:])
p='functions/_lib/mt_entries.js';s=open(p).read()
i=s.index('  dict: {'); i=s.index('\n',i)+1
open(p,'w').write(s[:i]+''.join('    %s: %d,\n'%(n,t) for k,n,t,w,g,at in rows)+s[i:])
