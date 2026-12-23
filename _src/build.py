"""Baut die Startseite in 8 Sprachen: python3 _src/build.py (im Hauptordner starten)."""
import re, json, os, html
B='https://sidor-digital.de'
T=json.load(open('_src/texte.json',encoding='utf8')); V=open('_src/vorlage.html',encoding='utf8').read()
META={
'de':('Webseiten für kleine Betriebe am Bodensee | Sidor Digital','Webseiten für kleine Betriebe ab 499 € netto, Rechnungsprogramme nach Maß und Übersetzungen Rumänisch–Deutsch. Festpreis, erster Entwurf in 7 Tagen.'),
'ro':('Site-uri și programe de facturare pentru firme mici | Sidor Digital','Site-uri pentru firme mici de la 499 € net, programe de facturare pe măsură și traduceri română–germană. Preț fix, prima variantă în 7 zile.'),
'en':('Websites and invoicing software for small businesses | Sidor Digital','Websites for small businesses from €499 net, custom invoicing software and Romanian–German translations. Fixed price, first draft in 7 days.'),
'fr':('Sites web pour petites entreprises | Sidor Digital','Sites web pour petites entreprises dès 499 € HT, logiciels de facturation sur mesure et traductions roumain–allemand. Prix fixe, première version en 7 jours.'),
'it':('Siti web per piccole imprese | Sidor Digital','Siti web per piccole imprese da 499 € netti, programmi di fatturazione su misura e traduzioni rumeno–tedesco. Prezzo fisso, prima bozza in 7 giorni.'),
'es':('Páginas web para pequeños negocios | Sidor Digital','Páginas web para pequeños negocios desde 499 € netos, programas de facturación a medida y traducciones rumano–alemán. Precio fijo, primer borrador en 7 días.'),
'pt':('Websites para pequenas empresas | Sidor Digital','Websites para pequenas empresas a partir de 499 € líquidos, programas de faturação à medida e traduções romeno–alemão. Preço fixo, primeira versão em 7 dias.'),
'pl':('Strony internetowe dla małych firm | Sidor Digital','Strony internetowe dla małych firm od 499 € netto, programy do fakturowania na miarę i tłumaczenia rumuński–niemiecki. Stała cena, pierwszy projekt w 7 dni.'),
}
path=lambda l:'/' if l=='de' else f'/{l}/'
def money(n,l):
    a=f'{n:,.2f}'
    if l=='en': return '€'+a
    i,d=a.split('.'); sep={'de':'.','ro':'.','it':'.','es':'.','fr':'\u202f','pt':'\u00a0','pl':'\u00a0'}[l]
    if len(i)<6 and l in('es','pt','pl','it'): i=i.replace(',','')
    return i.replace(',',sep)+','+d+'\u00a0€'
for l,t in T.items():
    b=V
    def price(m):
        d=dict(re.findall(r'data-(\w+)="([^"]*)"',m[2])); n=int(d['p'])
        s=(t['from']+' ' if 'from' in d else '')+money(n,l)+(' / '+t[d['u']] if 'u' in d else '')+(' '+t['net'] if 'net' in d else '')
        g=money(round(n*1.19,2),l)+' '+t['gross']
        if 'g' in d: s+=f'<small>{g}</small>'
        if 'gi' in d: s+=f'<small>· {g}</small>'
        return f'<{m[1]}{re.sub(r" data-[a-z]+=.[^\x22]*.","",m[2])}>{s}</{m[1]}>'
    b=re.sub(r'<(\w+)((?:\s[\w-]+="[^"]*")*?\sdata-p="\d+"(?:\s[\w-]+="[^"]*")*)></\1>',price,b)
    b=re.sub(r' data-i="(\w+)"([^>]*)>',lambda m:f'{m[2]}>{html.escape(t[m[1]],quote=False)}',b)
    b=re.sub(r' data-h="(\w+)"([^>]*)>',lambda m:f'{m[2]}>{t[m[1]]}',b)
    b=b.replace(f'<option value="{l}">',f'<option value="{l}" selected>')
    js="var s=document.getElementById('lang');s.addEventListener('change',function(){try{localStorage.setItem('sd-lang',s.value)}catch(e){}location.href=s.value==='de'?'/':'/'+s.value+'/'});"
    if l=='de':
        js+="var m=document.getElementById('start'),d=document.getElementById('datenschutz');function r(){var on=location.hash==='#datenschutz';d.hidden=!on;m.hidden=on;if(on)window.scrollTo(0,0)}window.addEventListener('hashchange',r);r();"
    else:
        b=re.sub(r'<section id="datenschutz".*?</section>\s*','',b,flags=re.S).replace('href="#datenschutz"','href="/#datenschutz"')
    others=' '.join(f'<a href="{path(k)}" hreflang="{k}" lang="{k}">{n}</a>' for k,n in re.findall(r'<option value="(\w+)"[^>]*>([^<]+)',b) if k!=l)
    b=b.replace('    <nav class="morepages"',f'    <nav aria-label="Sprachen" style="display:flex;flex-wrap:wrap;gap:8px 18px">{others}</nav>\n    <nav class="morepages"',1)
    ti,de=META[l]; url=B+path(l)
    ld={"@context":"https://schema.org","@type":"ProfessionalService","@id":B+"/#business","name":"Sidor Digital","url":url,"image":B+"/assets/og.png","telephone":"+4915124722708","email":"info@sidor-digital.de","priceRange":"€€","address":{"@type":"PostalAddress","streetAddress":"Am Schorrenwald 2","postalCode":"88099","addressLocality":"Neukirch","addressRegion":"Baden-Württemberg","addressCountry":"DE"},"areaServed":["Bodenseekreis","DE","EU"],"founder":{"@type":"Person","name":"Constantin Sidor"},"description":de}
    alt='\n'.join(f'<link rel="alternate" hreflang="{k}" href="{B+path(k)}">' for k in T)+f'\n<link rel="alternate" hreflang="x-default" href="{B}/">'
    early="<script>try{var k=localStorage.getItem('sd-lang');if(k&&/^(ro|en|fr|it|es|pt|pl)$/.test(k)&&!location.hash&&document.referrer.indexOf(location.origin)!==0)location.replace('/'+k+'/')}catch(e){}</script>\n" if l=='de' else ''
    e=html.escape
    page=f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(ti)}</title>
<meta name="description" content="{e(de)}">
<link rel="canonical" href="{url}">
{alt}
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Sidor Digital">
<meta property="og:title" content="{e(ti)}">
<meta property="og:description" content="{e(de)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{B}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
{early}<link rel="stylesheet" href="/assets/home.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
{b.rstrip()}
<script>(function(){{{js}}})();</script>
</body>
</html>
'''
    left=re.findall(r'data-[ihp]="',page); assert not left,left
    if l!='de': os.makedirs(l,exist_ok=True)
    open('index.html' if l=='de' else f'{l}/index.html','w',encoding='utf8').write(page)
