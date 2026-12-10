from fontTools.ttLib import TTFont
from fontTools import subset
import os
src='node_modules/material-symbols/material-symbols-rounded.woff2'
import re; names=sorted(set(re.findall(r'class="msr[^"]*"[^>]*>([a-z_0-9]+)<', open('index.html').read())))
f=TTFont(src)
cmap=f.getBestCmap()
gsub=f['GSUB'].table
ligs={}
for lk in gsub.LookupList.Lookup:
    for st in lk.SubTable:
        if lk.LookupType==7: st=st.ExtSubTable
        if hasattr(st,'ligatures'):
            for first,lst in st.ligatures.items():
                for l in lst:
                    ligs[tuple([first]+l.Component)]=l.LigGlyph
keep=set()
for n in names:
    comps=tuple(cmap[ord(c)] for c in n)
    g=ligs.get(comps)
    if not g: print('MISSING',n); continue
    keep.add(g); keep.update(comps)
opts=subset.Options(); opts.flavor='woff2'; opts.layout_features=['liga','calt','rlig']; opts.notdef_outline=True; opts.layout_closure=False
sub=subset.Subsetter(opts); sub.populate(glyphs=keep); sub.subset(f)
out='assets/fonts/material-symbols-rounded-subset.woff2'
f.save(out)
print(os.path.getsize(out)//1024,'KB', f['maxp'].numGlyphs)
