import re, os, sys, shutil
SRC, OUT = sys.argv[1], sys.argv[2]
IMG = {'pages/home/hero':'home-hero.jpg','pages/home/service-training':'service-training.jpg','pages/home/service-presentations':'service-presentations.jpg','pages/home/service-consulting':'service-consulting.jpg','pages/about/hero':'about-hero.jpg','pages/about/mission':'about-mission.jpg','pages/services/hero':'services-hero.jpg','pages/contact/hero':'contact-hero.jpg','logo/horizontal':'logo.png','og-image':'og-image.jpg','pages/about/founder':'founder.mp4'}
PAGES = {'home':'','about':'about/','services':'services/','speaking':'speaking/','watch':'watch/','contact':'contact/','privacy':'privacy/','terms':'terms/'}
EMAIL='ToddFortier@techtoteacher.com'
MENU_LINKS=[('/', 'Home'),('/about','Our Mission'),('/services','Services'),('/speaking','Speaking &amp; Events'),('/watch','Watch'),('/contact','Contact')]
X_ICON='<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-x"><path d="M18 6 6 18"></path><path d="m6 6 12 12"></path></svg>'
SCRIPT = '''<script>
(function(){
var h=document.querySelector('header');
function s(){var on=window.scrollY>20;h.classList.toggle('shadow-lg',on);h.classList.toggle('py-3',on);h.classList.toggle('py-5',!on);}
window.addEventListener('scroll',s,{passive:true});s();
var b=document.querySelector('[aria-label="Toggle menu"]'),m=document.getElementById('mobile-menu'),open=b.innerHTML;
b.addEventListener('click',function(){var hid=m.hasAttribute('hidden');if(hid){m.removeAttribute('hidden');b.innerHTML=%r;}else{m.setAttribute('hidden','');b.innerHTML=open;}});
var els=document.querySelectorAll('[data-reveal]');
if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches){els.forEach(function(e){e.classList.add('in')});return;}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{rootMargin:'0px 0px -40px 0px'});
els.forEach(function(e){io.observe(e)});
var y=document.querySelectorAll('[data-year]');y.forEach(function(e){e.textContent=new Date().getFullYear()});
})();
</script>''' % X_ICON
REVEAL_CSS = '<style>html.js [data-reveal]{opacity:0;transition:opacity .65s ease-out,transform .65s ease-out}html.js [data-reveal="up"]{transform:translateY(32px)}html.js [data-reveal].in{opacity:1;transform:none}[hidden]{display:none!important}</style>'

def convert(name, path):
    h = open(os.path.join(SRC, name+'.html'), encoding='utf-8').read()
    depth = path.count('/'); R = '../'*depth or './'
    # scripts: keep only ld+json
    h = re.sub(r'<script(?![^>]*application/ld\+json)[^>]*>.*?</script>', '', h, flags=re.S)
    h = re.sub(r'<link rel="modulepreload"[^>]*>\s*', '', h)
    h = re.sub(r'<link rel="preload" as="image"[^>]*/?>', '', h)
    h = re.sub(r'<link rel="icon"[^>]*>', '', h)
    h = re.sub(r'<link rel="stylesheet"[^>]*href="/assets/index-[^"]+\.css"[^>]*>', f'<link rel="stylesheet" href="{R}css/site.css">'+REVEAL_CSS, h)
    h = h.replace('<html', '<html class="js-pending"', 1) if False else h
    h = re.sub(r'(<head[^>]*>)', r'\1<script>document.documentElement.classList.add("js")</script>', h, count=1)
    # absolute meta urls
    h = re.sub(r'https://(?:www\.)?techtoteacher\.com/airo-assets/images/([a-z/\-]+)', lambda m: 'https://www.techtoteacher.com/images/'+IMG.get(m.group(1), m.group(1)), h)
    h = h.replace('https://techtoteacher.com/', 'https://www.techtoteacher.com/')
    # founder video
    h = re.sub(r'<img src="/airo-assets/images/pages/about/founder"[^>]*?class="([^"]*)"[^>]*/>', lambda m: f'<video src="{R}images/founder.mp4" class="{m.group(1)}" autoplay muted loop playsinline preload="metadata" poster="{R}images/founder-poster.jpg"></video>', h)
    h = re.sub(r'/airo-assets/images/([a-z/\-]+)', lambda m: R+'images/'+IMG[m.group(1)], h)
    # internal links
    def lk(m):
        p = m.group(1)
        if p == '': return f'href="{R}"'
        return f'href="{R}{p}/"'
    h = re.sub(r'href="/([a-z\-]*)"', lk, h)
    # reveal animations
    def rv(m):
        st = m.group(1); kind = 'up' if 'translateY(32px)' in st else 'fade'
        rest = ';'.join(x for x in st.split(';') if x and x not in ('opacity:0','transform:translateY(32px)'))
        return (f' style="{rest}"' if rest else '') + f' data-reveal="{kind}"'
    h = re.sub(r' style="([^"]*opacity:0(?![.\d])[^"]*)"', rv, h)
    # small copy fixes
    h = h.replace('todays learning', "today's learning").replace('curriculumn', 'curriculum').replace("talk about what your needs", "talk about what you need")
    # contact form
    h = h.replace('<form class="flex flex-col gap-5" noValidate="">', f'<form class="flex flex-col gap-5" method="POST" action="https://formsubmit.co/{EMAIL}"><input type="hidden" name="_subject" value="New message from techtoteacher.com"><input type="hidden" name="_next" value="https://www.techtoteacher.com/contact/thanks/"><input type="hidden" name="_template" value="table">')
    h = h.replace('name="_gotcha"', 'name="_honey"')
    # mobile menu
    links = ''.join(f'<a class="text-sm font-medium py-1 transition-colors {"text-accent" if (u.strip("/")+"/" if u!="/" else "")==path else "text-white/90"}" href="{R}{u.strip("/")+"/" if u!="/" else ""}">{t}</a>' for u,t in MENU_LINKS)
    menu = f'<div id="mobile-menu" hidden class="md:hidden bg-primary border-t border-white/10 px-6 py-4 flex flex-col gap-4">{links}<a class="mt-2 px-5 py-2.5 bg-accent text-white text-sm font-semibold rounded text-center" href="{R}contact/">Book a Consultation</a></div>'
    h = h.replace('</button></div></header>', '</button></div>'+menu+'</header>', 1)
    h = h.replace('</body>', SCRIPT+'</body>')
    assert 'airo-assets' not in h.replace('airo-app-builder',''), name
    d = os.path.join(OUT, path); os.makedirs(d, exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(h)
    return h

for n,p in PAGES.items(): convert(n,p)
print('ok')
