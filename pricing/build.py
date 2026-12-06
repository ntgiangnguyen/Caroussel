# Builds pricing/sheets.html from the price data below (source: owner's Drive price sheets, Dec 2026).
import html
E=html.escape

SESSIONS=[
 dict(id='newborn',title='Newborn',size=112,photo='newborn-pink.jpg',pos='76% 50%',
  line='The very first days, gently kept',
  tiers=[('Petite','$600',['Parents or siblings in 1–2 shots (up to 3 people, $50 each additional person)','10 professionally edited images','Digital download','$50 credit for print products']),
         ('Classic','$900',['Siblings or parents included (up to 4 people, $50 each additional person)','20 professionally edited images','Digital download','$100 credit for print products']),
         ('Heirloom','$1,200',['Parents, grandparents & siblings included','30 professionally edited images','Digital download','$150 credit for print products'])],
  addons=[('Extra edited image','$50 / image'),('Makeup & hair','$200'),('Travel fee','from $100')],credit=None),
 dict(id='simple-smash',title='Simple<br>Smash',size=100,photo='simple-smash-cake.jpg',pos='45% 70%',
  line='A clean backdrop, just your baby and the cake',
  tiers=[('Petite','$450',['2 simple setups in different colors','30-minute session','10 professionally edited images','Simple props & styling included','Cake & outfit not included']),
         ('Classic','$650',['2 simple setups + photos with parents <b>or</b> 3 simple setups','45-minute session','20 professionally edited images','Simple props & styling included','Cake & outfit not included']),
         ('Signature','$1,050',['3 simple setups + photos with parents & siblings (up to 4 people) <b>or</b> 4 simple setups','1-hour session','30 professionally edited images','Simple props & styling included','Cake & outfit not included'])],
  addons=[('Extra person','$50'),('Twins','$150'),('Extra edited image','$50 / image'),('Makeup & hair for mom','$200 / person')],credit='$50'),
 dict(id='special-smash',title='Special<br>Smash',size=100,photo='special-smash.jpg',pos='50% 70%',
  line='A custom theme, designed from scratch for your one-year-old',
  tiers=[('Petite','$550',['1 custom-designed setup','30-minute session','10 professionally edited images','Custom props & styling included','Cake & outfit not included']),
         ('Classic','$750',['1 custom-designed setup + photos with parents <b>or</b> 1 custom-designed setup + 1 simple setup','45-minute session','20 professionally edited images','Custom props & styling included','Cake & outfit not included']),
         ('Signature','$1,200',['1 custom-designed setup + 1 simple setup + photos with parents <b>or</b> 1 custom-designed setup + 2 simple setups','1-hour session','30 professionally edited images','Custom props & styling included','Cake & outfit not included'])],
  addons=[('Extra person','$50'),('Twins','$150'),('Extra edited image','$50 / image'),('Makeup & hair for mom','$200 / person')],credit='$50'),
 dict(id='birthday',title='Birthday',size=108,photo='simple-birthday.jpg',pos='50% 40%',
  line='Simple setups for big kids, ages 2 and up',
  tiers=[('Petite','$450',['2 simple setups','30-minute session','10 professionally edited images','Cake & outfit not included']),
         ('Classic','$650',['2 simple setups + photos with parents <b>or</b> 3 simple setups','45-minute session','20 professionally edited images','Cake & outfit not included']),
         ('Signature','$1,050',['3 simple setups + photos with parents & siblings (up to 4 people) <b>or</b> 4 simple setups','60-minute session','30 professionally edited images','Cake & outfit not included'])],
  addons=[('Extra edited image','$50 / image'),('Makeup & hair for mom','$200 / person'),('Outfit rental','from $15')],credit='$50'),
 dict(id='custom-birthday',title='Customized<br>Birthday',size=84,photo='cakesmash.real.jpg',pos='50% 45%',
  line='A one-of-a-kind theme for ages 2 and up',
  tiers=[('Petite','$600',['1 custom-designed setup','30-minute session','10 professionally edited images','Custom props & styling included','Cake & outfit not included']),
         ('Classic','$800',['1 custom-designed setup + photos with parents <b>or</b> 1 custom-designed setup + 1 simple setup','45-minute session','20 professionally edited images','Custom props & styling included','Cake & outfit not included']),
         ('Signature','$1,250',['1 custom-designed setup + 1 simple setup + photos with parents <b>or</b> 1 custom-designed setup + 2 simple setups','1-hour session','30 professionally edited images','Custom props & styling included','Cake & outfit not included'])],
  addons=[('Extra person','$50'),('Twins','$150'),('Extra edited image','$50 / image'),('Makeup & hair for mom','$200 / person')],credit='$50'),
 dict(id='milestone',title='Milestone',size=100,photo=None,
  line='Little moments between the big ones',
  tiers=[('Petite','$400',['2 simple setups','30-minute session','10 professionally edited images','Cake & outfit not included']),
         ('Classic','$600',['2 simple setups + photos with parents <b>or</b> 3 simple setups','45-minute session','20 professionally edited images','$50 credit for print products','Cake & outfit not included']),
         ('Signature','$1,050',['3 simple setups + photos with parents & siblings (up to 4 people) <b>or</b> 4 simple setups','1-hour session','30 professionally edited images','$100 credit for print products','Cake & outfit not included'])],
  addons=[('Twins','$150'),('Extra edited image','$50 / image'),('Extra person','$50'),('Makeup & hair for mom','$200 / person')],credit=None),
]
SINGLE=[
 dict(id='maternity',title='Maternity',size=100,photo='maternity-cream.jpg',pos='50% 30%',price='$750',
  line='Soft, timeless portraits of your bump',
  feats=['Makeup & hair included','1-hour session (makeup & hair time not included)','15 edited digital images','2 backdrops','Spouse can be included','$50 credit for print products','Dress not included (outfit rental $50 each)'],
  addons=[('Extra edited image','$50 / image')]),
 dict(id='family',title='Family',size=112,photo='family.real.jpg',pos='50% 60%',price='$650',
  line='Everyone together, relaxed and real',
  feats=['1-hour session','20 edited images','Family of 4 ($50 each additional person)','$50 credit for print products'],
  addons=[('Extra edited image','$50 / image'),('Makeup & hair for mom','$200')]),
]

def foot(raw=True):
    r='<div class="raw">Unedited raw images are not included and are not for sale</div>' if raw else ''
    return f'{r}<div class="foot"><span>tinysnapsstudio.com</span><span>@tinysnapsstudio</span><span>Westminster, CA</span></div>'

def hero(d,kicker):
    if not d.get('photo'):
        return f'''<div class="chead"><img src="../brand/logos/primary-black.png" class="logo"><div class="kicker">{kicker}</div><h1>{d['title']}</h1><div class="cline">{d['line']}</div></div>'''
    return f'''<div class="hero" style="background-image:url(../assets/{d['photo']});background-position:{d['pos']};{d.get('extra','')}"></div>
<div class="head"><img src="../brand/logos/primary-black.png" class="logo"><div class="kicker">{kicker}</div>
<h1 style="font-size:{d['size']}px">{d['title']}</h1><div class="line">{d['line']}</div></div>'''

def addons(items,credit=None):
    rows=''.join(f'<div class="ad"><span>{E(a)}</span><i></i><b>{E(p)}</b></div>' for a,p in items)
    c=f'<div class="credit"><em>{credit}</em><span>print credit with every package</span></div>' if credit else ''
    return f'<div class="addons"><h3>Add-<em>ons</em></h3><div class="adlist">{rows}</div>{c}</div>'

pages=[]
for d in SESSIONS:
    cards=''.join(f'''<div class="tier"><div class="num">0{i+1}</div><div class="name">{n}</div><div class="price">{p}</div><ul>{''.join(f'<li>{f}</li>' for f in fs)}</ul></div>''' for i,(n,p,fs) in enumerate(d['tiers']))
    pages.append((d['id'],f'''<section class="page paper{'' if d.get('photo') else ' nophoto'}" id="{d['id']}">{hero(d,'session packages')}
<div class="body"><div class="tiers">{cards}</div>{addons(d['addons'],d['credit'])}</div>{foot()}</section>'''))
for d in SINGLE:
    fl=''.join(f'<li>{E(f)}</li>' for f in d['feats'])
    pages.append((d['id'],f'''<section class="page paper single-page" id="{d['id']}">{hero(d,'session package')}
<div class="body"><div class="single"><ul>{fl}</ul><div class="sp"><div class="num">package price</div><div class="price big">{d['price']}</div></div></div></div>{addons(d['addons'])}{foot()}</section>'''))

# Digital upgrades
rows=''.join(f'<div class="drow"><span>{q}</span><b>{p}</b><i>{s}</i></div>' for q,p,s in [('1 image','$50',''),('5 images','$200','save 20%'),('10 images','$300','save 40%'),('20 images','$400','save 60%')])
pages.append(('digital',f'''<section class="page paper" id="digital"><div class="chead"><img src="../brand/logos/primary-black.png" class="logo"><div class="kicker">image upgrades</div><h1>Add more <em>favorites</em></h1></div>
<div class="body"><div class="dcard"><div class="dl"><h2>Fully edited images</h2><p>Love more of your gallery? Add more images, each one edited by hand with care.</p></div><div class="dr">{rows}</div></div>
<div class="dcard"><div class="dl"><h2>Full gallery upgrade</h2><p>Keep every moment. All remaining images from your session, with light color retouching.</p></div><div class="dr"><div class="price big">$350</div><div class="note"><b>Please note:</b> full gallery images receive light color editing only and are not individually fully edited.</div></div></div></div>{foot()}</section>'''))

# Print products
IC={
'album':'<rect x="14" y="10" width="52" height="60" rx="3"/><line x1="22" y1="10" x2="22" y2="70"/><rect x="32" y="26" width="24" height="24"/>',
'folio':'<rect x="26" y="12" width="40" height="50"/><rect x="20" y="18" width="40" height="50" fill="var(--card)"/><rect x="14" y="24" width="40" height="50" fill="var(--card)"/><rect x="21" y="31" width="26" height="32"/>',
'canvas':'<path d="M40 6 L28 18 M40 6 L52 18"/><rect x="16" y="18" width="48" height="56"/><path d="M16 60 L32 44 L44 54 L52 46 L64 58"/><circle cx="50" cy="32" r="5"/>',
'frame':'<path d="M40 6 L28 18 M40 6 L52 18"/><rect x="14" y="18" width="52" height="58"/><rect x="22" y="26" width="36" height="42"/>',
'accordion':'<path d="M8 22 L24 16 L40 22 L56 16 L72 22 L72 64 L56 58 L40 64 L24 58 L8 64 Z"/><line x1="24" y1="16" x2="24" y2="58"/><line x1="40" y1="22" x2="40" y2="64"/><line x1="56" y1="16" x2="56" y2="58"/>',
'standout':'<rect x="20" y="12" width="40" height="52" transform="rotate(-6 40 38)"/><path d="M26 70 L58 66" /><rect x="28" y="22" width="24" height="30" transform="rotate(-6 40 38)"/>',
}
def icon(k): return f'<svg viewBox="0 0 80 80" class="ic">{IC[k]}</svg>'
PR=[('album','Heirloom Album','8 × 8','$550','A timeless keepsake with 10 layflat pages and luxury cover options.'),
    ('folio','Keepsake Folio','set of 10','$450','Ten 5 × 7 matted prints, perfect for gifting to family and loved ones.'),
    ('canvas','Canvas','16 × 20','$450','Classic wall art printed on premium canvas, made to last.'),
    ('frame','Framed Print','16 × 20','$550','Modern wall art with a sleek frame finish. Other frame options available at additional cost.'),
    ('accordion','Mini Accordion Book','set of 3','$120','A sweet, compact set of three books, perfect for grandparents.'),
    ('standout','Standout Print','8 × 10','$120','Mounted on lightweight foam with the edge color of your choice.')]
cards=''.join(f'<div class="pcard">{icon(k)}<div class="pinfo"><div class="pname">{n}</div><div class="psize">{s}</div><div class="price">{p}</div><p>{t}</p></div></div>' for k,n,s,p,t in PR)
pages.append(('prints',f'''<section class="page paper" id="prints"><div class="chead"><img src="../brand/logos/primary-black.png" class="logo"><div class="kicker">print products</div><h1>Turn memories into <em>heirlooms</em></h1></div>
<div class="body"><div class="pgrid">{cards}</div></div>{foot(False)}</section>'''))

# Bundles
BU=[('The Keepsake','A little more to love','',['5 fully edited images','Mini accordion books (set of 3)'],'$320','$275','$45','accordion'),
    ('The Heirloom','Perfect for gifting','most popular',['10 fully edited images','Keepsake folio (set of 10)'],'$750','$650','$100','folio'),
    ('The Signature','A complete collection','best value',['20 fully edited images','8 × 8 heirloom album','16 × 20 framed print','Upgrade to acrylic +$100'],'$1,500','$1,150','$350','album')]
cards=''.join(f'''<div class="bcard{' feat' if tag else ''}">{f'<div class="btag">{tag}</div>' if tag else ''}{icon(ic)}<div class="name">{n}</div><div class="bline">{l}</div><ul>{''.join(f'<li>{x}</li>' for x in items)}</ul><div class="reg">Regular value <s>{reg}</s></div><div class="price">{p}</div><div class="save">save {sv}</div></div>''' for n,l,tag,items,reg,p,sv,ic in BU)
pages.append(('bundles',f'''<section class="page paper" id="bundles"><div class="chead"><img src="../brand/logos/primary-black.png" class="logo"><div class="kicker">heirloom bundles</div><h1>Save more, <em>cherish</em> more</h1></div>
<div class="body"><div class="bgrid">{cards}</div><div class="bnote">Because the best memories deserve more than a screen.</div></div>{foot(False)}</section>'''))

order=['newborn','maternity','family','simple-smash','special-smash','birthday','custom-birthday','milestone','digital','bundles','prints']
pm=dict(pages)
css=open(__file__.replace('build.py','style.css')).read()
open(__file__.replace('build.py','sheets.html'),'w').write('<!doctype html><html><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+'\n'.join(pm[k] for k in order)+'</body></html>')
print('\n'.join(order))
