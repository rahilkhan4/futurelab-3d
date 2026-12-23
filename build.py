import json
SITE="https://rahilkhan4.github.io/futurelab-3d"   # change, then run: python build.py
def page(f,title,desc,body,extra=""):
    url=SITE+"/"+("" if f=="index.html" else f)
    nav="".join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in [("index.html","Home"),("lab.html","Virtual Lab"),("founder.html","Founder"),("contact.html","Contact")])
    ld=json.dumps({"@context":"https://schema.org","@type":"WebSite","name":"FutureLab 3D","url":SITE,"description":desc})
    open("site/"+f,"w").write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/img/founder.jpg">
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="style.css"><script type="application/ld+json">{ld}</script></head>
<body><header><a class="logo" href="index.html">⚛ FutureLab 3D</a><nav>{nav}</nav><select id="lang" aria-label="Language"><option value="en">English</option><option value="hi">हिन्दी</option><option value="ur">اردو</option></select></header>
<main>{body}</main><footer><a href="founder.html">About</a><a href="contact.html">Contact</a><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms</a><p>© 2026 FutureLab 3D</p></footer>
<script src="config.js"></script><script src="app.js"></script>{extra}</body></html>''')
three='<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script src="scene.js"></script>'
labs=[("Physics Lab","Electric circuit is ready to try."),("Chemistry Lab","Coming Soon"),("Biology Lab","Coming Soon"),("Space and Astronomy Lab","Coming Soon")]
cards="".join(f'<article><h3>{n}</h3><p>{s}</p></article>' for n,s in labs)
page("index.html","FutureLab 3D – Free Online Virtual Science Lab | Interactive 3D Learning","Explore science with FutureLab 3D. Discover interactive 3D science learning experiences, virtual experiments, and student-friendly explanations for Physics, Chemistry, Biology, and Space Science.",
f'''<section class="hero"><div><h1 data-t="hero">Explore Science. Experience the Future.</h1><p data-t="sub">A virtual science lab where you can turn things on, rotate them and see how they work.</p><a class="btn" href="lab.html" data-t="enter">Enter Virtual Lab</a></div><div id="atom" class="scene" role="img" aria-label="Rotating 3D model of an atom"></div></section>
<h2>Learning categories</h2><div class="grid">{cards}</div>
<h2>How it works</h2><ol><li>Open an experiment.</li><li>Change something and watch what happens.</li><li>Read the explanation and take the quiz.</li></ol>
<h2>Why use it</h2><p>See ideas that are hard to picture from a textbook diagram, and try them safely as often as you like.</p>
<h2>Meet the founder</h2><p>FutureLab 3D was started by Rahil Shameem, a student. <a href="founder.html">Read his story</a></p>
<h2>Support</h2><p>Found a problem or have an idea? <a href="contact.html">Talk to Rahil</a> <button class="btn alt" id="wa">WhatsApp Support</button> <span id="wamsg" role="status"></span></p>''',three)
page("lab.html","Virtual Lab: 3D Electric Circuit | FutureLab 3D","Turn a 3D circuit on and off, watch the bulb respond and test yourself. More science labs are coming soon.",
f'''<h1>Virtual Science Lab</h1><div class="grid">{cards}</div>
<h2>Electric circuit (Physics)</h2><div id="circuit" class="scene" role="img" aria-label="3D circuit with battery, wires, bulb and switch"></div>
<p><button class="btn" id="sw" aria-pressed="false">Turn switch ON</button> <b id="state" role="status">Circuit open. Bulb is off.</b></p><p>Drag the model to rotate it.</p>
<h3>Steps</h3><ol><li>Look at the open gap at the switch.</li><li>Turn the switch ON and watch the bulb and moving charges.</li><li>Turn it OFF and compare.</li></ol>
<p data-t="explain">A bulb lights only when the path is complete. The battery pushes charge around the closed loop. An open switch breaks the path.</p>
<p>The moving dots show conventional current (from + to −). Electrons actually drift the opposite way.</p>
<p class="note">This is a simulation. Do real electrical work only with a teacher or responsible adult, and never use mains electricity.</p>
<h3>Quiz</h3><div id="quiz"></div><p id="progress" role="status"></p>''',three)
story=["FutureLab 3D is an educational technology project founded by Rahil Shameem, a student who believes that learning science should be more interesting, practical, and accessible for everyone.",
"The idea came from observing the problems students face while learning science. Many study concepts through textbooks and diagrams, but may struggle to imagine how things actually work in real life.",
"Rahil wanted to explore a way of learning where students could see, interact with, and experience scientific concepts instead of only reading about them.",
"The platform aims to bring science closer to students from Class 6 to 12 and ITI learners through interactive 3D visualizations, virtual experiments and easy explanations. It plans to grow across Physics, Chemistry, Biology and Space Science.",
"As a student himself, Rahil understands that learning can be challenging. FutureLab 3D is a growing project, and its journey is still continuing."]
me=["Hello, I'm Rahil Shameem, a student and the founder of FutureLab 3D.","The idea for this project came from observing the difficulties students face while understanding science. I wanted to explore a way to make learning more visual, interactive, and interesting.","That thought inspired me to start FutureLab 3D.","I'm still learning, improving my skills, and working towards building something useful for students. My goal is to make science easier to explore through technology and interactive 3D experiences.","I believe every student deserves the opportunity to learn, experiment, and discover new things.","Let's explore the future of learning together!"]
P=lambda a:"".join(f"<p>{x}</p>" for x in a)
tl=[("The idea","Observing students' learning difficulties."),("The vision","Make science more visual and interactive."),("The beginning","Starting FutureLab 3D as a student project."),("The journey ahead","Adding more experiments, learning tools and student support.")]
page("founder.html","About Rahil Shameem, Founder | FutureLab 3D","Meet Rahil Shameem, the student who founded FutureLab 3D, and read why he started it.",
f'''<h1>Meet the Founder of FutureLab 3D</h1><figure><img src="img/founder.jpg" width="900" height="900" alt="Portrait of Rahil Shameem, founder of FutureLab 3D"><figcaption>Rahil Shameem</figcaption></figure>{P(story)}
<blockquote>"A better way to learn begins with the courage to build something new."</blockquote><h2>A little about me</h2>{P(me)}<h2>Founder journey</h2><ol class="time">{"".join(f"<li><b>{a}</b><br>{b}</li>" for a,b in tl)}</ol>''')
opts="".join(f"<option>{o}</option>" for o in ["Website problem","Suggest an experiment","Collaboration","General feedback"])
page("contact.html","Talk to Rahil | Contact FutureLab 3D","Report a problem, suggest an experiment or send feedback to FutureLab 3D.",
f'''<h1>Talk to Rahil</h1><form id="contact"><label>Name<input name="name" required maxlength="80"></label><label>Email<input name="email" type="email" required maxlength="120"></label><label>Category<select name="category">{opts}</select></label><label>Subject<input name="subject" required maxlength="120"></label><label>Message<textarea name="message" rows="5" required minlength="10" maxlength="2000"></textarea></label><input name="website" class="hp" tabindex="-1" autocomplete="off"><button class="btn">Send message</button><p id="sent" role="status"></p></form>''')
page("privacy.html","Privacy Policy | FutureLab 3D","How FutureLab 3D handles information.",'''<h1>Privacy Policy</h1><p>The contact form stores your name, email and message in our database so we can respond. AI chat messages are processed by Cloudflare to produce replies; we do not save them in our database. Quiz progress stays in your browser. Fonts and libraries load from Google Fonts and public CDNs. To have a message deleted, ask through the contact form. Students under 18 should ask a parent or guardian before sending personal details.</p>''')
page("terms.html","Terms of Use | FutureLab 3D","Terms for using FutureLab 3D.",'''<h1>Terms of Use</h1><p>FutureLab 3D is for learning. Simulations are simplified, and AI answers can be wrong, so check them with your teacher or textbook. Do real experiments only under proper supervision. Do not misuse the site or send abusive messages.</p>''')
pages=["","lab.html","founder.html","contact.html","privacy.html","terms.html"]
open("site/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE}/{p}</loc></url>" for p in pages)+"</urlset>")
open("site/robots.txt","w").write(f"User-agent: *\nDisallow: /admin.html\nSitemap: {SITE}/sitemap.xml\n")
