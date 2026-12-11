from pathlib import Path

ROOT = Path(__file__).parent

def pic(name, alt, cls=""):
    klass = f' class="{cls}"' if cls else ""
    return f'<img src="assets/media/{name}.webp" alt="{alt}" loading="lazy"{klass}>'

def header():
    return '''<header class="site-header site-header--solid"><div class="nav-wrap"><a class="brand" href="index.html" aria-label="Zeng Hao home">ZH<span>.</span></a><button class="nav-toggle" aria-expanded="false" aria-label="Open navigation">☰</button><nav class="main-nav" aria-label="Main navigation"><a href="index.html">Home</a><a href="index.html#work">Work</a><a href="about.html">About</a><a href="about.html#contact">Contact</a></nav></div></header>'''

def footer():
    return '''<section class="contact-band" id="contact"><div class="section-inner"><div><span class="kicker">Have a project in mind?</span><h2>Let’s make<br>something meaningful.</h2></div><div class="contact-links"><a href="mailto:jasonpepe370@gmail.com">jasonpepe370@gmail.com ↗</a><a href="https://www.linkedin.com/in/hao-zeng-016478379/" target="_blank" rel="noreferrer">LinkedIn ↗</a></div></div></section><footer class="site-footer"><div class="footer-inner"><span>© <span data-year>2026</span> Zeng Hao</span><span>Product &amp; Experience Design</span><a href="#top">Back to top ↑</a></div></footer>'''

def doc(title, description, content):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#f5f3ef"><meta name="description" content="{description}"><title>{title} — Zeng Hao</title><link rel="stylesheet" href="assets/css/site.css"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><script src="assets/js/site.js" defer></script></head><body id="top">{header()}<main>{content}</main>{footer()}</body></html>'''

def project_meta(kind, focus, tools):
    return f'''<div class="project-meta"><div class="meta-item">Discipline<strong>{kind}</strong></div><div class="meta-item">Focus<strong>{focus}</strong></div><div class="meta-item">Tools<strong>{tools}</strong></div><div class="meta-item">Year<strong>2026</strong></div></div>'''

def case_intro(label, title, copy):
    return f'''<section class="case-intro reveal"><div><span class="kicker">{label}</span><h2>{title}</h2></div><div>{copy}</div></section>'''

def section(label, title, copy, body, full=False):
    modifier = " content-section--full" if full else ""
    return f'''<section class="content-section reveal{modifier}"><span class="kicker">{label}</span><h2>{title}</h2><p class="section-copy">{copy}</p>{body}</section>'''

def grid(names, label, cls="image-grid"):
    return f'<div class="{cls}">' + "".join(pic(name, f"{label} {i+1}") for i, name in enumerate(names)) + "</div>"

def case_page(slug, title, category, summary, number, hero, focus, tools, story, end, previous, next_item, contain=False):
    contain_class = " project-hero-image--contain" if contain else ""
    content = f'''<section class="project-hero"><div class="project-hero-inner"><div class="crumb"><a href="index.html#work">Work</a> / {category}</div><div class="project-title-row"><div><span class="kicker">Case study · Product experience design</span><h1>{title}</h1><p class="project-subtitle">{summary}</p></div><span class="project-index">PROJECT {number} / 04</span></div><div class="project-hero-image{contain_class}">{pic(hero, title + ' hero image')}</div></div></section>{project_meta(category.split(' / ')[0], focus, tools)}<div class="project-body">{story}<section class="project-end reveal">{pic(end, title + ' final project image')}</section><nav class="next-project" aria-label="Project navigation"><a href="{previous[0]}.html"><span>← Previous project · {previous[1]}</span><strong>{previous[1]}</strong></a><a href="{next_item[0]}.html" style="text-align:right"><span>Next project · {next_item[1]} →</span><strong>{next_item[1]}</strong></a></nav></div>'''
    (ROOT / f"{slug}.html").write_text(doc(f"{title} project", summary, content), encoding="utf-8")

projects = [
    ("castlglide", "CastlGlide", "Furniture / Smart integration", "A mobile smart side table designed to bring daily essentials within reach for expecting parents and people with changing mobility needs.", "01", "castlglide-hero", "Smart furniture", "Rhino · KeyShot · Figma"),
    ("contour-wave", "Contour Wave", "Furniture / Form exploration", "A sculptural wall shelf that turns the fluid movement of ocean tides into a useful, tactile home object.", "02", "contour-hero", "Furniture form", "Rhino · KeyShot · Physical modelling"),
    ("seraph", "Seraph", "Mask / Material application", "A theatrical mask formed from scored and folded paper, inspired by classical music and the potential of everyday waste.", "03", "seraph-hero", "Paper scoring", "Hand-built prototypes · Paper"),
    ("arco", "Arco", "Product / Human-centred design", "A portable backrest concept for students who need a more comfortable, supportive break in the classroom.", "04", "arco-hero", "Human-centred product", "Sketching · Foam prototyping · User testing"),
]

# CastlGlide
ui_screens = [
    ("castlglide-ui-home", "onboard"),
    ("castlglide-ui-adjustment", "adjustment"),
    ("castlglide-ui-castlglide", "Home"),
    ("castlglide-ui-routines", "Routines"),
    ("castlglide-ui-remote", "Remote"),
]
ui_rows = '<div class="ui-row">' + "".join(f'<figure class="ui-screen">{pic(n, c + " CastlGlide app screen")}<figcaption>{c}</figcaption></figure>' for n, c in ui_screens) + '</div>'
castl_story = case_intro("The opportunity", "Furniture should adapt to life.", '<p>Pregnancy and early parenthood can change the way a home is used. Reaching essentials, moving around, and finding a comfortable working position can become harder as needs change.</p><p>CastlGlide explores a more responsive piece of furniture: a smart side table that can move closer, adjust in height, and support everyday tasks without asking the user to move across the room.</p>')
castl_story += '<div class="quote-panel reveal"><span class="kicker">Design principle</span><div><blockquote>“Instead of going to the furniture, let the furniture <em>come to you.</em>”</blockquote><p>One clear idea shaped the product, movement, tabletop, and connected experience.</p></div></div>'
castl_story += section("The product", "A table that moves with you", "Height adjustment, guided movement, an extending tabletop, and accessible storage bring everyday support into one compact side table.", f'<div class="media-pair"><figure>{pic("castlglide-render-pair", "CastlGlide render showing the compact and extended forms")}<figcaption class="image-caption">A compact footprint with an expanded reach.</figcaption></figure><figure>{pic("castlglide-form-extended", "Extended table concept with storage")}<figcaption class="image-caption">The top extends to meet different daily needs.</figcaption></figure></div>')
castl_story += section("Form exploration", "Refining the moving table", "The form studies explore how the tabletop can extend and how the body can stay compact, stable, and easy to approach.", grid(["castlglide-form-closed", "castlglide-form-extended", "castlglide-form-detail"], "CastlGlide form development"))
castl_tests = grid([f"castlglide-test-{i:02d}" for i in range(1, 8)] + ["castlglide-storage-test", "castlglide-in-use"], "CastlGlide prototype testing")
castl_story += section("Testing the idea", "Learning from use", "Early tests focused on how the tabletop, storage, and movement could support tasks at home. Testing kept the concept grounded in comfort and reach.", castl_tests, True)
castl_story += section("Connected experience", "Control when you need it", "The companion app brings remote control, destinations, and everyday routines into one warm, accessible interface.", '<div class="ui-story">' + ui_rows + '</div>', True)
castl_features = '<div class="feature-strip"><article class="feature"><span class="feature-number">01 / MOVE</span><h3>Guided movement</h3><p>Bring the table closer as needs shift around the home.</p></article><article class="feature"><span class="feature-number">02 / ADAPT</span><h3>Adjustable reach</h3><p>Change table height and extend the work surface for different moments.</p></article><article class="feature"><span class="feature-number">03 / CONNECT</span><h3>Everyday assistance</h3><p>Use voice control, routines, wireless charging, and AI assistance through the connected experience.</p></article></div>'
castl_story += section("Thoughtful details", "Support, made personal", "A collection of small capabilities designed to make everyday tasks easier to reach.", castl_features)
case_page(projects[0][0], projects[0][1], projects[0][2], projects[0][3], projects[0][4], projects[0][5], projects[0][6], projects[0][7], castl_story, "castlglide-in-use", ("arco", "Arco"), ("contour-wave", "Contour Wave"))

# Contour Wave
inspo = ["contour-inspiration-water", "contour-inspiration-wood", "contour-inspiration-drape", "contour-inspiration-form", "contour-inspiration-weave", "contour-inspiration-wave"]
inspo_captions = ["Tidal movement", "Material warmth", "Draped form", "Carved geometry", "Interlaced texture", "Soft repetition"]
inspo_grid = '<div class="inspo-grid mono-gallery">' + "".join(f'<figure>{pic(n, c)}<figcaption>{c}</figcaption></figure>' for n, c in zip(inspo, inspo_captions)) + "</div>"
sketches = pic("contour-sketches", "Contour Wave concept sketch development", "media-wide")
contour_story = case_intro("The idea", "A wave, held in place.", '<p>Contour Wave is a wall-mounted shelf for expressive interiors. Its continuous, tide-like line creates a strong silhouette while three woven recesses bring warmth and texture to the wall.</p><p>The form combines display and storage: two sections hold small objects, while the third integrates a pair of hooks for clothing and accessories.</p>')
contour_story += section("Inspiration", "A study in movement and material", "The visual language brings together shifting water, woven fibres, draped fabric, and carved timber. Monochrome references keep attention on form, rhythm, and texture.", inspo_grid, True)
contour_story += section("Sketch development", "Finding the continuous line", "Early drawings test how a single flowing profile can create useful pockets, a stable wall connection, and a balanced rhythm. Each crop isolates one of the original sketch studies.", sketches)
contour_story += section("Designed for everyday objects", "A useful pause in the wave", "The woven sections create gentle grip for slim everyday items, while the hooked end gives bags or clothing a place to hang.", f'<div class="media-pair"><figure>{pic("contour-clip-use", "A hand tucking earphones into the woven shelf")}</figure><figure>{pic("contour-hero", "Contour Wave installed as a wall shelf")}</figure></div><p class="image-caption">A tactile woven surface turns open space into a practical place to tuck small objects.</p>')
contour_story += section("Making the form", "From material tests to a finished shelf", "Fabrication experiments helped shape the wave, the woven insets, and the way the sections meet. The process board gathers model-making, structure tests, and the final assembly in one view.", pic("contour-fabrication", "Contour Wave fabrication and prototype process board", "media-wide"), True)
case_page("contour-wave", "Contour Wave", projects[1][2], projects[1][3], "02", "contour-hero", "Furniture form", "Physical prototyping", contour_story, "contour-hero", ("castlglide", "CastlGlide"), ("seraph", "Seraph"))

# Seraph
seraph_inspo = ["seraph-inspiration-01", "seraph-inspiration-02", "seraph-inspiration-03", "seraph-inspiration-04", "seraph-inspiration-05", "seraph-inspiration-07"]
seraph_captions = ["Winged forms", "Ceremonial masks", "Curved relief", "Ornamental lines", "Flame and movement", "Music and costume"]
seraph_grid = '<div class="inspo-grid mono-gallery">' + "".join(f'<figure>{pic(n, c)}<figcaption>{c}</figcaption></figure>' for n, c in zip(seraph_inspo, seraph_captions)) + "</div>"
seraph_story = case_intro("The concept", "A mask shaped by sound.", '<p>Seraph is a sculptural mask exploring the tension between delicate paper and a bold, theatrical silhouette. Classical music performances inspired its upward movement, layered arcs, and sense of ceremony.</p><p>Paper scoring turns everyday waste sheets into a material that can fold, curl, and hold a dramatic three-dimensional form.</p>')
seraph_story += section("Reference study", "Theatre, ornament, and flight", "A monochrome reference set focuses on silhouette and structure: ceremonial masks, flame-like shapes, and sculptural curves.", seraph_grid, True)
seraph_story += section("Material process", "Scoring, folding, building", "Scored lines guide the paper into curved forms. Each strip is folded and assembled to create volume while keeping the mask light and expressive.", grid([f"seraph-process-{i:02d}" for i in range(1, 7)], "Seraph scored-paper making process", "image-grid image-grid--process"), True)
seraph_story += section("On the mannequin", "A wearable sculpture", "The mask was developed as an expressive object for the face, balancing visibility, dramatic scale, and layered paper movement.", pic("seraph-mannequin", "Seraph mask displayed on a mannequin", "media-wide"))
seraph_story += section("Final presentation", "A sculptural silhouette", "Two final views show how the paper ribbons build height, movement, and layered depth around the face.", f'<div class="media-pair"><figure>{pic("seraph-final-01", "Seraph mask final hero view one")}</figure><figure>{pic("seraph-final-02", "Seraph mask final hero view two")}</figure></div>')
case_page("seraph", "Seraph", projects[2][2], projects[2][3], "03", "seraph-hero", "Paper scoring", "Hand-built prototypes · Paper", seraph_story, "seraph-final-01", ("contour-wave", "Contour Wave"), ("arco", "Arco"), True)

# Arco affinity maps based on the Arco usability-testing portfolio pages 6, 30–31, and 42–43.
arco_story = case_intro("The challenge", "A more comfortable study break.", '<p>Arco explores a portable backrest for students using standard classroom chairs. The aim is to offer a supportive place to rest during short breaks, while keeping the object manageable to carry and easy to position.</p><p>Concept sketches led to two foam prototypes, then two rounds of usability testing. Feedback revealed where comfort, stability, and portability needed further work.</p>')
arco_story += section("Ideation", "Exploring support and portability", "Early concepts test the backrest shape, flexible support surfaces, adjustable parts, and how the object could fold or fit into a student’s bag.", pic("arco-sketches", "Arco concept sketch collection", "media-wide"))
arco_story += section("Prototype", "Two foam forms for user testing", "Foam prototypes made the form tangible and helped the team test fit, support, and comfort on a standard school chair.", f'<div class="media-pair"><figure>{pic("arco-prototype-01", "Arco foam backrest prototype isolated view")}</figure><figure>{pic("arco-prototype-02", "Arco foam backrest prototype fitted to a chair")}</figure></div>')
arco_story += section("Round one", "Testing comfort, fit, and trust", "Participants tested the first form in a classroom setting. They valued posture support, but reported that the backrest felt bulky, shifted on the chair, and did not support the upper back strongly enough.", grid(["arco-test-01", "arco-test-02"], "Arco first-round user testing"))
round1 = '''<article class="affinity-map"><span class="kicker">Round 01 · feedback clusters</span><h3>Trust the support.</h3><p>Patterns gathered from the first usability test and feedback summary.</p><div class="map-columns"><div class="map-column"><b>Comfort &amp; fit</b><ul><li>Upper back unsupported</li><li>Mesh needs firmer support</li><li>Some areas do not sit close</li></ul></div><div class="map-column"><b>Stability</b><ul><li>Backrest shifts on chair</li><li>Users unsure of strength</li><li>Need a more secure fit</li></ul></div><div class="map-column"><b>Portability</b><ul><li>Feels oversized</li><li>Awkward to carry</li><li>Would leave it in class</li></ul></div></div><div class="insight-list"><div class="insight"><span>INSIGHT 01</span><p>Improve close-fitting comfort across the back.</p></div><div class="insight"><span>INSIGHT 02</span><p>Make the structure feel secure and reliable.</p></div><div class="insight"><span>INSIGHT 03</span><p>Reduce bulk so it can travel with students.</p></div></div></article>'''
round2 = '''<article class="affinity-map"><span class="kicker">Round 02 · iteration clusters</span><h3>Refine the fit.</h3><p>Second-round feedback after adding support features and adjusting the form.</p><div class="map-columns"><div class="map-column"><b>Support</b><ul><li>Tighten the mesh</li><li>Support the upper back</li><li>Fit a wider range of spines</li></ul></div><div class="map-column"><b>Armrests</b><ul><li>Height feels too low</li><li>Some users find them short</li><li>Can make getting up harder</li></ul></div><div class="map-column"><b>Everyday carry</b><ul><li>Still feels bulky</li><li>Not ideal in public</li><li>Needs easier adjustment</li></ul></div></div><div class="insight-list"><div class="insight"><span>INSIGHT 01</span><p>Improve support at the top of the backrest.</p></div><div class="insight"><span>INSIGHT 02</span><p>Adjust armrest height and comfort to suit more users.</p></div><div class="insight"><span>INSIGHT 03</span><p>Make the overall product slimmer and easier to bring along.</p></div></div></article>'''
arco_story += section("Affinity mapping", "What the feedback clustered around", "Feedback from the testing sessions was grouped into recurring themes. These maps translate themes and takeaways documented in the Arco testing process into a clear, scannable summary.", f'<div class="map-wrap">{round1}{round2}</div><p class="image-caption">Synthesised from the feedback summaries and key takeaways in the Arco usability-testing portfolio.</p>', True)
arco_story += section("Round two", "Checking what changed", "A second round explored comfort over time, how securely the backrest stayed in place, armrest usefulness, and whether the product felt suitable for classroom use.", grid(["arco-test-03", "arco-test-04"], "Arco second-round user testing"))
arco_features = '<div class="feature-strip"><article class="feature"><span class="feature-number">01 / COMFORT</span><h3>Follow the spine</h3><p>Refine upper and lower support around a wider range of bodies.</p></article><article class="feature"><span class="feature-number">02 / CONFIDENCE</span><h3>Stay in place</h3><p>Improve chair attachment and make the structure feel dependable.</p></article><article class="feature"><span class="feature-number">03 / PORTABILITY</span><h3>Move with students</h3><p>Reduce bulk and consider a carry-friendly folded form.</p></article></div>'
case_page("arco", "Arco", projects[3][2], projects[3][3], "04", "arco-hero", "Human-centred product", "Sketching · Foam prototyping · User testing", arco_story, "arco-hero", ("seraph", "Seraph"), ("castlglide", "CastlGlide"), True)

print("Generated four case-study pages.")
