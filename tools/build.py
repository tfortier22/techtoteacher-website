import os, sys
OUT = sys.argv[1]
EMAIL="ToddFortier@techtoteacher.com"; PHONE="(309) 264-2941"; TEL="+13092642941"
ADDR="112 Cummings Ct, Creve Coeur, IL 61610"
NAV=[("","Home"),("about/","Our Mission"),("services/","Services"),("speaking/","Speaking &amp; Events"),("watch/","Watch"),("contact/","Contact")]
def page(path, title, desc, body):
    depth = path.count("/")
    r = "../"*depth
    navhtml = "".join(f'<a href="{r}{u}"{" class=\"active\"" if u==path else ""}>{n}</a>' for u,n in NAV)
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://www.techtoteacher.com/{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://www.techtoteacher.com/images/og-image.jpg">
<meta property="og:url" content="https://www.techtoteacher.com/{path}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}css/style.css">
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="logo" href="{r}">Future Educators <span>Forever</span></a>
<button class="menu-toggle" aria-label="Menu" onclick="document.querySelector('.nav').classList.toggle('open')">&#9776;</button>
<nav class="nav">{navhtml}<a class="btn" href="{r}contact/">Book a Consultation</a></nav>
</div></header>
<main>
{body.replace("{R}", r)}
</main>
<footer class="site-footer"><div class="wrap">
<div class="cols">
<div><a class="logo" href="{r}">Future Educators <span>Forever</span></a>
<p>Bridging the gap between automotive industry and education — building the workforce that drives tomorrow.</p>
<em>"Every student deserves a clear path to a successful career."</em>
<div class="socials"><a href="https://www.facebook.com/profile.php?id=61589573123004" target="_blank" rel="noopener">Facebook</a><a href="https://www.instagram.com/futureeducatorsforever" target="_blank" rel="noopener">Instagram</a><a href="https://www.threads.com/@futureeducatorsforever" target="_blank" rel="noopener">Threads</a></div></div>
<div><h4>Services</h4><ul><li><a href="{r}services/">CTE Program Consulting</a></li><li><a href="{r}services/">Industry Presentations</a></li><li><a href="{r}services/">Educator Training</a></li><li><a href="{r}speaking/">Speaking &amp; Events</a></li></ul></div>
<div><h4>Company</h4><ul><li><a href="{r}about/">Our Mission</a></li><li><a href="{r}watch/">Watch</a></li><li><a href="{r}contact/">Contact</a></li></ul></div>
<div><h4>Contact</h4><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:{TEL}">{PHONE}</a></li><li>{ADDR}</li></ul></div>
</div>
<div class="footer-bottom"><span>&copy; <span id="yr">2026</span> Future Educators Forever. All rights reserved.</span><span><a href="{r}privacy/">Privacy Policy</a> &nbsp;·&nbsp; <a href="{r}terms/">Terms of Use</a></span></div>
</div></footer>
<script>document.getElementById('yr').textContent=new Date().getFullYear()</script>
</body>
</html>
'''
    d=os.path.join(OUT,path); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w").write(html)

def yt(id,title): return f'<div class="video-card"><div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{id}" title="{title}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div><h3>{title}</h3></div>'
CTA=lambda eyebrow,h,p,b1,b2: f'<section class="bg-navy center"><div class="wrap"><span class="eyebrow">{eyebrow}</span><h2>{h}</h2><p class="lead">{p}</p><div class="btns" style="justify-content:center">{b1}{b2}</div></div></section>'

# HOME
page("", "Future Educators Forever — CTE Automotive Consulting",
"Future Educators Forever bridges automotive industry and education through CTE consulting, industry presentations, and educator training. Building the workforce that drives tomorrow.", '''
<section class="hero" style="background-image:url({R}images/home-hero.jpg)"><div class="wrap"><div class="hero-inner">
<h1>Improving Education for the Workforce That Drives Tomorrow</h1>
<p>We partner with automotive industry leaders, local businesses, corporate trainers, professors, and CTE educators to provide educator training. Assisting educators to give the best educational experience to their students. We are here to help upskill teachers, presenters, educators, or anyone that wants to deliver meaningful, relatable, and memorable content. We build our programs to ensure that they give everyone a direct path to a meaningful career.</p>
<div class="btns"><a class="btn" href="{R}services/">Explore Our Services</a><a class="btn ghost" href="{R}about/">Our Mission</a></div>
</div></div></section>
<div class="stats"><div class="wrap grid g4">
<div class="stat"><b>30+</b><small>Years of Experience</small></div>
<div class="stat"><b>5,000+</b><small>Lectures Delivered</small></div>
<div class="stat"><b>1500+</b><small>Students Impacted</small></div>
<div class="stat"><b>Countless</b><small>Lives Changed</small></div>
</div></div>
<section><div class="wrap">
<div class="center"><span class="eyebrow">What We Do</span><h2>Expertise That Moves Education Forward</h2></div>
<div class="grid g3" style="margin-top:48px">
<div class="card"><img src="{R}images/service-training.jpg" alt="Educator training session"><div class="body"><div class="num">01</div><h3>Educator Training &amp; Development</h3>
<p>Professional development that transforms instructors/presenters into industry-connected educators. Our training programs bring real-world knowledge into the training environment — equipping educators with the skills, tools, and industry relationships to prepare students for high-demand careers.</p>
<ul class="checks"><li>Industry immersion programs</li><li>Curriculum modernization</li><li>Ongoing coaching &amp; support</li></ul></div></div>
<div class="card"><img src="{R}images/service-presentations.jpg" alt="Industry presentation"><div class="body"><div class="num">02</div><h3>CTE and Automotive Industry Lectures</h3>
<p>Compelling, relevant, practical lectures that transform anyone into a true educator. We translate all aspects of today's learning environment into actionable insights. You will not find any canned answers, no AI, no 300-page textbook on curriculum and instruction — just the best practices from 30+ years as an educator. Helping our education partners understand how to invest in their CTE education and why it matters.</p>
<ul class="checks"><li>Tools you can put to work today</li><li>Industry-education alignment</li><li>Keynotes &amp; panel sessions</li></ul></div></div>
<div class="card"><img src="{R}images/service-consulting.jpg" alt="CTE program consulting"><div class="body"><div class="num">03</div><h3>CTE Program Consulting</h3>
<p>We work directly with school districts and CTE directors to design, evaluate, and strengthen automotive and Career &amp; Technical Education programs. From curriculum alignment to industry partnerships, we help programs achieve accreditation, attract students, and deliver real career outcomes.</p>
<ul class="checks"><li>Program design &amp; evaluation</li><li>Industry partnership development</li><li>Accreditation support</li></ul></div></div>
</div>
<div class="center" style="margin-top:40px"><a class="btn outline" href="{R}services/">Learn More</a></div>
</div></section>
<section class="bg-deep"><div class="wrap" style="max-width:900px">
<blockquote>&ldquo;The automotive industry needs skilled workers. Students need careers. CTE is the bridge — and we're here to make it stronger.&rdquo;</blockquote>
<p style="color:rgba(255,255,255,.8)">When industry and education work together, students win. We've spent over 30 years building those connections — one program, one presentation, one educator at a time.</p>
</div></section>
<section class="bg-alt"><div class="wrap" style="max-width:900px">
<div class="center"><span class="eyebrow">In the News</span><h2>Featured Coverage</h2></div>
<div class="video" style="margin-top:32px"><iframe src="https://www.youtube-nocookie.com/embed/DzVl34IYVkE" title="Featured coverage" loading="lazy" allowfullscreen></iframe></div>
</div></section>
''' + CTA("Get in Touch","Ready to Strengthen Your CTE Program?","Whether you're a school district looking to elevate your automotive program or an industry partner ready to invest in the next generation — let's start the conversation.",'<a class="btn" href="{R}contact/">Contact Us</a>','<a class="btn ghost" href="{R}services/">View Services</a>'))

# ABOUT
page("about/","Our Mission — CTE Automotive Education | Future Educators Forever",
"Meet Todd Fortier and the mission behind Future Educators Forever — 30+ years bridging automotive industry expertise and CTE classroom education across the United States.",'''
<section class="hero short" style="background-image:url({R}images/about-hero.jpg)"><div class="wrap"><div class="hero-inner">
<span class="eyebrow">Our Mission</span>
<h1>Empower anyone that wants to pass on knowledge to have the tools to do so.</h1>
<p>Future Educators Forever was founded on the core value that the student is always first, no exceptions. We hold true to the belief that the demands for skilled trades can only be filled through quality education. When industry professionals and educators work together, students win — and the workforce wins with them.</p>
</div></div></section>
<section><div class="wrap split">
<div><video src="{R}images/founder.mp4" controls playsinline preload="metadata" poster="{R}images/founder-poster.jpg"></video>
<p style="margin-top:18px"><b style="font-family:var(--serif);font-size:2.2rem;color:var(--amber)">30+</b> &nbsp;Years Bridging Industry &amp; Education</p></div>
<div><h2>Driven by Purpose. Built on Experience.</h2>
<p>Future Educators Forever was born from a single presentation by our founder Todd Fortier to a group of Automotive Instructors. The premise is simple: CTE education is very different than traditional education. Todd has since retired from the community college setting to pursue his new mission to upskill educators.</p>
<p>We've spent over 30 years building those bridges — consulting with school districts, training educators, and presenting to industry leaders who want to invest in the next generation of automotive professionals.</p></div>
</div></section>
<section class="bg-alt"><div class="wrap">
<div class="center"><span class="eyebrow">What We Stand For</span><h2>Our Core Values</h2></div>
<div class="grid g4" style="margin-top:40px">
<div class="value"><h3>Student-First Thinking</h3><p>Every decision we make starts with one question: does this create a better path for students? If the answer is yes, we move forward.</p></div>
<div class="value"><h3>Practical, Real-World Focus</h3><p>Theory matters, but hands-on skills win jobs. We help programs stay current with industry technology, tools, and expectations.</p></div>
<div class="value"><h3>Excellence in Education</h3><p>We hold CTE programs to the highest standards — because students deserve instruction that reflects the real demands of the automotive industry.</p></div>
<div class="value"><h3>Industry Partnership</h3><p>Strong programs are built on strong relationships. We connect educators with the industry professionals who can make their classrooms come alive.</p></div>
</div></div></section>
<section><div class="wrap split">
<div><span class="eyebrow">Credentials &amp; Experience</span><h2>Expertise You Can Trust</h2>
<p>Our work is grounded in real experience — whether it is from a classroom, in shops, from conference stages across the country or the fairground. We bring experience to every situation.</p></div>
<ul class="checks">
<li>30 years experience as a community college professor</li>
<li>10 years as an independent repair facility technician and General Manager</li>
<li>Industry and education liaison for workforce initiatives</li>
<li>Union leadership including Faculty President and Interest-Based Bargaining</li>
<li>20 years as a volunteer firefighter, serving the last six years as Chief (retired 2020)</li>
</ul></div></section>
''' + CTA("Work With Us","Ready to Strengthen Your CTE Program?","Whether you're a school district, an automotive company, or an educator looking to grow — we'd love to connect and explore how we can work together.",'<a class="btn" href="{R}contact/">Contact Us</a>','<a class="btn ghost" href="{R}services/">View Services</a>'))

# SERVICES
page("services/","CTE Consulting &amp; Educator Training Services | Future Educators Forever",
"Educator training, CTE program consulting, and automotive industry presentations grounded in 30+ years of real classroom and industry experience.",'''
<section class="hero short" style="background-image:url({R}images/services-hero.jpg)"><div class="wrap"><div class="hero-inner">
<span class="eyebrow">What We Offer</span>
<h1>Services Built for Educators, Industry, and Students</h1>
<p>Every engagement is grounded in 30+ years of real classroom and industry experience — no canned answers, no textbook theory. We deliver the things we have seen work. We are constantly developing new ideas to put into practice. When something doesn't work we take great pride in the opportunity to try something else, until we find the solution that fits the situation best.</p>
</div></div></section>
<section><div class="wrap">
<div class="value" style="max-width:860px;margin:0 auto 64px"><h2>Consultation First</h2><p>We cannot deliver what you need until we can agree on what you need. All trainings are tailored for the audience that is receiving them. There is never a charge for having a conversation. <a href="{R}contact/">Contact us today.</a></p></div>
<div class="split" style="margin-bottom:72px"><img src="{R}images/service-training.jpg" alt="Educator training"><div><span class="num">01</span><h2>Educator Training &amp; Development</h2><p>Professional development that transforms instructors and presenters into educators. Our training programs bring real-world knowledge into the training environment — equipping educators with the skills, tools, and industry relationships to prepare students for high-demand careers.</p></div></div>
<div class="split" style="margin-bottom:72px"><div><span class="num">02</span><h2>CTE &amp; Automotive Industry Presentations</h2><p>Compelling, relevant, and practical presentations that transform anyone into a true educator. We translate all aspects of today's learning environment into actionable insights — no canned answers, no AI, no 300-page textbook. Just the best practices from 30+ years as an educator.</p></div><img src="{R}images/service-presentations.jpg" alt="Industry presentation"></div>
<div class="split"><img src="{R}images/service-consulting.jpg" alt="CTE program consulting"><div><span class="num">03</span><h2>CTE Program Consulting</h2><p>We work directly with school districts and CTE directors to design, evaluate, and strengthen automotive and Career &amp; Technical Education programs. From curriculum alignment to industry partnerships, we help programs achieve accreditation, attract students, and deliver real career outcomes.</p></div></div>
</div></section>
<section class="bg-alt"><div class="wrap">
<div class="center"><span class="eyebrow">The Difference</span><h2>Why Future Educators Forever?</h2><p class="lead">We don't consult from a distance. Every recommendation comes from someone who has stood in front of a classroom, worked in a shop, and built programs from the ground up. This is a partnership — we do not have success until you do.</p></div>
<div class="grid g4" style="margin-top:40px">
<div class="value"><h3>Real Experience</h3><p>30 years as a community college professor and 10 years as a repair facility technician and General Manager.</p></div>
<div class="value"><h3>No Fluff</h3><p>No AI-generated content, no recycled slides. Every engagement is built around your specific program and students.</p></div>
<div class="value"><h3>Student-First</h3><p>Every recommendation starts with one question: does this create a better path for students?</p></div>
<div class="value"><h3>Industry Connected</h3><p>Deep relationships with automotive industry partners who are ready to invest in the next generation of professionals.</p></div>
</div></div></section>
''' + CTA("Work With Us","Ready to Get Started?","Whether you need a single presentation or a full program overhaul — let's talk about what your students need.",'<a class="btn" href="{R}contact/">Contact Us</a>','<a class="btn ghost" href="{R}speaking/">Speaking &amp; Events</a>'))

# SPEAKING
page("speaking/","CTE Automotive Speaker &amp; Keynotes — Todd Fortier | Future Educators Forever",
"Book Todd Fortier for keynotes, panel discussions, student assemblies, and professional development workshops on CTE automotive education.",'''
<section class="hero short" style="background-image:url({R}images/service-presentations.jpg)"><div class="wrap"><div class="hero-inner">
<span class="eyebrow">Speaking &amp; Events</span>
<h1>Bringing Automotive Education to Life</h1>
<p>Engaging keynotes, panel discussions, and live presentations that inspire students, educators, and industry leaders alike.</p>
<div class="btns"><a class="btn" href="{R}contact/">Book Todd</a></div>
</div></div></section>
<section><div class="wrap" style="max-width:900px">
<h2>A Speaker Who Has Lived It</h2>
<p class="lead">With over 30 years in automotive education and industry, Todd Fortier brings authentic, firsthand experience to every stage. His presentations go beyond theory — they connect real-world shop floors to real classroom outcomes, leaving every audience with actionable insight and renewed purpose.</p>
</div></section>
<section class="bg-alt"><div class="wrap">
<div class="center"><span class="eyebrow">Presentation Formats</span><h2>How We Show Up</h2></div>
<div class="grid g2" style="margin-top:40px">
<div class="value"><h3>Keynote Presentations</h3><p>High-energy, story-driven keynotes tailored for educator conferences, industry summits, and CTE program events. Topics range from The 3 Cs of Students, Making it memorable, Retain do not detain, industry alignment, capturing your students, industry retention, and all other challenges to the future of automotive education.</p></div>
<div class="value"><h3>Panel Discussions</h3><p>Moderated or participant roles in panel formats exploring the intersection of industry needs and educational outcomes. Ideal for career fairs, advisory board meetings, and regional CTE events.</p></div>
<div class="value"><h3>Student Assemblies</h3><p>Motivational presentations designed specifically for CTE students — exploring career pathways, industry expectations, and the real value of technical education.</p></div>
<div class="value"><h3>Professional Development Workshops</h3><p>Hands-on, interactive sessions for educators looking to strengthen their CTE programs, align curriculum with industry standards, and build stronger employer partnerships.</p></div>
</div></div></section>
<section><div class="wrap" style="max-width:900px">
<span class="eyebrow">What We Talk About</span><h2>Topics We Cover</h2>
<ul class="checks topics">
<li>Closing the gap between industry and CTE classrooms</li><li>Building employer partnerships that last</li><li>Motivating the next generation of automotive technicians</li><li>Curriculum alignment with real-world industry standards</li><li>The future of CTE in a rapidly evolving industry landscape</li><li>Creating student success pathways from classroom to career</li>
</ul></div></section>
<section class="bg-alt"><div class="wrap" style="max-width:980px">
<div class="center"><span class="eyebrow">On the Calendar</span><h2>Upcoming Engagements</h2><p class="lead">Speaking engagements are scheduled throughout the year at conferences, schools, and industry events. Contact us to inquire about availability or to book a presentation for your next event.</p></div>
<div class="event" style="margin-top:40px">
<span class="tag">Speaker / Trainer</span><span class="tag">Session Code: E3-D3</span>
<h3 style="font-size:1.9rem;margin-top:16px">The 3C's of Education</h3>
<p><b>VISION Hi-Tech Training &amp; Expo 2027 — "No Excuses. Just Train."</b></p>
<div class="meta">
<div><span>Date &amp; Time</span>Friday, March 5, 2027<br>1:00 PM – 5:00 PM CST</div>
<div><span>Venue</span>Overland Park Convention Center<br>Overland Park, Kansas</div>
<div><span>Event</span>VISION 2027<br>Hi-Tech Training &amp; Expo</div>
</div>
<p><b>Speaker: Todd Fortier</b></p>
<p>This course helps you use the diagnostic mindset of a technician to design effective training, professional development, employee growth, and education for automotive technicians. Because Career and Technical Education differs significantly from traditional education, the course addresses the specific challenges of teaching in the automotive industry and offers a new way to think about developing both new and experienced technicians.</p>
<p>Whether you have no training experience or 30 years of it, you will gain practical, repeatable, and memorable tools for delivering content effectively and pursuing continuous quality improvement — no fluff, just the good stuff.</p>
<p>I created this course after 30 years of frustration with ineffective training practices I had heard about and witnessed. By pulling back the curtain on those practices, I aim to help change how we share information across our constantly evolving industry. Anyone can teach, but becoming an educator takes work. Come learn how to put in that work.</p>
<a class="btn outline" href="https://visionkc.com/" target="_blank" rel="noopener">Learn about VISION</a>
</div></div></section>
''' + CTA("Book a Speaker","Book Todd for Your Next Event","Whether you're planning a conference, a school assembly, or a professional development day, we'd love to bring this message to your audience. Reach out to discuss availability and topics.",'<a class="btn" href="{R}contact/">Get in Touch</a>','<a class="btn ghost" href="{R}watch/">Watch Todd in Action</a>'))

# WATCH
def vsec(eyebrow, vids, alt=False):
    return f'<section{" class=\"bg-alt\"" if alt else ""}><div class="wrap"><span class="eyebrow">{eyebrow}</span><h2>{eyebrow.title().replace("Cte","CTE")}</h2><div class="grid g2" style="margin-top:32px">' + "".join(yt(i,t) for i,t in vids) + '</div></div></section>'
page("watch/","Watch Todd in Action — Future Educators Forever",
"Short clips from Todd Fortier's talks on teaching, diagnosing students like a technician, and why Career and Technical Education matters.",'''
<section class="hero short" style="background-image:url({R}images/service-training.jpg)"><div class="wrap"><div class="hero-inner">
<span class="eyebrow">Watch</span><h1>Watch Todd in Action</h1>
<p>Short clips from Todd's talks on teaching, diagnosing students like a technician, and why Career and Technical Education matters.</p>
</div></div></section>
''' + vsec("Lessons for Educators",[("fHKFj16PWAA","I Recorded My First Lecture. Big Mistake."),("IrNcbzECbTY","The Mistake I Still Own as a Teacher"),("uCuoIJEtlrY","The Subway Door Experiment"),("ij-eykF4oVY","It's Not Failure. It's Time-Release Success.")])
  + vsec("Thinking Like a Technician",[("dUAnAtS5_2I","Is the Car the Problem?"),("kv1Kss7pAuk","Verify the Customer Concern... With Students")],True)
  + vsec("Why CTE Matters",[("JWQNoFf5VTE","What's He Going to Do With His Life? Make More Money Than You"),("P0250Qdxbhc","Educated Into Poverty? Why I Teach CTE")])
  + CTA("Book a Speaker","Book Todd for Your Next Event","Ready to bring these ideas to your team, school, or conference? Todd is available for keynotes, workshops, panel discussions, and student assemblies.",'<a class="btn" href="{R}contact/">Get in Touch</a>','<a class="btn ghost" href="{R}speaking/">Speaking &amp; Events</a>'))

# CONTACT  (form action set once a form service is chosen)
page("contact/","Contact Us — Start a Free Conversation | Future Educators Forever",
"There is never a charge for having a conversation. Contact Future Educators Forever about CTE consulting, educator training, and speaking.",f'''
<section class="hero short" style="background-image:url({{R}}images/contact-hero.jpg)"><div class="wrap"><div class="hero-inner">
<span class="eyebrow">Get in Touch</span><h1>Let's Start a Conversation</h1>
<p>There is never a charge for having a conversation. Reach out and let's talk about what you need.</p>
</div></div></section>
<section><div class="wrap split" style="align-items:start">
<div><span class="eyebrow">Contact</span><h2>We'd Love to Hear From You</h2>
<p>Whether you're a school district looking to strengthen your CTE program, an automotive industry partner ready to invest in the next generation, or an educator who wants to grow — we're here to listen first.</p>
<div class="contact-item"><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div>
<div class="contact-item"><span>Phone</span><a href="tel:{TEL}">{PHONE}</a></div>
<div class="contact-item"><span>Based In</span>Creve Coeur, IL — Serving educators, students, and industry wherever demand takes us.</div>
<div class="info-box"><h3>No charge for a conversation.</h3><p style="margin:0">We cannot deliver what you need until we can agree on what you need. Reach out — there's no obligation.</p></div>
</div>
<div class="value"><h2 style="font-size:1.8rem">Send a Message</h2>
<!-- Form handled by FormSubmit.co (free). First submission sends an activation email to the address below. -->
<form method="POST" action="https://formsubmit.co/{EMAIL}">
<input type="hidden" name="_subject" value="New message from techtoteacher.com">
<input type="hidden" name="_next" value="https://www.techtoteacher.com/contact/thanks/">
<input type="hidden" name="_template" value="table">
<input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off">
<div class="field"><label for="name">Full Name *</label><input id="name" name="name" required placeholder="Your full name"></div>
<div class="field"><label for="email">Email Address *</label><input id="email" name="email" type="email" required placeholder="you@organization.com"></div>
<div class="field"><label for="org">Organization / School District</label><input id="org" name="organization" placeholder="Your school, district, or company"></div>
<div class="field"><label for="msg">Message *</label><textarea id="msg" name="message" required placeholder="Tell us about your program and what you're looking for..."></textarea></div>
<button class="btn" type="submit">Send Message</button>
</form></div>
</div></section>
''')
print("built")

# LEGAL
import html as _h
def legal(src):
    out=[];inlist=False
    for ln in open(src).read().splitlines():
        if not ln.strip(): continue
        if ln.startswith("- "):
            if not inlist: out.append("<ul>"); inlist=True
            out.append(f"<li>{ln[2:]}</li>"); continue
        if inlist: out.append("</ul>"); inlist=False
        if ln.startswith("### "): out.append(f"<h3>{ln[4:]}</h3>")
        elif ln.startswith("## "): out.append(f"<h2>{ln[3:]}</h2>")
        elif ln.startswith("*"): out.append(f"<p><em>{ln.strip('*')}</em></p>")
        else: out.append(f"<p>{ln}</p>")
    if inlist: out.append("</ul>")
    return "\n".join(out)
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),"legal")
for slug,title,h in [("privacy","Privacy Policy","Future Educators Forever Privacy Notice"),("terms","Terms of Use","Future Educators Forever Terms of Use")]:
    page(slug+"/", title+" | Future Educators Forever", title+" for techtoteacher.com.",
      f'<section><div class="wrap legal" style="max-width:860px"><h1 style="font-size:2.6rem">{h}</h1>'+legal(os.path.join(G,slug+".txt")).replace("ToddFortier@techtoteacher.com",'<a href="mailto:ToddFortier@techtoteacher.com">ToddFortier@techtoteacher.com</a>')+'</div></section>')
page("contact/thanks/","Thank You | Future Educators Forever","Thanks for reaching out.",'<section class="center"><div class="wrap" style="max-width:760px"><span class="eyebrow">Message Sent</span><h1>Thank You!</h1><p class="lead">Your message is on its way. Todd will get back to you soon.</p><div class="btns" style="justify-content:center"><a class="btn" href="{R}">Back to Home</a></div></div></section>')
print("legal built")
