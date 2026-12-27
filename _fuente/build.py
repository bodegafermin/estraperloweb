# -*- coding: utf-8 -*-
"""python3 build.py  -> genera web/index.html (CA), web/es/index.html, web/en/index.html, sitemap.xml y robots.txt"""
import os, re, json, html, sys
from content import *
from legal import LEGAL, HOLDER, A11Y
ROOT=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
e=lambda s: html.escape(s,quote=False)
IG='<svg class="ig" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'
FB='<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="currentColor"><path d="M13.5 21v-8h2.7l.4-3.2h-3.1V7.8c0-.9.3-1.6 1.6-1.6h1.7V3.4c-.3 0-1.3-.1-2.4-.1-2.4 0-4.1 1.5-4.1 4.2v2.3H7.6V13h2.7v8z"/></svg>'
TEL='<svg class="tel-i" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
def social(name,d):
    return '<div class="social">%s</div>'%''.join('<a class="soc %s" href="%s" target="_blank" rel="noopener" aria-label="%s de %s" title="%s de %s">%s</a>'%(k,d[k],n,name,n,name,i) for k,n,i in [('instagram','Instagram',IG.replace('width="20" height="20"','width="22" height="22"')),('facebook','Facebook',FB)])
def pend(s): return re.sub(r'\[PENDIENTE: (.*?)\]',lambda m:'<span class="pend">[PENDIENTE: %s]</span>'%m.group(1),e(s))
PENDING=[]
LOCAL='--local' in sys.argv   # python3 build.py --local  -> enlaces a index.html para abrir en Finder (file://)
LINKS={'ca':{'ca':'./','es':'es/','en':'en/'},'es':{'ca':'../','es':'./','en':'../en/'},'en':{'ca':'../','es':'../es/','en':'./'}}
LINKS_LOCAL={'ca':{'ca':'index.html','es':'es/index.html','en':'en/index.html'},'es':{'ca':'../index.html','es':'index.html','en':'../en/index.html'},'en':{'ca':'../index.html','es':'../es/index.html','en':'index.html'}}
def P(s):
    PENDING.extend(re.findall(r'\[PENDIENTE: .*?\]',s)); return pend(s)

def widgets(lang):
    a=A11Y[lang]
    opts=''.join('<button type="button" data-a11y="%s"%s>%s</button>'%(k,' aria-pressed="false"' if k in ('contrast','links','font','motion') else '',e(a[k])) for k in ('bigger','smaller','contrast','links','font','motion','reset'))
    man='<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="4.5" r="1.8" fill="currentColor"/><path d="M4 8.5l8 1.5 8-1.5M12 10v5M12 15l-4 6M12 15l4 6"/></svg>'
    up='<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20V5M5 12l7-7 7 7"/></svg>'
    return '<div class="a11y"><div class="a11y-panel" id="a11y-panel" role="group" aria-label="%s" hidden>%s</div><button class="fab a11y-btn" type="button" aria-label="%s" title="%s" aria-expanded="false" aria-controls="a11y-panel">%s</button></div><a class="fab to-top" href="#top" aria-label="%s" title="%s">%s</a>'%(e(a['open']),opts,e(a['open']),e(a['open']),man,e(a['top']),e(a['top']),up)

def legal_links(lang):
    return '<p class="legal-links">%s</p>'%'<span aria-hidden="true">|</span>'.join('<a href="%s#%s">%s</a>'%('legal.html',i,e(n)) for i,n in zip(('avis','privacitat','cookies'),LEGAL[lang]['links']))

def build_legal(lang):
    L=LEGAL[lang]; t=T[lang]; pre='' if lang=='ca' else '../'
    home='index.html' if LOCAL else './'
    other={'ca':{'ca':'','es':'es/','en':'en/'},'es':{'ca':'../','es':'','en':'../en/'},'en':{'ca':'../','es':'../es/','en':''}}
    langs=''.join('<a href="%slegal.html" hreflang="%s" lang="%s"%s>%s</a>'%(other[lang][l],l,l,' aria-current="page"' if l==lang else '',l.upper()) for l in LANGS)
    data=dict(HOLDER,phone=BIZ['phone_display'],local=BIZ['street']+', '+BIZ['postal']+' '+BIZ['city'])
    secs=''.join('<h2 id="%s">%s</h2>%s'%(i,e(n),''.join('<p>%s</p>'%P(x.format(**data)) for x in L[k])) for i,k,n in zip(('avis','privacitat','cookies'),('avis','priv','cook'),L['links']))
    out='<!DOCTYPE html>\n<html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s · Estraperlo</title><meta name="theme-color" content="#2B3438"><link rel="stylesheet" href="%sassets/style.css"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon-192.png"></head>\n<body><header id="top"><div class="wrap bar"><a class="brand" href="%s">Estraperlo</a><div class="lang" role="group" aria-label="%s">%s</div></div></header>\n<main class="wrap legal"><p><a href="%s">← %s</a></p>%s</main>\n<footer><div class="wrap">%s</div></footer>%s<script src="%sassets/app.js" defer></script></body></html>'%(t['html_lang'],e(L['links'][0]),pre,home,e(t['lang_label']),langs,home,e(L['back']),secs,legal_links(lang),widgets(lang),pre)
    open(os.path.join(ROOT,t['path'],'legal.html'),'w',encoding='utf-8').write(out)

def photo(key,lang,pre,eager=False):
    ph=PHOTOS[key]; st='style="--r:%s"'%ph['ratio']
    if ph['file']:
        from PIL import Image
        w,h=Image.open(os.path.join(ROOT,'assets','img',ph['file'])).size
        return '<figure class="photo" %s><img src="%sassets/img/%s" alt="%s" width="%d" height="%d" %s></figure>'%(st,pre,ph['file'],e(ph['alt'][lang]),w,h,'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"')
    msg='[PENDIENTE: %s]'%ph['todo']; PENDING.append(msg)
    return '<figure class="photo empty" %s data-slot="%s"><span class="pend">%s</span></figure>'%(st,key,e(msg))

def hero_bg(lang,pre):
    ph=PHOTOS['hero']
    if not ph['file']:
        PENDING.append('[PENDIENTE: %s]'%ph['todo']); return ''
    from PIL import Image
    w,h=Image.open(os.path.join(ROOT,'assets','img',ph['file'])).size
    return '<img class="hero-bg" src="%sassets/img/%s" alt="%s" width="%d" height="%d" fetchpriority="high">'%(pre,ph['file'],e(ph['alt'][lang]),w,h)

def wine_grapes(g,lang):
    if lang=='ca': return g
    for k in sorted(GRAPES,key=len,reverse=True):
        g=g.replace(k,GRAPES[k][lang] if isinstance(GRAPES[k],dict) else GRAPES[k])
    return g

def build(lang):
    t=T[lang]; pre='' if lang=='ca' else '../'; url=DOMAIN+'/'+t['path']
    cta={'call':'<a class="btn%s" href="tel:%s">%s</a>','directions':'<a class="btn%s" href="%s" target="_blank" rel="noopener">%s</a>','instagram':'<a class="btn%s" href="%s" target="_blank" rel="noopener">'+IG+'%s</a>'}
    href={'call':BIZ['phone_tel'],'directions':BIZ['map'],'instagram':BIZ['instagram']}
    btns=''.join(cta[k]%(' primary' if i==0 else '',href[k],e(t['cta'][k])) for i,k in enumerate(HERO_CTAS))
    langs=''.join('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>'%(
        (LINKS_LOCAL if LOCAL else LINKS)[lang][l],l,l,' aria-current="page"' if l==lang else '',l.upper()) for l in LANGS)
    # menú
    def items(its): return ''.join('<div class="it%s"><span class="it-n">%s%s</span><span class="it-p">%s</span></div>'%(' c' if '/' in p else '',e(n),('<span class="it-d">%s</span>'%e(d)) if d else '',e(p)) for n,d,p in its)
    secs=MENU[lang]; cat=lambda s:'<div class="cat"><h4>%s</h4>%s</div>'%(e(s[0]),items(s[1]))
    menu='<div class="cols"><div>%s</div><div>%s</div></div>'%(''.join(cat(s) for s in secs[:2]),''.join(cat(s) for s in secs[2:]))
    # vinos
    wc=WINE_CATS[lang]
    def wine(w):
        n,b,g,z,p,tg=w
        bd=''.join('<span class="badge">%s</span>'%e(t['wine_tags'][x]) for x in tg.split() if x)
        return '<div class="it"><span class="it-n">%s%s<span class="wm">%s · <em>%s – %s</em></span></span><span class="it-p">%s</span></div>'%(e(n),bd,e(b),e(wine_grapes(g,lang)),e(z),e(p))
    wcat=lambda c:'<div class="cat"><h4>%s</h4>%s</div>'%(e(wc[c[0]]),''.join(wine(w) for w in c[1]))
    wd=dict(WINES)
    wines='<div class="cols"><div>%s</div><div>%s</div></div>'%(wcat(('blancs',wd['blancs']))+wcat(('cava',wd['cava'])),wcat(('negres',wd['negres']))+wcat(('orange',wd['orange']))+wcat(('rosats',wd['rosats'])))
    # cervezas
    S=('28 cl','47 cl','56 cl')
    def beer(n,mk,st,abv,pr,gf=False,tag=True):
        st=st.get(lang,'') if isinstance(st,dict) else st
        meta=' · '.join(x for x in [mk,st,abv if abv else '[PENDIENTE: ABV de %s]'%n] if x)
        prs=''.join('<span data-s="%s">%s</span>'%(S[i],P(v)) for i,v in enumerate(pr)) if pr else '<span data-s="">%s</span>'%P('[PENDIENTE: precios de %s]'%n)
        return '<div class="beer"><div class="beer-top"><span class="beer-n">%s%s</span></div><span class="beer-m">%s</span><div class="pr">%s</div></div>'%(e(n),('<span class="badge">%s</span>'%e(t['gf_tag'])) if gf and tag else '',P(meta),prs)
    dr=''.join(beer(n,mk,st,a,pr,gf) for n,mk,st,a,pr,gf in BEERS)
    na=''.join('<div class="it"><span class="it-n">%s<span class="wm in"> · %s</span></span><span class="it-p">%s</span></div>'%(e(n),e(' · '.join(x for x in [m,sz] if x)),P(pr)) for n,m,sz,pr in BEERS_NA)
    beers='<div class="cols"><div><div class="cat"><h4>%s</h4>%s</div></div><div><div class="cat"><h4>%s</h4>%s</div></div></div>'%(
        e(t['beer_draught']),dr,e(t['beer_na']),na)
    pdf=''.join('<a class="pdf" href="%salergenos/alergenos-%s-%s.pdf" target="_blank" rel="noopener">%s <b>%s</b></a>'%(pre,k if k!='plato' else 'por-plato',lang,e(l),t['all_pdf']) if k=='croquetas' else '<a class="pdf" href="%salergenos/alergenos-%s-%s.pdf" target="_blank" rel="noopener">%s <b>%s</b></a>'%(pre,'por-plato' if k=='plato' else 'por-alergeno',lang,e(l),t['all_pdf']) for k,l in t['all_links'])
    pills=''.join('<div class="pillar"><h3>%s</h3><p>%s</p></div>'%(e(a),e(b)) for a,b in t['pillars'])
    tabs=[('menu','menu'),('craft-beer','beer'),('wine','wine'),('allergens','allergens')]
    tabhtml=''.join('<button class="tab" role="tab" id="tab-%s" aria-controls="%s" aria-selected="%s" type="button">%s</button>'%(i,i,'true' if n==0 else 'false',e(t['tabs'][k])) for n,(i,k) in enumerate(tabs))
    panels=('<div class="panel" role="tabpanel" id="menu" aria-labelledby="tab-menu"><h3>%s</h3>%s<p class="note">%s</p></div>'%(e(t['tabs']['menu']),menu,e(t['menu_note'])) if False else
      '<div class="panel" role="tabpanel" id="menu" aria-labelledby="tab-menu"><h3>%s</h3><p class="panel-tag">%s</p>%s</div>'%(e(t['tabs']['menu']),e(t['tagline']),menu)+
      '<div class="panel" role="tabpanel" id="craft-beer" aria-labelledby="tab-craft-beer"><h3>%s</h3>%s</div>'%(e(t['beer_h']),beers)+
      '<div class="panel" role="tabpanel" id="wine" aria-labelledby="tab-wine"><h3>%s</h3><p class="panel-tag">%s</p>%s</div>'%(e(t['wine_h']),e(t['wine_tag']),wines)+
      '<div class="panel" role="tabpanel" id="allergens" aria-labelledby="tab-allergens"><h3>%s</h3><p>%s</p><div class="pdfs">%s</div></div>'%(e(t['all_h']),e(t['all_p']),pdf))
    hrs=''.join('<li><span>%s</span><span>%s</span></li>'%(e(a),e(b)) for a,b in t['hours_rows'])
    ld={"@context":"https://schema.org","@type":"Restaurant","name":"Estraperlo","url":url,"inLanguage":lang,"description":t['desc'],
        "image":DOMAIN+"/assets/og-image.jpg","logo":DOMAIN+"/assets/logo.png","telephone":BIZ['phone_tel'],"sameAs":[BIZ['instagram'],BIZ['facebook']],"hasMap":BIZ['map'],
        "servesCuisine":["Catalan","Tapas","Market cuisine"],"priceRange":"€€","acceptsReservations":False,"hasMenu":url+"#menu",
        "address":{"@type":"PostalAddress","streetAddress":BIZ['street'],"postalCode":BIZ['postal'],"addressLocality":BIZ['city'],"addressCountry":"ES"},
        "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":d,"opens":o,"closes":c} for d,o,c in BIZ['hours']]}
    alts=''.join('<link rel="alternate" hreflang="%s" href="%s">'%(l,DOMAIN+'/'+T[l]['path']) for l in LANGS)+'<link rel="alternate" hreflang="x-default" href="%s/">'%DOMAIN
    nav=''.join('<a href="#%s">%s</a>'%(i,e(t['nav'][k])) for i,k in [('local','local'),('carta','carta'),('visita','visita')])
    fonts=''.join('<link rel="preload" href="%sassets/fonts/%s" as="font" type="font/woff2" crossorigin>'%(pre,f) for f in ['playfair-display-latin-700-normal.woff2','inter-latin-400-normal.woff2'])
    og=DOMAIN+'/assets/og-image.jpg'
    out='''<!DOCTYPE html>
<html lang="%(lang)s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title><meta name="description" content="%(desc)s"><meta name="theme-color" content="#2B3438">
%(fonts)s<link rel="stylesheet" href="%(pre)sassets/style.css">
<link rel="canonical" href="%(url)s">%(alts)s
<meta property="og:type" content="website"><meta property="og:site_name" content="Estraperlo"><meta property="og:title" content="%(title)s"><meta property="og:description" content="%(desc)s"><meta property="og:locale" content="%(locale)s"><meta property="og:url" content="%(url)s"><meta property="og:image" content="%(og)s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="%(ogalt)s">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%(og)s">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48.png"><link rel="icon" type="image/png" sizes="96x96" href="/assets/favicon-96.png"><link rel="icon" type="image/png" sizes="144x144" href="/assets/favicon-144.png"><link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon-192.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<script type="application/ld+json">%(ld)s</script></head>
<body><a class="skip" href="#main">%(skip)s</a>
<header><div class="wrap bar"><a class="brand" href="#top">Estraperlo</a><nav class="nav" id="nav" aria-label="Menu">%(nav)s</nav><div class="lang" role="group" aria-label="%(langlabel)s">%(langs)s</div><button class="burger" type="button" aria-label="%(menubtn)s" aria-expanded="false" aria-controls="nav">☰</button></div></header>
<main id="main"><section class="hero%(herocls)s" id="top">%(herobg)s<div class="wrap hero-grid"><div>
<p class="kicker">%(kicker)s</p><h1>Estraperlo</h1><p class="tag">%(herotag)s</p><p class="lead">%(lead)s</p><div class="btns">%(btns)s</div>
<div class="hero-meta"><span><span class="dot"></span><span id="open-now" data-open="%(o)s" data-closed="%(c)s" data-closes="%(cl)s" data-opens="%(op)s">%(hh)s</span></span><span>%(addr)s</span></div></div></div></section>
<section id="local"><div class="wrap"><div class="sec-h"><p class="kicker">%(lk)s</p><h2>%(lh)s</h2><hr class="rule"></div><p class="intro">%(lp)s</p><div class="pillars">%(pills)s</div><div class="photos2">%(p1)s%(p2)s</div></div></section>
<section id="carta" class="alt"><div class="wrap"><div class="sec-h"><p class="kicker">%(ck)s</p><h2>%(ch)s</h2><hr class="rule"></div><div class="tabs" role="tablist">%(tabs)s</div>%(panels)s<p class="price-note">%(pn)s</p><p class="allnote">%(cp)s</p></div></section>
<section id="visita"><div class="wrap"><div class="sec-h"><p class="kicker">%(vk)s</p><h2>%(vh)s</h2><hr class="rule"></div><div class="visit-grid">%(fach)s<div class="info"><div><h3>%(hrh)s</h3><ul class="hrs">%(hrs)s</ul><p class="small">%(nores)s</p></div><div><h3>%(adh)s</h3><address>%(addr)s</address><div class="btns"><a class="btn primary" href="%(map)s" target="_blank" rel="noopener">%(mapbtn)s</a></div><h3 style="margin-top:2rem">%(coh)s</h3><p><a class="tel" href="tel:%(tel)s">%(telsvg)s%(phone)s</a></p>%(social)s</div></div></div>
<div class="sister"><h3>%(sh)s</h3><p>%(sp)s <strong class="hl">%(shl)s</strong></p><div class="btns sister-row"><a class="btn" href="%(fermin)s" target="_blank" rel="noopener">%(sb)s</a>%(fsocial)s<a class="btn" href="%(fmap)s" target="_blank" rel="noopener">%(fmapbtn)s</a></div></div></div></section></main>
<footer><div class="wrap"><span class="brand">Estraperlo</span><p>%(addr)s · <a class="tel" href="tel:%(tel)s">%(telsvg)s%(phone)s</a></p><p>%(foot)s</p>%(social)s%(legal)s</div></footer>%(widgets)s
<script src="%(pre)sassets/app.js" defer></script></body></html>'''%dict(
        lang=t['html_lang'],title=e(t['title']),desc=html.escape(t['desc']),fonts=fonts,pre=pre,url=url,alts=alts,locale=t['locale'],og=og,ogalt=html.escape(t['og_alt']),
        ld=json.dumps(ld,ensure_ascii=False,separators=(',',':')),skip=e(t['skip']),nav=nav,langlabel=e(t['lang_label']),langs=langs,menubtn=e(t['menu_btn']),
        kicker=e(t['kicker']),herotag=e(t['hero_tag']),tagline=e(t['tagline']),lead=e(t['lead']),btns=btns,o=e(t['open_now']),c=e(t['closed_now']),cl=e(t['closes_at']),op=e(t['opens_at']),hh=e(t['hero_hours']),
        addr=e(BIZ['street']+', '+BIZ['postal']+' '+BIZ['city']),herobg=hero_bg(lang,pre),herocls='' if PHOTOS['hero']['file'] else ' nophoto',lk=e(t['local_kicker']),lh=e(t['local_h']),lp=e(t['local_p']),pills=pills,
        p1=photo('local1',lang,pre),p2=photo('local2',lang,pre),ck=e(t['carta_kicker']),ch=e(t['carta_h']),cp=re.sub(r'(aquí|here)\.$',r'<a href="#allergens">\1</a>.',e(t['carta_p'])),tabs=tabhtml,panels=panels,
        vk=e(t['visita_kicker']),vh=e(t['visita_h']),fach=photo('fachada',lang,pre).replace('class="photo','class="photo fachada'),hrh=e(t['hours_h']),hrs=hrs,nores=e(t['no_res']),
        adh=e(t['address_h']),map=BIZ['map'],mapbtn=e(t['map_btn']),coh=e(t['contact_h']),tel=BIZ['phone_tel'],phone=BIZ['phone_display'],telsvg=TEL,social=social('Estraperlo',BIZ),fsocial=social('Bodega Fermin',FERMIN_BIZ),fmap=html.escape(FERMIN_BIZ['map']),fmapbtn=e(t['sister_map']),
        sh=e(t['sister_h']),sp=e(t['sister_p']),shl=e(t['sister_hl']),fermin=FERMIN[lang],sb=e(t['sister_btn']),foot=e(t['footer']),pn=e(t['price_note']),legal=legal_links(lang),widgets=widgets(lang))
    path=os.path.join(ROOT,t['path'],'index.html'); os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,'w',encoding='utf-8').write(out); return path,len(out.encode())

for l in LANGS:
    build_legal(l); p,n=build(l); print(os.path.relpath(p,ROOT),round(n/1024,1),'KB')
sm=''.join('<url><loc>%s/%s</loc>%s</url>'%(DOMAIN,T[l]['path'],''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s/%s"/>'%(x,DOMAIN,T[x]['path']) for x in LANGS)+'<xhtml:link rel="alternate" hreflang="x-default" href="%s/"/>'%DOMAIN) for l in LANGS)
open(os.path.join(ROOT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">%s</urlset>\n'%sm)
open(os.path.join(ROOT,'robots.txt'),'w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n'%DOMAIN)
u=sorted(set(PENDING)); print('\nPENDIENTES (%d únicos):'%len(u)); [print(' ',x) for x in u]
