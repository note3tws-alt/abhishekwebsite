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
# While TESTIMONIALS is empty the home page shows this many clearly marked empty places, as Abhishek asked on 27 Dec 2026.
# They disappear by themselves as real quotes are added. Set to 0 to hide the section until then.
TESTIMONIAL_PLACEHOLDERS = 3

# Jobs, latest first. Shown on /hire-me and, in short, on the home page. Keep in step with src/cv/cv.html.
# (when, short period, title, organisation, page id, one line for the home page, duties, result)
EXPERIENCE = [
    ('Aug – Oct 2026', '2026', 'Head of Marketing', 'Zee Real Estate and Modus D3, Dubai', 'cs-zee-real-estate',
     'Strategy, reel scripts, calendars and property campaigns, with a team of video editors.',
     ['Set content strategy for several brands and industries', 'Wrote video scripts and creative concepts', 'Planned the social media calendars',
      'Briefed and coordinated video editors', 'Ran property promotion campaigns', 'Oversaw content production from script to final cut'],
     'Modus D3 is Zee’s in-house agency for advertising, branding, video and digital publishing.'),
    ('2025 – 2026', '2025 – 2026', 'Digital Marketing, Meta Ads and Lead Generation', 'A business consultancy, Dubai', 'cs-consultancy',
     'Meta Ads and lead generation for immigration and business setup services.',
     ['Planned and ran Meta Ads campaigns', 'Built the lead generation strategy', 'Created ad concepts and creatives', 'Improved lead quality and conversions', 'Tracked return on ad spend'],
     '13X return on ad spend on the Meta Ads campaigns.'),
    ('2020 – 2024', '2020 – 2024', 'Digital Marketing and Social Media Lead', 'Unicorn Bakes, Payyanur, Kerala', 'cs-unicorn-bakes',
     'Everything online for a customised cake shop, from Meta Ads to influencers.',
     ['Planned and ran Meta Ads campaigns', 'Built the content strategy and monthly calendar', 'Came up with offers, themes and ad concepts',
      'Planned and coordinated product shoots', 'Found, onboarded and managed influencers', 'Managed the shop’s whole online presence'],
     '10–15X return on ad spend on the Meta Ads campaigns I ran. The shop became one of the leading customised cake shops in its town.'),
    ('2020 – present', '2020 – present', 'Freelance Digital Marketer', 'Brands in the UAE and India', 'clients',
     'Ads, content, SEO and websites for property, perfume, salon and retail brands.',
     ['Meta Ads, Google Ads and lead generation', 'SEO and content for small and mid-sized brands', 'Websites for THEGLODOC, Brandvo Digital and Thudakkam Matrimony', 'Reel planning for The District and WrapShap'],
     'Alongside the roles above.'),
]
# Creator project: listed separately from the jobs and not counted in the years of professional experience
CREATOR = ('2011 – 2018', '2011 – 2018', 'Creator', '@TheWorldStories, my own travel page on Twitter', 'cs-theworldstories',
     'Built alone and without ads to more than 3.2 million followers.',
     ['Started the page from zero', 'Chose, wrote and published every post', 'Learned audience building and organic growth by doing it daily', 'Kept one theme and one standard for seven years'],
     '3.21M followers, recorded by the Internet Archive in July 2017. Among the most-followed travel pages in its category in 2016.')

# (icon, skill, what it means in practice and where it was used)
SKILLS = [
    ('megaphone', 'Meta Ads', 'Planning, targeting, creative testing and weekly changes. 10–15X ROAS on my campaigns for Unicorn Bakes, 13X for a business consultancy in Dubai.'),
    ('search', 'Google Ads', 'Search and call campaigns, keyword and negative-keyword lists, ad copy and conversion tracking.'),
    ('globe', 'SEO', 'Technical, on-page and local SEO. I built and maintain the SEO of this website myself.'),
    ('share', 'Social media management', 'Calendars, posting and community. I ran @TheWorldStories alone to 3.2M+ followers.'),
    ('pen', 'Content marketing', 'Video scripts, creative concepts, shoot planning and editor briefs, for real estate, food and beauty brands.'),
    ('users', 'Influencer marketing', 'Finding, onboarding and briefing creators. I managed local influencers at Unicorn Bakes for four years.'),
    ('funnel', 'Lead generation', 'Lead forms, click-to-WhatsApp campaigns and qualifying questions, judged on lead quality. Used for a business consultancy and Zee Real Estate.'),
    ('chart', 'Google Analytics', 'GA4 set-up, events and conversions, so enquiries can be traced back to a campaign.'),
    ('target', 'Google Search Console', 'Indexing, sitemaps, search terms and page performance, used on this website and in SEO work.'),
    ('code', 'WordPress', 'Website set-up, content updates, on-page SEO and landing pages.'),
    ('grid', 'Canva', 'Posters, social posts and ad creatives, on brand and on time.'),
    ('sliders', 'Marketing strategy', 'Goals, channels, budgets and calendars. I set the direction for several brands at Zee Real Estate and Modus D3.'),
    ('cal', 'Campaign reporting', 'Weekly and monthly reports in leads, cost per lead, sales and ROAS, with what happens next.'),
]

# The career on one line (/about and /hire-me): (label, detail, from, to, kind, page id). Whole years, drawn to the nearest year,
# except Zee Real Estate (Aug to Oct 2026). kind: own = creator project, work = professional work, study = education.
TIMELINE = [
    ('@TheWorldStories', '2011 – 2018. Creator', 2011, 2019, 'own', 'cs-theworldstories'),
    ('Unicorn Bakes', '2020 – 2024. Marketing lead', 2020, 2025, 'work', 'cs-unicorn-bakes'),
    ('Freelance projects', '2020 – present', 2020, 2027, 'work', 'clients'),
    ('Business consultancy, Dubai', '2025 – 2026. Meta Ads and leads', 2025, 2026.58, 'work', 'cs-consultancy'),
    ('Zee Real Estate and Modus D3', 'Aug – Oct 2026. Head of Marketing', 2026.58, 2026.84, 'work', 'cs-zee-real-estate'),
    ('Education', 'BBM 2014 – 2017, diploma 2018, post graduate program 2023', [(2014, 2018), (2018, 2019), (2023, 2024)], None, 'study', 'hire'),
]
