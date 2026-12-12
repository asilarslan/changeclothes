# Content for changeclothes.app (content/home_<lang>.py → HOME dict, content/pages_<lang>.py → PAGES list)

The site promotes the iOS app **Fashion Try On** (App Store id6749896626) — the same app as the sister sites
fashiontryon.app (angle: try clothes on before buying online: garments, occasions, sizes) and bikinigenerator.com (swimwear).
**changeclothes.app angle: change the outfit in any photo of yourself + style aesthetics + outfit color combinations.**
Do NOT write pages about buying online / size charts / swimwear (sister sites cover them).

App facts you may use (from real screens / App Store listing only):
- Fashion Try On (iOS, iPhone & iPad; app UI English). Step 1 Upload Your Photo (full-body). Step 2 Choose Clothing: "Upload"
  your own clothing photo (any picture of a garment, e.g. a product photo or a photo of an item you own) or "Browse" the
  built-in collection (categories seen: Shirts, Dresses, Jackets, Pants; items like White Silk Blouse, Pink Satin Shirt,
  Floral Print Blouse, Striped Button-Up, Black Formal Shirt, Checkered Shirt). Step 3 Select Gender: None / Female / Male.
  Button "Try On Outfit". Result "Your Virtual Try-On Result", Save to Photos, Share, Try Another Outfit, View History.
  Free version includes 1 try-on; in-app purchases for more. It changes ONE garment per try-on (you can repeat with
  Try Another Outfit). Keeps your face, pose and background.
- Real examples on the site: a woman in a pink cropped jacket/skirt → red tiered sundress (ex1); same woman → floral print
  blouse (ex2); a woman in a yellow camisole → yellow floral puff-sleeve top (ex3).
- DO NOT claim: prices, ratings, user numbers, accuracy %, "thousands of styles", built-in aesthetic presets/filters
  (the app has NO "old money" button — you build the look by uploading a garment photo in that style), background change,
  Android app, editing other people without consent. Never sexualized content. Only own photos or adults who agreed.

## home_<lang>.py
Copy the exact structure and keys of /Users/asilarslan/fashiontryon/content/home_en.py (read it), and write NEW text for
changeclothes.app, with these differences:
- hubs: k1 aesthetics hub, k2 colors hub, k3 guides hub, t1 color matcher tool, t2 style quiz tool (paths below).
- nav: k1 "Styles", k2 "Colors", k3 "Guides", t1 "Color matcher", get.
- title/desc/h1/sub/eyebrow: "Change clothes in a photo" angle (e.g. EN title "Change Clothes in a Photo with AI: Outfit Changer App for iPhone").
- k1_h2/k1_lead (aesthetics), k2_h2/k2_lead (color combinations), k3_h2, tools_h2, t1_h2/t1_p/t1_btn, t2_h2/t2_p/t2_btn.
- t1 (color matcher) dict: title, desc, h1, intro, pick ("Pick your main color"), colors (dict, EXACT keys:
  black white navy beige grey brown red burgundy pink orange yellow olive green teal blue lavender purple → localized name),
  safe ("Easy matches"), bold ("Bold contrast"), tip ("Tip"), note (one sentence: suggestions are general styling guidance),
  body (HTML 350-500 words about building color combinations: neutrals, 60-30-10 rule, complementary/analogous, metals,
  skin undertone briefly), faq (3-4).
- t2 (style quiz "What's my aesthetic?") dict: title, desc, h1, intro, btn ("See my style"), result ("Your style"),
  read ("Read the style guide"), retake, qs = list of 6 tuples (qkey, question, [(answer, aesthetic_key) x4]) where
  aesthetic_key is one of the k1 keys below, spread so every k1 key appears at least once; body (300-450 words on finding
  your aesthetic), faq (3).
- ex_h2/ex_lead/ex_labels/ex: same three examples (ex1 "Red tiered sundress", ex2 "Floral print blouse", ex3 "Yellow floral puff-sleeve top"), framed as "outfit changed in the photo".
- keep: steps, features, shots_alt (7 screenshots: 1 steps screen, 2 red dress result, 3 clothing picker, 4 floral blouse result, 5 yellow top result, 6 history, 7 upload own clothing photo), faq (6-8, about changing clothes in photos, consent, privacy wording only "photos are processed to create your result" — do not claim on-device), cta_*, footer_* (footer_k1 "Styles", footer_more "Colors & guides"), privacy/terms/support, sticky ("Change my outfit"), etc., consent, disclaimer (AI image, may differ from real garment; for fun/inspiration), not_found.
- hub dict: k1, k2, k3 → (title, desc, h1, intro).
- compat for non-English: end with " · app in English" localized. name/locale/badge: en English en_US en-us; de Deutsch de_DE de-de; es Español es_ES es-es; fr Français fr_FR fr-fr.

## pages_<lang>.py
Every dict:
dict(key="old-money", kind="k1", lang="en", path="/styles/old-money/",
     title="<=65 chars, search-friendly, no site name", desc="140-160 chars", h1="...", intro="2 sentences, plain text",
     img="ex1-result",  # one of ex1-result (red dress), ex2-result (floral blouse), ex3-result (yellow top)
     body="""HTML 450-650 words: <h2>, <h3>, <p>, <ul>/<ol>/<li>, <b>; optional <ol class="checks"> (each <li><b>Title</b> text</li>)
             and <div class="table-scroll"><table>…</table></div>. Practical, specific, key pieces/colors/fabrics, how to build
             the look, mistakes. Mention the app 1-2 times: to try the look, upload a photo of a garment in that style in Step 2.""",
     faq=[("Q?", "A"), ("Q?", "A"), ("Q?", "A")],  # 3-4 real search questions
     related=["key", "key", "key"])  # valid keys from the list

Keys (all 20, this order):
k1 aesthetics: old-money, streetwear, minimalist, boho, y2k, preppy, scandinavian, dark-academia, coastal-style, athleisure
k2 colors: color-wheel-outfits, what-goes-with-black, what-goes-with-navy, neutral-outfits, color-blocking, seasonal-color-analysis
k3 guides: change-clothes-in-photo, ai-outfit-changer-vs-photo-editing, find-your-personal-style, capsule-wardrobe

Paths: EN hubs /styles/ /colors/ /guides/ tools /outfit-color-matcher/ /style-quiz/; pages /styles/<slug>/, /colors/<slug>/, /guides/<slug>/
       DE /de/stile/ /de/farben/ /de/ratgeber/ tools /de/farbkombinationen/ /de/stil-test/
       ES /es/estilos/ /es/colores/ /es/guias/ tools /es/combinar-colores/ /es/test-de-estilo/
       FR /fr/styles/ /fr/couleurs/ /fr/guides/ tools /fr/associer-couleurs/ /fr/test-de-style/
       slug lowercase ASCII with hyphens, local search phrase (DE ae/oe/ue/ss).

Verify: python3 -c "import sys;sys.path.insert(0,'/Users/asilarslan/changeclothes');from content.home_XX import HOME;from content.pages_XX import PAGES;print(len(PAGES))"
