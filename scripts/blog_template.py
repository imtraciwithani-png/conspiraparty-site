#!/usr/bin/env python3
"""Shared HTML fragments for Conspiraparty blog posts.

Daily Rabbit Holes blog routine should import these (or copy the strings)
so new posts keep the X follow link in signup + footer.
"""
from __future__ import annotations
from pathlib import Path

X_URL = "https://x.com/conspiraparty"
# Put this in the <head> of every blog post. Indexable pages only.
BLOG_ROBOTS = '<meta name="robots" content="max-image-preview:large">'

# Put this immediately after <head> on every new blog post (and keep GoatCounter).
META_PIXEL_HEAD = (Path(__file__).resolve().parent / "meta_pixel.html").read_text()
FOLLOW_LINK = f'<a href="{X_URL}" target="_blank" rel="noopener">Follow @conspiraparty on X</a>'
FOLLOW_FOOTER = f'<p class="x-follow">{FOLLOW_LINK}</p>'
FOLLOW_BTN = (
    f'<p class="x-follow-inline">'
    f'<a class="btn sm x-follow-btn" href="{X_URL}" target="_blank" rel="noopener">'
    f"Follow @conspiraparty on X</a></p>"
)

# Nested under /blog/. Every site page needs ../ or the link 404s as /blog/quiz.html.
# Rabbit Holes Blog is index.html from inside this folder, not blog/index.html.
BLOG_NAV = '''<nav class="main cn-nav" id="nav" aria-label="Main"><ul class="cn-list"><li><a href="/party-kits.html">Party Kits</a></li><li><a href="/conspiraparty-ppt-night.html">PowerPoint Nights</a></li><li class="cn-drop "><details><summary>Free Stuff</summary><ul><li><a href="/free-printables.html">Free party printables</a></li><li><a href="/free-top-secret-party-invitation.html">Free party invitation</a></li><li><a href="/index.html#signup">Free mini kit</a></li></ul></details></li><li class="cn-drop "><details><summary>The Rabbit Hole</summary><ul><li><a href="/memes.html">Memes</a></li><li><a href="/tiktoks.html">TikToks</a></li><li><a href="/shorts.html">Videos</a></li><li><a href="/quiz.html">Which Conspiracy Are You?</a></li><li><a href="/quiz-cryptid.html">Which Cryptid Are You?</a></li><li><a href="/case-files.html">Case Files</a></li></ul></details></li><li class="cn-drop cn-right"><details><summary>Gift Shop</summary><ul><li><a href="/gift-shop.html">Gift Shop home</a></li><li><a href="/conspiracy-gifts.html">Conspiracy gifts</a></li><li><a href="/gift-guide.html">Gift guide</a></li><li><a href="/books.html">Books</a></li><li><a href="/shirts.html">Shirts</a></li></ul></details></li><li class="cn-buy"><a class="cn-buy-link" href="https://www.etsy.com/listing/4652267519" target="_blank" rel="noopener sponsored">Get the Kit · $12.99</a></li></ul></nav>'''

# Nested under /blog/ — paths use ../
BLOG_SIGNUP = f'''<section class="redbg" id="signup"><div class="wrap signup"><span class="stamp" style="color:#fff;border-color:#fff">Classified</span><h2>Join the Shadow Party Committee</h2><p>Get a free <strong>Top Secret Agent ID Badge</strong> printable. Name optional. No spam, ever.</p>
<form class="signup-form" data-signup data-connected="true" action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="a2adf9e4-98f3-48cf-ab94-208e1705280b">
<input type="hidden" name="subject" value="New Shadow Party Committee recruit">
<input type="hidden" name="from_name" value="Conspiraparty">
<input type="hidden" name="redirect" value="https://conspiraparty.com/thanks.html">
<input type="checkbox" name="botcheck" class="skip" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">
<input type="hidden" name="source_page" value="">
<label class="skip" for="nm-blog">Name (optional)</label>
<input id="nm-blog" type="text" name="name" placeholder="Cover name (optional)">
<label class="skip" for="em-blog">Email</label>
<input id="em-blog" type="email" name="email" placeholder="your.cover@email.com" required>
<button class="btn alt" type="submit">Send My Free Badge</button>
<span class="notice" role="status" aria-live="polite"></span>
</form>
{FOLLOW_BTN}
</div></section>'''

BLOG_FOOTER = f'''<footer><div class="wrap"><nav aria-label="Footer"><ul>
<li><a href="../index.html">Home</a></li>
<li><a href="../party-kits.html">Party Kits</a></li>
<li><a href="../case-files.html">Case Files</a></li>
<li><a href="../memes.html">Meme Lab</a></li>
<li><a href="../gift-guide.html">Gift Guide</a></li>
<li><a href="../gift-shop.html">Gift Shop</a></li>
<li><a href="../leak-it.html">Share</a></li>
<li><a href="../weird-news.html">Weird News</a></li>
<li><a href="index.html">Rabbit Holes Blog</a></li>
<li><a href="../free-printables.html">Free Printables</a></li>
<li><a href="../friends-of-the-committee.html">Friends of the Committee</a></li><li><a href="../start-here.html">Start Here</a></li><li><a href="../quiz.html">Which Conspiracy Are You?</a></li><li><a href="../quiz-cryptid.html">Which Cryptid Are You?</a></li><li><a href="../quiz-theorist.html">Theorist Quiz</a></li><li><a href="../theory-generator.html">Theory Generator</a></li><li><a href="../supply-drop.html">Supply Drop</a></li><li><a href="../field-guides.html">Field Guides</a></li><li><a href="../shorts.html">Videos</a></li><li><a href="../new-years-eve-party-games.html">NYE Games</a></li><li><a href="../santa-secret-agent-name.html">Santa Name</a></li><li><a href="../powerpoint-night-topic-generator.html">PPT Topics</a></li><li><a href="../affiliates.html">Become an Affiliate</a></li></ul></nav>
<p class="disclosure">As an Amazon Associate, Conspiraparty earns from qualifying purchases.</p>
{FOLLOW_FOOTER}
<p class="art-disclosure">Illustrations made with AI assistance (Recraft) and edited by Traci.</p>
<p>All conspiracies on this site are for entertainment. Question everything, especially us. © 2026 Conspiraparty.com</p></div></footer>'''
