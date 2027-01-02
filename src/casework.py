# Case studies (/case-studies/...). build.py renders each entry, adds it to the sitemap and writes its structured data.
#
# Rules: no invented numbers. Say what was Abhishek's own work and what was a team's. A figure is published only with the
# business, the channel and the period it belongs to.
#
# A case study is a list of 'parts'. Each part is (kind, heading, html):
#   'text'  heading on the left, copy on the right
#   'full'  heading above, content across the page (galleries)
#   'duo'   two columns: what I did / what others did
# Helpers below build galleries from files in src/photos/. Every image needs an entry in IMG (alt text, caption).

IMG = {
 # Unicorn Bakes: posters and photos from the shop's own Instagram page, dated by the post they were published in
 'unicorn-2021-03-opening-soon': ('Unicorn Bakes poster announcing that the shop is opening soon in Payyanur', 'March 2021. The first post: something is coming to Payyanur.'),
 'unicorn-2021-04-grand-opening': ('Unicorn Bakes grand opening poster', 'April 2021. Opening day, announced on Instagram and Facebook.'),
 'unicorn-2021-06-giveaway': ('Unicorn Bakes giveaway poster: follow, tag three friends, like and comment', 'June 2021. A giveaway that asked for a follow and three tags, to reach friends of customers.'),
 'unicorn-2021-08-onam': ('Unicorn Bakes Onam festival poster', 'August 2021. The first Onam campaign.'),
 'unicorn-2021-09-whatsapp': ('Unicorn Bakes poster asking customers to order on WhatsApp', 'September 2021. Ordering made as simple as sending a WhatsApp message.'),
 'unicorn-2022-02-delivery': ('Unicorn Bakes home delivery poster', 'February 2022. Home delivery, explained in one picture.'),
 'unicorn-2023-02-cake-festival': ('Unicorn Bakes cake festival poster', 'February 2023. The cake festival, an event built to bring people into the shop.'),
 'unicorn-2023-08-zomato': ('Unicorn Bakes poster about ordering on Zomato', 'August 2023. Now on Zomato.'),
 'unicorn-2023-08-dream-onam': ('Unicorn Bakes Onam poster with a dream cake tin and King Mahabali', 'August 2023. The dream cake trend, turned into an Onam idea.'),
 'unicorn-2023-11-lunch-box': ('Unicorn Bakes poster for lunch box cakes', 'November 2023. Lunch box cakes: a small, easy first order.'),
 'unicorn-2024-04-anniversary': ('Unicorn Bakes third anniversary poster with a dream cake offer', 'April 2024. Third anniversary, led by one product at one price.'),
 'unicorn-2024-04-30-on-30': ('Unicorn Bakes one-day offer poster: 30 percent off on 30 April', 'April 2024. “30 on 30”: one day, one offer, takeaway only.'),
 'unicorn-shop-front': ('The front of the Unicorn Bakes shop in Payyanur, Kerala', 'The shop on opening week, Payyanur, April 2021.'),
 'unicorn-shop-inside': ('Inside the Unicorn Bakes shop, with cake displays and unicorn murals', 'Inside the shop, April 2021.'),
 # Reels: covers supplied by Abhishek, linked to the published reel
 'reel-zee-20-70-plan': ('Zee Real Estate reel cover: 20-70 plan, limited offer', '“20–70 plan, limited offer”'),
 'reel-zee-sharjah-villa': ('Zee Real Estate reel cover: which is the smarter buy, Sharjah villa or a Gurgaon 2BHK?', '“Sharjah villa or a Gurgaon 2BHK?”'),
 'reel-zee-golden-visa': ('Zee Real Estate reel cover: how to get a Golden Visa for the whole family', '“How to get a Golden Visa for the whole family”'),
 'reel-sara-teeth-moving': ('Dr. Sara Hashemi reel cover: why aren’t my teeth moving', '“Why aren’t my teeth moving?”'),
 'reel-sara-teeth-model': ('Dr. Sara Hashemi explaining a treatment with a model of teeth', 'Explaining a treatment with a model in hand'),
 'reel-sara-sparkling-water': ('Dr. Sara Hashemi reel cover: the truth about sparkling water', '“The truth about sparkling water”'),
 'reel-district-find-your-workspace': ('The District reel cover: find your workspace', '“Find your workspace”'),
 'reel-district-desk': ('The District reel cover: a desk inside the co-working space', 'Inside The District'),
 'reel-district-kitchen': ('The District reel cover: a man working from his kitchen at night', 'The problem first: working from the kitchen'),
 'reel-wrapshap-wire-brush': ('WrapShap reel cover: we attacked it with a wire brush', '“We attacked it with a wire brush”'),
 'reel-wrapshap-exact-model': ('WrapShap reel cover: cut for your phone, your exact model', '“Cut for your phone. Your exact model.”'),
 # Websites
 'site-theglodoc-3': ('Home page of theglodoc.in, the website for Dr. Athmika Prakash', 'theglodoc.in'),
 'site-brandvo-digital-3': ('Home page of brandvodigital.com, the website for Brandvo Digital Co.', 'brandvodigital.com'),
 'site-thudakkam-3': ('Home page of thudakkam.in, the website for Thudakkam Matrimony', 'thudakkam.in'),
 'site-dr-sara': ('Home page of drsarahashemi.com, the website for dentist Dr. Sara Hashemi in Dubai', 'drsarahashemi.com on a laptop'),
 'gsc-2026-12-28': ('Google Search Console for abhishekreally.com: 22 clicks and 1.34K impressions in the last 28 days, against 25 clicks and 311 impressions in the 28 days before; average position 23.5 against 27.5', 'Google Search Console, 28 days to 28 December 2026, compared with the 28 days before.'),
 'site-dr-sara-mobile': ('drsarahashemi.com on a phone', 'The same page on a phone'),
}
REELS = {
 'reel-zee-20-70-plan': 'https://www.instagram.com/reel/DdwByWpDsQj/', 'reel-zee-sharjah-villa': 'https://www.instagram.com/reel/Ddi0blljwir/',
 'reel-zee-golden-visa': 'https://www.instagram.com/reel/DdY-ofXjDo0/', 'reel-sara-teeth-moving': 'https://www.instagram.com/reel/DcGKvmcKrZv/',
 'reel-sara-teeth-model': 'https://www.instagram.com/reel/Db-wsFwK2T1/', 'reel-sara-sparkling-water': 'https://www.instagram.com/reel/De9hdozlcJq/',
 'reel-district-find-your-workspace': 'https://www.instagram.com/reel/DeuCC2Dxe0C/', 'reel-district-desk': 'https://www.instagram.com/reel/Dgsco-HBbL0/',
 'reel-district-kitchen': 'https://www.instagram.com/reel/DhA5sFbEW8b/', 'reel-wrapshap-wire-brush': 'https://www.instagram.com/reel/DghOeudCaKL/',
 'reel-wrapshap-exact-model': 'https://www.instagram.com/reel/DgN9cPYuFqS/',
}
TWS_ARCHIVE = 'https://web.archive.org/web/20170726141138/twitter.com/theworldstories'
# @TheWorldStories follower counts, read from the profile pages saved by the Internet Archive: (timestamp of the capture, followers, exact?)
TWS_FOLLOWERS = [
 ('20131005091437', 478470, True), ('20131218002320', 725481, True), ('20140212140014', 964386, True), ('20140325074523', 1120185, True),
 ('20140624210200', 1396253, True), ('20140925173941', 1682218, True), ('20150109194307', 1897898, True), ('20170726141138', 3210000, False),
]

# This website in Google Search Console: (Monday of the week, times shown in Google that week). Added up from the daily figures on 30 December 2026.
SEO_WEEKS = [('9 Nov', 25), ('16 Nov', 80), ('23 Nov', 189), ('30 Nov', 249), ('7 Dec', 185), ('14 Dec', 451), ('21 Dec', 415)]
def seo_chart():
    top = max(n for _, n in SEO_WEEKS)
    bars = ''.join(f'<li><div><b>{n}</b><i style="flex-basis:{n / top * 86:.1f}%"></i></div><span>{w.split()[0]} <em>{w.split()[1]}</em></span></li>' for w, n in SEO_WEEKS)
    return (f'<figure class="chart weeks"><div class="chart-h"><b>Times shown in Google each week</b><span>2026, week starting</span></div><ol>{bars}</ol>'
            '<figcaption class="src">Impressions from Google Search Console, added up by week. Daily searches vary, so read the direction, not one bar.</figcaption></figure>')

def shot(name, cls=''):
    """One image in a gallery. Opens larger in place (main.js); without JavaScript the link opens the image."""
    return (f'<figure class="shot {cls}"><a href="{{{{src:{name}}}}}" data-zoom>{{{{photo:{name}|lazy}}}}</a>'
            f'<figcaption>{IMG[name][1]}</figcaption></figure>')
def gallery(names, cls=''): return f'<div class="gal {cls}">' + ''.join(shot(n) for n in names) + '</div>'
def reel(name):
    return (f'<a class="reel" href="{REELS[name]}" target="_blank" rel="noopener"><span class="reel-ph">{{{{photo:{name}|lazy}}}}<span class="reel-play">{{{{i:playf}}}}</span></span>'
            f'<span class="reel-cap">{IMG[name][1]}</span><span class="reel-go">Watch on Instagram {{{{i:arrowur}}}}</span></a>')
def reels(names): return '<div class="reels">' + ''.join(reel(n) for n in names) + '</div>'
def ul(*items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
def duo(mine, others_h, others):
    return (f'<div class="duo"><div><h3>What I did</h3>{ul(*mine)}</div><div><h3>{others_h}</h3>' + (others if others.startswith('<') else f'<p>{others}</p>') + '</div></div>')

CASE_STUDIES = [
{
 'id': 'cs-unicorn-bakes', 'slug': 'case-studies/unicorn-bakes', 'crumb': 'Unicorn Bakes',
 'name': 'Unicorn Bakes', 'years': '2020 – 2024', 'where': 'Payyanur, Kerala', 'role': 'Marketing lead',
 'industry': 'Customised cakes and pastries', 'channels': 'Meta Ads, Instagram, Facebook, influencers', 'logo': 'unicorn-bakes', 'thumb': 'unicorn-2024-04-30-on-30',
 'kind_label': 'Marketing I ran', 'verdict': '10–15X', 'verdict_label': 'return on ad spend on the Meta Ads campaigns I ran',
 'seo_title': 'Case Study: Unicorn Bakes, Payyanur | Abhishek Prakash',
 'desc': 'How Abhishek Prakash marketed Unicorn Bakes, a cake shop in Payyanur, for four years: Meta Ads at 10–15X ROAS, content calendars, shoots and influencers.',
 'excerpt': 'Four years as marketing lead for a cake shop in Payyanur: ads, calendar, shoots and influencers.',
 'summary': 'One cake shop, four years, everything online. I ran the Meta Ads, planned the calendar, came up with the campaigns, coordinated the shoots and brought in local influencers.',
 'h1': 'Four years making one town hungry for cake.',
 'lead': 'Unicorn Bakes sells customised cakes in Payyanur, a town in north Kerala. I was its marketing lead from 2020 to 2024 and looked after everything a customer saw online.',
 'parts': [
  ('text', 'The challenge', '<p>Nobody buys a birthday cake on impulse from a website. They see one they like, ask if it can be done in blue, ask the price, and then decide whether they trust you with the day. In a town the size of Payyanur, the shop also had to stay in people’s heads between one birthday and the next.</p>'),
  ('text', 'What we wanted', ul('Bring in orders at a cost the shop could live with', 'Make Unicorn the first name people think of for a custom cake', 'Give people a reason to come back between birthdays')),
  ('text', 'The strategy', '<p>Show the cake, name the occasion, make asking easy. Paid ads carried the offers and the best-looking cakes to people nearby. The page did the slower work of looking busy, local and reliable, so that when someone tapped through from an ad they found a shop they could trust.</p>'
     '<p>I planned the year around the dates that sell cakes: Onam, Valentine’s Day, Mother’s Day, exam results, New Year, and the shop’s own anniversary.</p>'),
  ('full', 'The campaigns', '<p class="part-note">Twelve pieces from the shop’s Instagram, in the order they ran.</p>' + gallery(['unicorn-2021-03-opening-soon', 'unicorn-2021-04-grand-opening', 'unicorn-2021-06-giveaway', 'unicorn-2021-08-onam', 'unicorn-2021-09-whatsapp', 'unicorn-2022-02-delivery', 'unicorn-2023-02-cake-festival', 'unicorn-2023-08-zomato', 'unicorn-2023-08-dream-onam', 'unicorn-2023-11-lunch-box', 'unicorn-2024-04-anniversary', 'unicorn-2024-04-30-on-30'], 'g4')),
  ('duo', 'Who did what', duo(['Planned and ran the Meta Ads campaigns', 'Built the content strategy and the monthly calendar', 'Came up with the offers, themes and ad concepts', 'Planned and coordinated the product shoots', 'Found, onboarded and managed local influencers', 'Looked after the shop’s presence online'], 'What others did', 'The owners and bakers ran the shop and made the cakes, which is most of the job. Shoots and design involved other people, whom I briefed and coordinated.')),
  ('text', 'The result', '<p class="big-line">Meta Ads campaigns returned 10 to 15 times what was spent on them.</p><p>That is the range across the campaigns I ran for this shop. A cake is an easy thing to want, so please don’t read it as a forecast for your business. The shop’s sales figures belong to the shop.</p><p>Over the four years Unicorn Bakes became one of the leading customised cake shops in its town.</p>'),
  ('text', 'What I took from it', ul('<b>One product beats a full menu.</b> The clearest campaigns sold one cake at one price: a lunch box cake, a dream cake, 30% off on the 30th.', '<b>The calendar is a sales tool.</b> In a small town, being early for Onam matters more than being clever about it.', '<b>Make asking easy.</b> Some of the simplest posters asked for one thing only: send a WhatsApp message.')),
 ],
 'next': ('Selling food, gifts or anything people buy for an occasion?', '<a class="v link" href="@ind-restaurants">Restaurant and café marketing in Dubai</a> and <a class="v link" href="@svc-meta-ads">Meta Ads</a> explain how I’d approach it.'),
},
{
 'id': 'cs-theworldstories', 'slug': 'case-studies/theworldstories', 'crumb': '@TheWorldStories',
 'name': '@TheWorldStories', 'years': '2011 – 2018', 'where': 'Twitter, worldwide', 'role': 'Creator, worked alone',
 'industry': 'Travel media', 'channels': 'Twitter, organic only', 'logo': None, 'thumb': None,
 'kind_label': 'My own creator project', 'tile': ('3.21M', 'followers, archived July 2017'), 'verdict': '3.21M', 'verdict_label': 'followers, recorded by the Internet Archive on 26 July 2017',
 'seo_title': 'Case Study: Growing @TheWorldStories to 3.2M Followers',
 'desc': 'How Abhishek Prakash built @TheWorldStories, a travel page on Twitter, to 3.21M followers without ads, with follower counts from the Internet Archive.',
 'excerpt': 'My own travel page on Twitter, grown from nothing to more than 3.2 million followers without ads.',
 'summary': 'Before I worked for anyone, I started a travel page on Twitter and posted every day. No budget, no team, no paid promotion. It is where I learned what makes people stop.',
 'h1': 'From nobody to 3.2 million, without spending on ads.',
 'lead': '@TheWorldStories was my own project, not a client’s. I started it in 2011 and ran it alone. In 2016 it was among the most-followed travel pages in its category.',
 'parts': [
  ('full', 'The growth, from the archive', '{{tws-chart}}'),
  ('text', 'The challenge', '<p>A new page starts with nobody watching. Thousands of accounts were sharing pretty places in 2011, so the question was never “what do I post?” It was “why would someone follow this one, and still be here next month?”</p>'),
  ('text', 'What I was after', '<p>One person, one theme, no paid reach, and a page worth coming back to every day.</p>'),
  ('text', 'The strategy', ul('<b>One theme.</b> Places and photography, nothing else. A visitor knew within seconds what following would bring.', '<b>Every day.</b> The page was a habit for me before it was a habit for anyone else.', '<b>Give first.</b> Each post had to be worth sharing by itself. The page asked for nothing in return.')),
  ('text', 'The work', '<p>I picked the images, wrote the lines, posted them and read the replies. Then I looked at which ones people had passed on, and tried to understand why. By the 2017 capture the page had published 60.3K tweets.</p>'),
  ('text', 'The result', '<p class="big-line">3.21 million followers by July 2017.</p><p>In 2018 the account was suspended during Twitter’s clean-up of that year, and I moved on. What remains is the public record: <a href="' + TWS_ARCHIVE + '" target="_blank" rel="noopener">the archived profile</a>, shown there under its display name, “Travel Scenes”.</p>'),
  ('text', 'What I took from it', ul('<b>Attention is earned one post at a time.</b> I still judge an ad by asking whether I would have shared it.', '<b>Consistency compounds.</b> Most of the growth came long after the point where many pages give up.', '<b>Followers are not customers.</b> Attention alone pays for nothing. Learning to turn it into business is what the rest of my career has been about.', '<b>Don’t build only on rented land.</b> A platform can close an account overnight. I now tell clients to own a website and a customer list too.')),
 ],
 'next': ('Want people to follow, not just scroll past?', 'See how I use this in <a class="v link" href="@svc-social-media">social media marketing</a> and <a class="v link" href="@svc-content">content strategy</a>.'),
},
{
 # Published at the site owner's request (25 Dec 2026), with the 13X figure they supplied. Never name the company. Period and duties are from the
 # case study that was live until 22 Nov 2026. New address, because the old one was removed from Google and redirected.
 'id': 'cs-consultancy', 'slug': 'case-studies/dubai-business-setup-lead-generation', 'crumb': 'Business consultancy, Dubai',
 'name': 'Business consultancy, Dubai', 'years': '2025 – 2026', 'where': 'Dubai, UAE', 'role': 'Meta Ads and lead generation',
 'industry': 'Immigration and business setup', 'channels': 'Meta Ads, lead generation', 'logo': None, 'thumb': None,
 'kind_label': 'Marketing I ran', 'verdict': '13X', 'verdict_label': 'return on ad spend on the Meta Ads campaigns I ran',
 'tile': ('13X', 'return on ad spend, Dubai'),
 'seo_title': 'Case Study: Lead Generation for a Dubai Consultancy',
 'desc': 'How Abhishek Prakash ran Meta Ads for a business consultancy in Dubai that helps people move and set up companies, at 13X ROAS.',
 'excerpt': 'Meta Ads and lead generation for a business consultancy in Dubai.',
 'summary': 'Moving country or opening a company is a big, slow decision. I ran the Meta Ads that got people from “maybe one day” to a conversation with the consultancy.',
 'h1': 'Ads for a decision people take months to make.',
 'lead': 'This client is a business consultancy in Dubai that handles immigration and company setup. From 2025 to 2026 I ran its Meta Ads and lead generation.',
 'parts': [
  ('text', 'The challenge', '<p>Nobody sets up a company or moves their family because of one ad. They compare, they worry about being misled, and they ask a lot of questions. Meanwhile an ad that promises an easy visa will happily collect hundreds of names from people who have no plan and no budget.</p><p>So the job was never more leads. It was more of the right conversations.</p>'),
  ('text', 'What we wanted', ul('Enquiries from people with a real plan to move or to start a business', 'Less time spent by the team on calls that go nowhere', 'A return on ad spend that justified the next month’s budget')),
  ('text', 'The strategy', '<p>Treat immigration and business setup as two different customers. A founder choosing where to register a company and a family weighing a move have different worries, so they get different ads and different questions.</p><p>Then let the ad and the form do some filtering. When an ad says clearly who a service is for, the wrong people move on by themselves.</p>'),
  ('duo', 'Who did what', duo(['Planned and ran the Meta Ads campaigns', 'Built the lead generation strategy for both services', 'Came up with the ad concepts and creatives', 'Adjusted the campaigns for lead quality, not only lead cost', 'Tracked performance and return on ad spend'], 'What the consultancy did', 'The consultancy’s team answered the enquiries, held the consultations and closed the clients. A good return on ads depends on that as much as on the campaign.')),
  ('text', 'The result', '<p class="big-line">The Meta Ads campaigns returned 13 times what was spent on them.</p><p>It is one consultancy, selling high-value services in Dubai, so please don’t read it as a forecast. Its lead and revenue figures belong to the business. I also don’t have ad images from this project that I can show here.</p>'),
  ('text', 'What I took from it', ul('<b>Agree what a good lead is before launch.</b> The sales team knows. Ask them first.', '<b>Clear beats clever</b> when people are nervous. Say what the service is, who it is for and what happens next.', '<b>Judge the campaign on cost per qualified lead.</b> The cheapest lead is often the most expensive one.')),
 ],
 'next': ('Selling a service people think hard about?', 'See how I approach <a class="v link" href="@svc-lead-generation">lead generation</a>, or read <a class="v link" href="@meta-budget-uae">how to set a Meta Ads budget in Dubai</a>.'),
},
{
 'id': 'cs-zee-real-estate', 'slug': 'case-studies/zee-real-estate', 'crumb': 'Zee Real Estate & Modus D3',
 'name': 'Zee Real Estate and Modus D3', 'years': 'Aug – Oct 2026', 'where': 'Dubai, UAE', 'role': 'Head of Marketing',
 'industry': 'Property, and an in-house creative agency', 'channels': 'Video, Meta Ads, content calendars', 'logo': 'zee-real-estate', 'thumb': 'reel-zee-sharjah-villa',
 'kind_label': 'In-house role, with a team',
 'seo_title': 'Case Study: Zee Real Estate & Modus D3, Dubai',
 'desc': 'Abhishek Prakash as Head of Marketing at Zee Real Estate and its in-house agency Modus D3 in Dubai: reel scripts, property campaigns, calendars and editors.',
 'excerpt': 'Head of Marketing for a Dubai property company and its in-house agency: scripts, campaigns and a team of editors.',
 'summary': 'I set the marketing direction for a Dubai property company and its in-house agency, wrote the reel scripts, planned the calendars and kept a team of video editors moving.',
 'h1': 'Selling property to people who scroll past property.',
 'lead': 'From August to October 2026 I was Head of Marketing at Zee Real Estate in Dubai and at Modus D3, its in-house agency for advertising, branding, video and digital publishing.',
 'parts': [
  ('text', 'The challenge', '<p>Every Dubai property feed looks the same: a render, a price, “limited units”. Buyers have seen it all by lunchtime. And behind the scenes, one creative team was serving several businesses that spoke to very different customers.</p>'),
  ('text', 'What we wanted', ul('Property content that answers a buyer’s real question', 'Awareness and enquiries for Zee’s projects', 'A steady flow of work for each brand, without projects blocking each other')),
  ('text', 'The strategy', '<p>Start from the question, not the listing. A family wonders whether a Golden Visa covers the children. An investor compares a villa in Sharjah with a two-bedroom flat in Gurgaon. Each question became a script, and each script had one job.</p>'),
  ('full', 'Reels I scripted', '<p class="part-note">Three of the reels I wrote for Zee Real Estate. I scripted more than these.</p>' + reels(['reel-zee-20-70-plan', 'reel-zee-sharjah-villa', 'reel-zee-golden-visa'])),
  ('duo', 'Who did what', duo(['Set the marketing plan and content strategy for each brand', 'Wrote the video scripts and creative concepts', 'Planned the social media calendars', 'Planned and ran property promotion campaigns', 'Briefed and coordinated the video editors'], 'What the team did', 'The presenters, videographers, designers and editors at Zee and Modus D3 filmed, designed and cut the work. I wrote, planned and coordinated it through to the final version.')),
  ('text', 'The result', '<p class="big-line">Several brands, one team, one calendar everyone could follow.</p><p>It was a three-month role, so I’m not going to claim a transformation. What it left behind was a working rhythm from question to script to finished reel, and a body of property content that talks to buyers instead of at them.</p>'),
  ('text', 'What I took from it', ul('<b>A good question outperforms a good render</b> as an opening line. People stop for something they were already wondering.', '<b>Editors need a brief, not a mood.</b> Hook, message, ending, references.', '<b>Each brand needs its own voice</b>, even when one team makes everything.')),
 ],
 'next': ('Marketing property in Dubai?', 'Read <a class="v link" href="@ind-real-estate">how I’d market a brokerage or developer</a>, or about <a class="v link" href="@svc-lead-generation">lead generation</a>.'),
},
{
 'id': 'cs-dr-sara', 'slug': 'case-studies/dr-sara-hashemi', 'crumb': 'Dr. Sara Hashemi',
 'name': 'Dr. Sara Hashemi', 'years': '2026', 'where': 'Dubai, UAE', 'role': 'Website and reel scripts',
 'industry': 'Dentistry', 'channels': 'Website, Instagram reels', 'logo': None, 'thumb': 'site-dr-sara', 'wide': True,
 'kind_label': 'Client of Modus D3', 'url': 'https://drsarahashemi.com/', 'domain': 'drsarahashemi.com',
 'seo_title': 'Case Study: Dr. Sara Hashemi, Dentist in Dubai',
 'desc': 'Abhishek Prakash built drsarahashemi.com and scripted Instagram reels for Dr. Sara Hashemi, a dentist in Dubai, while working at the agency Modus D3.',
 'excerpt': 'A website that leads to a booking, and reels that answer what patients are too shy to ask.',
 'summary': 'Dr. Sara is a dentist in Dubai and was a client of Modus D3. I made her website and scripted reels that answer the questions patients usually keep to themselves.',
 'h1': 'A dentist people meet before the appointment.',
 'lead': 'Dr. Sara Hashemi is a dentist in Dubai and was a client of Modus D3 while I was there. I made her website and wrote scripts for her Instagram reels.',
 'parts': [
  ('text', 'The challenge', '<p>People put off the dentist. They worry about the cost, the pain and being told off. A page of treatments and stock smiles does nothing about that. Seeing the person who will be holding the drill does.</p>'),
  ('text', 'What we wanted', ul('Put a real, friendly dentist in front of nervous patients', 'Make booking possible within a few seconds of landing', 'Explain treatments in words a patient would use')),
  ('full', 'The website', '<div class="site-pair">' + shot('site-dr-sara', 'wide') + shot('site-dr-sara-mobile', 'tall') + '</div><p class="part-note"><a class="v link" href="https://drsarahashemi.com/" target="_blank" rel="noopener">Visit drsarahashemi.com</a></p>'),
  ('text', 'How the page works', ul('<b>First screen:</b> who she is, a free consultation, and WhatsApp for people who would rather type than call', '<b>Treatments:</b> each one explained simply, without the vocabulary of a textbook', '<b>Questions:</b> the worries patients raise, answered on the page', '<b>Booking:</b> a short form that asks for the treatment and a preferred time')),
  ('full', 'Reels I scripted', '<p class="part-note">One question per reel, answered by the dentist herself.</p>' + reels(['reel-sara-teeth-moving', 'reel-sara-teeth-model', 'reel-sara-sparkling-water'])),
  ('duo', 'Who did what', duo(['Made the website', 'Wrote the reel scripts and hooks'], 'What others did', 'Dr. Sara provides the dental knowledge and presents every reel herself. Filming and editing were team work at Modus D3.')),
  ('text', 'The result', '<p>The website is live and takes bookings, and the reels are on Instagram. Patient and booking numbers belong to the clinic, so there are none here.</p>'),
  ('text', 'What I took from it', ul('<b>Fear is the real competitor.</b> For a clinic, the page has to calm people before it sells anything.', '<b>Odd questions travel.</b> “The truth about sparkling water” gives people a reason to watch a dentist on their day off.')),
 ],
 'next': ('Run a clinic or a practice?', 'See <a class="v link" href="@svc-web">website optimisation</a> and <a class="v link" href="@svc-content">content strategy and video scripts</a>.'),
},
{
 'id': 'cs-content-planning', 'slug': 'case-studies/content-planning', 'crumb': 'The District and WrapShap',
 'name': 'The District and WrapShap', 'years': '2026', 'where': 'Pakistan, planned remotely', 'role': 'Content planning',
 'industry': 'Co-working, phone accessories', 'channels': 'Instagram reels', 'logo': 'the-district', 'thumb': 'reel-district-kitchen',
 'kind_label': 'Content planning',
 'seo_title': 'Case Study: Reel Planning for The District & WrapShap',
 'desc': 'Reel ideas Abhishek Prakash planned for The District, a co-working space in Lahore, and WrapShap, a phone protection brand in Pakistan, and why they work.',
 'excerpt': 'Reel ideas for a co-working space and a phone protection brand: show the problem, then prove the product.',
 'summary': 'Two brands with ordinary products, a desk and a screen protector. I planned the reel ideas that make them worth watching.',
 'h1': 'Making a desk and a screen protector worth watching.',
 'lead': 'The District is a co-working space in Lahore. WrapShap makes screen protectors and phone skins. I planned content for both, working remotely.',
 'parts': [
  ('text', 'The challenge', '<p>Neither product is exciting on its own. Nobody opens Instagram hoping to see a desk. So the idea has to do the work: find the moment when someone needs this thing, and start there.</p>'),
  ('full', 'The District: start with the problem', '<p class="part-note">A man works from his kitchen at night. The office comes later.</p>' + reels(['reel-district-kitchen', 'reel-district-find-your-workspace', 'reel-district-desk'])),
  ('full', 'WrapShap: prove it on camera', '<p class="part-note">Claims about strength are easy to ignore. A wire brush on a screen is not. I planned more reels than the two shown here.</p>' + reels(['reel-wrapshap-wire-brush', 'reel-wrapshap-exact-model'])),
  ('duo', 'Who did what', duo(['Planned the reel ideas and what each one should do', 'Planned the content for both pages'], 'What others did', 'Filming, editing and publishing were done by others.')),
  ('text', 'The result', '<p>The reels are live on Instagram. My part was the planning, so there are no performance figures for me to claim here.</p>'),
  ('text', 'What I took from it', ul('<b>Tension first, product second.</b> The kitchen makes the desk interesting.', '<b>If you can test it, film the test.</b> A demonstration needs no adjectives.')),
 ],
 'next': ('Have a product that’s hard to film?', 'That’s usually an idea problem. See <a class="v link" href="@svc-content">content strategy and video scripts</a>.'),
},
{
 'id': 'cs-seo-website', 'slug': 'case-studies/seo-abhishekreally', 'crumb': 'SEO for this website', 'date': '2026-12-30',
 'name': 'SEO for this website', 'years': 'Nov – Dec 2026', 'where': 'Dubai and Kerala', 'role': 'SEO, content and website',
 'industry': 'Personal brand', 'channels': 'Google search, organic only', 'logo': None, 'thumb': None,
 'kind_label': 'My own website', 'verdict': '4X', 'verdict_label': 'as many appearances in Google in 28 days as in the 28 days before',
 'tile': ('4X', 'as many Google appearances'),
 'seo_title': 'SEO Case Study: A New Website in Six Weeks',
 'desc': 'How Abhishek Prakash grew a new website from 311 to 1,344 Google impressions per 28 days: the real Search Console numbers, and what hasn’t worked yet.',
 'excerpt': 'Six weeks of SEO on a new site, with the real Search Console numbers, good and bad.',
 'summary': 'I tell clients to ask an SEO person for their Search Console. Here is mine: a new website, six weeks of work, what moved and what hasn’t yet.',
 'h1': 'Six weeks of SEO, with the numbers left in.',
 'lead': 'I tell clients to ask any SEO person for their Search Console. This is mine. The website is this one, the work started in November 2026, and it is far from finished.',
 'parts': [
  ('text', 'The starting point', '<p>A new site with hardly any history in Google. In the week of 9 November it appeared in search 25 times. An audit on 16 November found something worse than low numbers: some internal links were broken, so neither readers nor Google could follow them to several pages.</p>'),
  ('text', 'What I wanted', ul('Fix what stopped Google from reading the site', 'Give every service and town one page of its own', 'Measure all of it, so the next step comes from data')),
  ('text', 'What I changed', ul('<b>Mid-November, repairs:</b> broken links, clean addresses, page titles, a sitemap and structured data', '<b>Mid to late November, pages:</b> services, Kerala towns such as <a class="v link" href="@kannur">Kannur</a>, and a guide to <a class="v link" href="@freelance-dubai">hiring a freelancer in Dubai</a>', '<b>December, speed:</b> lighter pages and fonts, and code that loads only when it’s needed', '<b>Throughout, listings:</b> a Google Business Profile and genuine directory profiles. No bought links')),
  ('full', 'What happened', '<p class="part-note">Weekly appearances went from 25 to more than 400.</p>' + seo_chart() + '<div class="gsc">' + shot('gsc-2026-12-28', 'wide') + '</div>'),
  ('text', 'Searches that moved', '<p>Average position in Google, 28 days to 28 December against the 28 days before. Lower is better.</p><div class="tbl"><table><thead><tr><th scope="col">Search</th><th scope="col">Before</th><th scope="col">After</th></tr></thead><tbody><tr><td>seo expert in kannur</td><td>18.6</td><td>9.5</td></tr><tr><td>freelance digital marketer in dubai</td><td>48.1</td><td>20.0</td></tr><tr><td>digital marketing strategist in calicut</td><td>81.3</td><td>41.9</td></tr></tbody></table></div><p>These are low-volume searches, and positions change from day to day.</p>'),
  ('text', 'What hasn’t worked yet', '<p class="big-line">Four times the appearances. About the same number of clicks.</p><p>The site had 22 clicks in the latest 28 days and 25 in the 28 days before. Most pages still sit on page two or lower, where few people look. Growth from a small base also looks bigger than it is. So this is a good start, not a success story.</p>'),
  ('text', 'Who did what', '<p>I ran the project and made the decisions, with AI tools helping on code and drafts. The measuring was done in Search Console, Google Analytics and Ahrefs’ free tools.</p>'),
  ('text', 'What I’m doing next', ul('Moving the pages that are close to page one, instead of publishing more', 'Asking past clients for honest Google reviews, because local searches lead with the map', 'Adding real proof to the pages that ask people to trust me')),
  ('text', 'What I took from it', ul('<b>Repairs come before content.</b> A new page can’t help if Google can’t reach it.', '<b>One page, one search.</b> The Kannur SEO page answers one question, and it brings about half of the clicks.', '<b>Being seen and being chosen are different jobs.</b> The first has started. The second is next.')),
 ],
 'next': ('Want to know where your site stands?', 'See <a class="v link" href="@svc-seo">SEO in Dubai</a> or <a class="v link" href="@kn-seo">SEO in Kannur</a>, and I’ll start with your own Search Console.'),
},
]
