# Career facts used by the recruiter section, the Hire Me page and (as text) the CV in src/cv/cv.html.
# Edit here, then run `python3 build.py`. Lists marked EDITABLE start empty on purpose: the matching block stays
# hidden on the website until a real entry is added. Never fill them with anything Abhishek can't show proof of.

CV_FILE = 'Abhishek-Prakash-CV.pdf'     # lives in src/cv/, served at /Abhishek-Prakash-CV.pdf

ROLES = ['Digital Marketing Specialist', 'Digital Marketing Executive', 'Performance Marketing Executive',
         'Social Media Marketing Executive', 'SEO Specialist', 'Marketing Coordinator']

TOOLS = ['Meta Ads Manager', 'Google Ads', 'Google Analytics', 'Google Search Console', 'WordPress', 'Canva', 'CapCut']
LANGUAGES = ['English', 'Malayalam', 'Hindi']

# (name, place, when)
EDUCATION = [
    ('Post Graduate Program in Digital Marketing', 'Digital Academy 360', '2023'),
    ('Diploma in Digital Marketing', 'Practix, Kozhikode', '2018'),
    ('Bachelor of Business Management (BBM)', 'Kannur University', '2014 – 2017'),
]

# EDITABLE: professional certifications. Example entry:
#   ('Google Ads Search Certification', 'Google Skillshop', '2026', 'https://link-to-the-certificate'),
CERTIFICATIONS = []

# EDITABLE: extra facts UAE recruiters ask for. Shown in "At a glance" on /hire-me once filled. Example entries:
#   ('Visa status', 'Employment visa, transferable'), ('Notice period', 'Immediate'), ('UAE driving licence', 'Yes'),
RECRUITER_FACTS = []

# EDITABLE: real testimonials, with the person's permission. Example entry:
#   {'quote': '...', 'name': 'Full name', 'role': 'Job title, Company', 'link': 'https://www.linkedin.com/in/...'},
TESTIMONIALS = []

# (icon, skill, what it means in practice and where it was used)
SKILLS = [
    ('megaphone', 'Meta Ads', 'Campaign planning, targeting, creative testing and weekly optimisation. An average 10–15X ROAS across the brands I manage.'),
    ('search', 'Google Ads', 'Search and call campaigns, keyword and negative-keyword lists, ad copy and conversion tracking.'),
    ('globe', 'SEO', 'Technical, on-page and local SEO. I built and maintain the SEO of this website myself.'),
    ('share', 'Social media management', 'Calendars, posting and community. I ran @TheWorldStories alone to 3.2M+ followers.'),
    ('pen', 'Content marketing', 'Video scripts, creative concepts, shoot planning and editor briefs, for real estate, food and beauty brands.'),
    ('funnel', 'Lead generation', 'Lead forms, click-to-WhatsApp campaigns and qualifying questions, judged on lead quality.'),
    ('chart', 'Google Analytics', 'GA4 set-up, events and conversions, so enquiries can be traced back to a campaign.'),
    ('target', 'Google Search Console', 'Indexing, sitemaps, search terms and page performance, used on this website and in SEO work.'),
    ('code', 'WordPress', 'Website set-up, content updates, on-page SEO and landing pages.'),
    ('grid', 'Canva', 'Posters, social posts and ad creatives, on brand and on time.'),
    ('sliders', 'Marketing strategy', 'Goals, channels, budgets and calendars. I set the direction for several brands at Zee Real Estate and Modus D3.'),
    ('cal', 'Campaign reporting', 'Weekly and monthly reports in leads, cost per lead, sales and ROAS, with what happens next.'),
]
