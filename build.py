def bird(B,D,eye=None):
    eye = eye or D
    return f'''<path d="M236,196 C262,232 222,286 150,292 C120,295 92,306 70,326 C84,270 120,214 172,186 C196,173 222,178 236,196 Z" fill="{B}"/><path d="M222,200 C258,172 208,134 258,100" fill="none" stroke="{B}" stroke-width="20" stroke-linecap="round"/><circle cx="264" cy="92" r="19" fill="{B}"/><path d="M276,78 L356,96 L276,104 Z" fill="{B}"/><path d="M250,82 C218,62 182,66 150,88 M250,90 C222,78 194,84 170,106" fill="none" stroke="{B}" stroke-width="5" stroke-linecap="round"/><path d="M166,286 L166,356 L188,356 M192,284 L192,356 L214,356" fill="none" stroke="{B}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M120,262 C150,236 180,222 212,216 M108,286 C140,262 172,250 204,246 M100,306 C128,290 156,280 186,276" fill="none" stroke="{D}" stroke-width="4" stroke-linecap="round"/><rect x="260" y="85" width="9" height="9" fill="{eye}" transform="rotate(45 264.5 89.5)"/>'''
MARK='<svg class="mark" viewBox="40 36 320 330" aria-hidden="true"><circle cx="200" cy="196" r="150" fill="#F2A93B"/><g transform="translate(48 46.5) scale(0.76)">'+bird('#15130F','#F2A93B')+'</g></svg>'
HERO='<svg viewBox="40 36 320 330" role="img" aria-label="Bennu, the Mazag heron, on his sun disc"><circle cx="200" cy="196" r="150" fill="var(--disc)"/><g transform="translate(48 46.5) scale(0.76)">'+bird('var(--bird)','var(--disc)')+'</g></svg>'
BJ=bird('BBB','DDD')
t=open('src/p_head.html').read()+open('src/p_top.html').read()+open('src/p_story.html').read()+open('src/p_shop.html').read()+open('src/p_sheet.html').read()+open('src/p_script.html').read().replace('</body>',open('src/p_bennu.html').read()+'</body>')
t=t.replace('@@MARK@@',MARK).replace('@@BIRD_HERO@@',bird('#15130F','#F3EEE4')).replace('@@BIRDJS@@',BJ)
assert '@@' not in t
open('index.html','w').write(t)
print(len(t))
