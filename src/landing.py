# Service pages (/services/...) and case studies (/case-studies/...) for abhishekreally.com.
# build.py renders each entry into a page, adds it to the sitemap and writes its structured data.
# Content rules: no invented numbers, clients, results or credentials. Case studies separate
# Abhishek's own work from team work, and say plainly when figures are not published.

ROAS_NOTE = ('The 10–15X figure is an average return on ad spend on Meta Ads across the brands I manage. '
             'It is an average, not a promise: results depend on the product, offer, budget and market. '
             'Lead-generation campaigns are judged on cost per qualified lead, not ROAS.')

# ---------------------------------------------------------------- services
SERVICE_PAGES = [
{
 'id': 'svc-performance', 'slug': 'services/performance-marketing', 'crumb': 'Performance Marketing',
 'name': 'Performance Marketing',
 'seo_title': 'Performance Marketing Expert in Dubai | Abhishek Prakash',
 'desc': 'Performance marketing expert in Dubai: Meta and Google campaigns planned, tracked and optimised around sales and qualified leads, not likes. UAE & India.',
 'pill': 'Service · Performance marketing',
 'h1': 'Performance marketing expert in Dubai <span class="ghost">measured in sales and leads.</span>',
 'lead': 'I plan, run and optimise paid campaigns around one question: what did this bring the business? Every campaign starts with a clear goal, proper tracking and a budget that moves to what works.',
 'problems': [
   ('Spend without a target', 'No agreed cost per lead or ROAS, so nobody knows if a campaign is working. We set the number first.'),
   ('Tracking you can’t trust', 'If the pixel or conversion events are wrong, every decision after that is a guess. I check tracking before anything else.'),
   ('Channels in separate silos', 'Social, ads and the website run by different people with different goals. I plan them as one funnel.'),
   ('Budget stuck in old campaigns', 'Money keeps flowing to what worked last year. I move it every week to what works now.'),
 ],
 'local_h': 'Performance marketing <span class="ghost">in the UAE.</span>',
 'local': ['In Dubai most categories have well-funded agencies and big brands bidding for the same audience. A smaller business wins by being sharper, not by outspending: a clear offer, a tight audience and fast testing.',
           'I plan each campaign from the number that matters to you, such as cost per qualified lead or return on ad spend, and set the budget, audiences and creative tests around it. Meta Ads are my main channel; Google Ads come in where people already search for what you sell.'],
 'incl_h': 'What’s included <span class="ghost">in performance marketing.</span>',
 'incl_p': 'From the first plan to the weekly optimisation, handled by one person.',
 'incl': [
   ('target', 'Goal and funnel planning', 'One clear goal per campaign: sales, leads or messages, mapped to how your customers buy.'),
   ('chart', 'Tracking set-up checks', 'Conversion and ROAS tracking checked before money is spent, so results can be trusted.'),
   ('megaphone', 'Meta Ads campaigns', 'Facebook and Instagram campaigns planned, launched and scaled.'),
   ('pen', 'Creative testing', 'Several ad concepts and scripts tested at once, so the winners get the budget.'),
   ('sliders', 'Ongoing optimisation', 'Audiences, creatives and budgets adjusted as the data comes in.'),
   ('cal', 'Clear reporting', 'Reports in the terms you care about: enquiries, bookings and sales.'),
 ],
 'for': ['Brands selling online or through WhatsApp that want ads to pay for themselves', 'Service businesses that need a steady flow of enquiries', 'Teams already running ads who want an expert to take over or audit them'],
 'steps': [('Audit and plan', 'I look at what you’ve run before, your offer and your numbers, then write the plan.'),
           ('Launch and test', 'Campaigns go live with several creatives and audiences to learn fast.'),
           ('Optimise and report', 'Budget moves to what works, and you get a clear report on results.')],
 'proof': ['cs-unicorn-bakes', 'cs-zee-real-estate'],
 'roas': True,
 'related': ['svc-meta-ads', 'svc-lead-generation', 'svc-consulting'],
 'faq': [
   ('What is performance marketing?', 'Advertising that is planned and judged by measurable results, such as sales, leads or messages, rather than reach or likes. Every campaign has tracking, a target and regular optimisation.'),
   ('Which platforms do you use?', 'Mainly Meta Ads (Facebook and Instagram), where most of my experience is. I also run Google Ads where search intent makes sense for the business.'),
   ('How do you measure success?', 'For e-commerce and retail, return on ad spend (ROAS) and sales. For lead generation, cost per qualified lead and how many leads turn into customers.'),
   ('What budget do I need?', 'It depends on your market, your offer and your goal. After a first conversation I recommend a starting budget and explain what it can realistically achieve.'),
   ('How soon will I see results?', 'Campaigns usually need a few weeks of testing before results settle. I share what’s working from the first week, and I never promise guaranteed results.'),
   ('Is performance marketing the same as digital marketing?', 'Performance marketing is the part of digital marketing that is paid for and judged by measurable actions, such as leads and sales. Content, SEO and social media support it, and I plan them together.'),
 ],
},
{
 'id': 'svc-meta-ads', 'slug': 'services/meta-ads', 'crumb': 'Meta Ads',
 'name': 'Meta Ads (Facebook & Instagram Ads)',
 'seo_title': 'Meta Ads Specialist in Dubai | Facebook & Instagram Ads',
 'desc': 'Meta Ads specialist in Dubai: Facebook and Instagram ads for sales, leads and WhatsApp enquiries, with creatives, tracking and honest reporting. 7+ years.',
 'pill': 'Service · Meta Ads',
 'h1': 'Meta Ads specialist in Dubai <span class="ghost">for Facebook and Instagram ads.</span>',
 'lead': 'Meta Ads are where most of my results come from. I plan the campaigns, write the ad concepts and scripts, set up the targeting, and optimise every week for sales, leads or WhatsApp enquiries.',
 'problems': [
   ('Clicks, but no sales', 'Usually a tracking, offer or audience problem, not a budget problem. I find which one before you spend more.'),
   ('Boosted posts instead of campaigns', 'Boosting is an expensive way to buy attention. Campaigns with one objective and tested creatives cost less per result.'),
   ('The same ads for months', 'Results slide when people have seen your ad ten times. I plan a steady flow of new concepts and scripts.'),
   ('Reports nobody can act on', 'Reach and impressions don’t pay rent. You get cost per lead, cost per sale and ROAS, plus what changes next.'),
 ],
 'local_h': 'Running Meta Ads <span class="ghost">for the Dubai market.</span>',
 'local': ['Dubai is a small, expensive and very mixed audience. One campaign may need to reach residents and visitors, Arabic and English speakers, and buyers in Dubai Marina as well as commuters from Sharjah. Broad “UAE, 18 to 65” targeting wastes money quickly here.',
           'What works in my experience is tight geography, creatives made for each audience, and click-to-WhatsApp campaigns, because many customers here would rather send a message than fill in a form. As Head of Marketing at Zee Real Estate I ran property promotion campaigns this way, and the same structure suits perfume, retail and service brands.',
           'Ad spend is billed by Meta to your own ad account. I never hold your budget, and the account, pixel and audiences stay yours if we stop working together.'],
 'incl_h': 'Meta Ads management, <span class="ghost">end to end.</span>',
 'incl_p': 'Facebook ads and Instagram ads run as one system from Meta Ads Manager.',
 'incl': [
   ('search', 'Account review', 'A look at past campaigns, tracking and creatives before anything new is launched.'),
   ('users', 'Audience targeting', 'Audiences built around who actually buys, by location, interest and behaviour.'),
   ('pen', 'Ad concepts and scripts', 'Creative concepts and video scripts written for Reels, Stories and Feed.'),
   ('megaphone', 'Campaign set-up', 'Sales, lead-form and click-to-WhatsApp campaigns structured for the goal.'),
   ('sliders', 'Weekly optimisation', 'Creatives, audiences and budgets adjusted based on results.'),
   ('chart', 'ROAS and lead reporting', 'Reports on return on ad spend, cost per lead and what to do next.'),
 ],
 'for': ['E-commerce and retail brands in the UAE and India', 'Real estate, consultancy and service businesses that need enquiries', 'Local Kerala businesses that want customers nearby'],
 'steps': [('Review', 'I review your account, offer and audience, and agree on one clear goal.'),
           ('Create and launch', 'I write the concepts and scripts and launch campaigns with several creatives.'),
           ('Scale what works', 'Winning ads and audiences get more budget, and the rest are cut.')],
 'proof': ['cs-unicorn-bakes', 'cs-zee-real-estate'],
 'roas': True,
 'related': ['svc-performance', 'svc-lead-generation', 'svc-content'],
 'faq': [
   ('Are Facebook ads and Instagram ads managed separately?', 'No. Both run from Meta Ads Manager, so I plan them together and let the results decide how much goes to each placement.'),
   ('Do you make the ad creatives?', 'I develop the creative concepts and write the video scripts. Filming and editing are done by your team, a videographer or editors I coordinate, depending on the project.'),
   ('What ROAS can I expect?', 'Across the brands I manage, Meta Ads average a 10–15X return on ad spend. That is an average, not a promise; your result depends on your product, offer, budget and market.'),
   ('Can you take over an existing ad account?', 'Yes. I start with a review of what has run so far, keep what works and fix tracking or structure problems before scaling.'),
   ('Do you run Meta Ads for real estate in Dubai?', 'Yes. I ran real estate marketing and property promotion campaigns as Head of Marketing at Zee Real Estate in Dubai.'),
   ('How much should I spend on Meta Ads in Dubai?', 'Work backwards from your goal: how many leads or sales you need and what each one is worth to you. Start with a test budget for a few weeks, then scale what proves itself. <a class="v link" href="@meta-budget-uae">This guide explains the method step by step.</a>'),
   ('Do you work with businesses outside Dubai?', 'Yes. I work with businesses in Abu Dhabi, Sharjah and the other emirates, and anywhere in Kerala. Campaign work happens online, and I can meet in person in Dubai.'),
 ],
},
{
 'id': 'svc-lead-generation', 'slug': 'services/lead-generation', 'crumb': 'Lead Generation',
 'name': 'Lead Generation',
 'seo_title': 'Lead Generation Specialist in Dubai | Abhishek Prakash',
 'desc': 'Lead generation specialist in Dubai for real estate, consultancy and service businesses: Meta lead forms, click-to-WhatsApp and campaigns tuned for lead quality.',
 'pill': 'Service · Lead generation',
 'h1': 'Lead generation specialist in Dubai <span class="ghost">built for quality, not just volume.</span>',
 'lead': 'Cheap leads that never answer the phone cost more than they save. I build lead-generation campaigns for consultancies, real estate and service businesses that bring people who are ready to talk.',
 'problems': [
   ('Leads that never answer', 'Cheap forms attract people who clicked by accident. Qualifying questions filter them out before they reach your team.'),
   ('Sales and marketing out of sync', 'Marketing counts forms, sales counts deals. We agree what a good lead is before launch.'),
   ('Leads that go cold', 'Each lead should reach your team straight away, by email, WhatsApp or a shared sheet, with the details they need.'),
   ('Bought lists and cold data', 'They hurt your brand and rarely convert. Every lead I generate asked to hear from you.'),
 ],
 'local_h': 'Generating leads <span class="ghost">for Dubai real estate and services.</span>',
 'local': ['Real estate shows clearly why lead quality matters in Dubai. A portal or a cheap lead form can bring hundreds of names, but brokers need buyers with a budget, a timeline and a reason to pick up the phone. At Zee Real Estate I ran property promotion campaigns with that in mind.',
           'The same method works for clinics, consultancies, training institutes and B2B services: agree what a qualified lead is, ask the right questions in the form or WhatsApp flow, and use your sales team’s feedback to improve the campaign every week.'],
 'incl_h': 'How I generate <span class="ghost">better leads.</span>',
 'incl_p': 'The ad is only half of it. The form, the follow-up and the feedback loop matter as much.',
 'incl': [
   ('funnel', 'Lead-generation strategy', 'The right offer, audience and channel for the kind of client you want.'),
   ('pen', 'Ad concepts and creatives', 'Messages that speak to serious buyers and filter out the rest.'),
   ('check', 'Qualifying questions', 'Lead forms and WhatsApp flows that ask the questions your sales team needs.'),
   ('building', 'Real estate campaigns', 'Property promotion and project launch campaigns for Dubai developers and agents.'),
   ('sliders', 'Lead quality optimisation', 'Campaigns adjusted using feedback on which leads turned into customers.'),
   ('chart', 'Cost per qualified lead', 'Reporting on qualified leads and conversions, not just form fills.'),
 ],
 'for': ['Consultancies and professional service firms', 'Real estate developers, brokers and agents in Dubai', 'Clinics, institutes and service businesses in Kerala'],
 'steps': [('Define a good lead', 'We agree on what a qualified lead looks like for your sales team.'),
           ('Build the campaign', 'Ads, forms and WhatsApp flows are set up to attract and qualify.'),
           ('Close the loop', 'Your feedback on lead quality shapes every round of optimisation.')],
 'proof': ['cs-zee-real-estate'],
 'roas': False,
 'related': ['svc-meta-ads', 'svc-performance', 'svc-consulting'],
 'faq': [
   ('What makes a lead “qualified”?', 'A lead that matches the client you want, has a real need and budget, and answers when your team follows up. We define it together before launch.'),
   ('Lead forms or WhatsApp: which is better?', 'Both can work. Lead forms collect details at scale; click-to-WhatsApp starts a conversation straight away. I usually test both and keep what brings better customers.'),
   ('Which industries have you generated leads for?', 'Real estate at Zee Real Estate in Dubai, plus property and land businesses in Kerala such as SAJ Realty and Land4Sale Payyanur.'),
   ('How do you measure lead generation?', 'By cost per qualified lead and how many leads become customers. Raw cost per lead alone can be misleading.'),
   ('Do you handle the follow-up calls?', 'No. Your sales team owns the follow-up. I make sure leads reach them quickly with the details they need, and use their feedback to improve the campaigns.'),
   ('How do I get real estate leads in Dubai?', 'Combine a specific project or offer, tight targeting by area and audience, a lead form or WhatsApp flow with qualifying questions, and fast follow-up. <a class="v link" href="@meta-ads-dubai-real-estate">My guide to Meta Ads for Dubai real estate</a> goes into detail.'),
 ],
},
{
 'id': 'svc-social-media', 'slug': 'services/social-media-marketing', 'crumb': 'Social Media Marketing',
 'name': 'Social Media Marketing',
 'seo_title': 'Social Media Marketing Expert in Dubai | Abhishek Prakash',
 'desc': 'Social media marketing expert in Dubai who grew a page to 3.2M+ followers: Instagram strategy, content calendars, Reels, influencer collaborations and growth.',
 'pill': 'Service · Social media marketing',
 'h1': 'Social media marketing expert in Dubai <span class="ghost">who built an audience of millions.</span>',
 'lead': 'I grew @TheWorldStories to 3.2M+ followers before I ever ran an ad. Today I use what that taught me to manage brands’ social media: strategy, content, community and influencer collaborations.',
 'problems': [
   ('Posting without a plan', 'Random posts when someone remembers. A monthly calendar built on content pillars fixes that.'),
   ('Good content, no reach', 'Formats and hooks matter as much as the idea. I write for the way people scroll today.'),
   ('Influencers who don’t fit', 'Big follower counts with the wrong audience. I look for creators your customers actually follow.'),
   ('A page that doesn’t bring enquiries', 'Followers are a means, not the goal. Clear calls to action and WhatsApp make the page work for sales.'),
 ],
 'local_h': 'Social media <span class="ghost">for Dubai brands.</span>',
 'local': ['Many Dubai customers check a brand’s Instagram before they call or visit, so your page works like a shop window. It needs to look active, answer the obvious questions and make it easy to message you.',
           'I plan content around your audience and the city’s calendar, such as Ramadan, Eid, Dubai Shopping Festival and UAE National Day, and work with creators who fit your brand rather than whoever has the most followers.',
           'If you need a freelance social media manager rather than an agency retainer, I can run your pages month to month, with your team or editors I coordinate handling filming and editing.'],
 'incl_h': 'Social media management <span class="ghost">that builds a following.</span>',
 'incl_p': 'Organic content and influencer work that makes your paid ads work harder.',
 'incl': [
   ('share', 'Social media strategy', 'What to post, where and why, built around your audience and goals.'),
   ('cal', 'Content calendars', 'Monthly calendars so your page stays active and consistent.'),
   ('video', 'Reels and short-form video', 'Concepts and scripts made for the way people scroll today.'),
   ('users', 'Influencer collaborations', 'Finding, onboarding and working with creators who fit your brand.'),
   ('star', 'Brand positioning', 'A clear, recognisable voice across Instagram and Facebook.'),
   ('chart', 'Engagement and growth tracking', 'Monthly look at what grew your audience and what to change.'),
 ],
 'for': ['Local brands in Kerala that want a stronger Instagram presence', 'Dubai businesses that need a consistent, professional page', 'Brands planning influencer collaborations'],
 'steps': [('Strategy', 'We agree on your audience, voice and the content pillars to post around.'),
           ('Create', 'I plan the calendar, write the scripts and coordinate shoots or creators.'),
           ('Grow', 'We track what works and do more of it each month.')],
 'proof': ['cs-theworldstories', 'cs-unicorn-bakes'],
 'roas': False,
 'related': ['svc-content', 'svc-meta-ads', 'svc-consulting'],
 'faq': [
   ('What did growing a 3.2M-follower page teach you?', 'How algorithms reward consistency, what makes people stop and share, and why audience comes before selling. The Internet Archive recorded @TheWorldStories at 3.21M followers in July 2017.'),
   ('Do you handle influencer marketing?', 'Yes. I identify suitable creators, handle onboarding and manage the collaboration, as I did for Unicorn Bakes in Payyanur.'),
   ('Which platforms do you manage?', 'Mainly Instagram and Facebook, where my clients’ customers are most active.'),
   ('Do you also run paid ads on social media?', 'Yes. Organic content and Meta Ads work best together, and I manage both.'),
   ('Can you be our freelance social media manager?', 'Yes. I can manage your Instagram and Facebook month to month: strategy, calendar, scripts, creator collaborations and reporting. Filming and editing are done by your team or editors I coordinate.'),
 ],
},
{
 'id': 'svc-content', 'slug': 'services/content-strategy', 'crumb': 'Content Strategy',
 'name': 'Content Strategy & Video Scripts',
 'seo_title': 'Content Strategy & Video Scripts in Dubai | Abhishek Prakash',
 'desc': 'Content strategy, video scripts, content calendars and production oversight for brands in Dubai and Kerala, from the first idea to the final edit.',
 'pill': 'Service · Content strategy',
 'h1': 'Content strategy and video scripts <span class="ghost">from concept to final cut.</span>',
 'lead': 'Good ads and good pages start with good content. I build content strategies for different industries, write the video scripts, plan the calendars and manage editors so production stays on track.',
 'local_h': 'Content for brands <span class="ghost">in the UAE.</span>',
 'local': ['As Head of Marketing at Zee Real Estate and Modus D3 in Dubai, I wrote video scripts, planned content calendars and managed video editors for several brands at once. Each brand needed its own voice, and each piece of content needed a job: awareness, trust or enquiries.',
           'That is how I plan content for clients now. Every video has a hook for the first seconds, a clear message and a reason to act, whether it runs as an ad or as an organic Reel.'],
 'incl_h': 'Content, <span class="ghost">planned and produced.</span>',
 'incl_p': 'One person responsible for the idea, the script and the finished piece.',
 'incl': [
   ('cal', 'Content strategy', 'Content pillars and formats chosen for your industry and audience.'),
   ('pen', 'Video scripts', 'Scripts for Reels, ads and brand videos, written to hold attention.'),
   ('star', 'Creative concepts', 'Campaign ideas that give every piece of content a reason to exist.'),
   ('video', 'Shoot coordination', 'Shot lists, schedules and on-the-day direction.'),
   ('team', 'Editor management', 'Briefing and coordinating video editors through to the final cut.'),
   ('grid', 'Content calendars', 'Monthly plans that keep every channel consistent.'),
 ],
 'for': ['Brands with a production team that needs direction', 'Real estate and property marketing teams', 'Businesses starting short-form video for the first time'],
 'steps': [('Plan', 'Strategy, pillars and a calendar agreed for the month.'),
           ('Script and shoot', 'Scripts written, shoots coordinated, editors briefed.'),
           ('Publish and learn', 'Content goes live, and results shape the next month’s plan.')],
 'proof': ['cs-zee-real-estate', 'cs-theworldstories'],
 'roas': False,
 'related': ['svc-social-media', 'svc-meta-ads', 'svc-performance'],
 'faq': [
   ('Do you film and edit the videos yourself?', 'I write the scripts, plan the shoots and manage the editors. At Zee Real Estate this was done with the Modus D3 creative team; for other clients it can be your team or freelancers I coordinate.'),
   ('Can you write scripts for ads as well as organic content?', 'Yes. Ad scripts are written for the first few seconds and a clear call to action; organic scripts focus on value and shareability.'),
   ('Which industries have you created content for?', 'Real estate, cakes and pastries, beauty and salons, and travel, across the UAE and India.'),
   ('How far ahead do you plan content?', 'Usually a month at a time, with room for timely posts and campaign launches.'),
 ],
},
{
 'id': 'svc-consulting', 'slug': 'services/digital-marketing-consulting', 'crumb': 'Consulting',
 'name': 'Digital Marketing Consulting',
 'seo_title': 'Digital Marketing Consultant in Dubai | Abhishek Prakash',
 'desc': 'Digital marketing consultant in Dubai: ad account and social media audits, growth strategy and guidance for in-house teams, from a hands-on marketer.',
 'pill': 'Service · Consulting',
 'h1': 'Digital marketing consultant in Dubai <span class="ghost">for brands that want a clear plan.</span>',
 'lead': 'Not every business needs a full-time marketer. Sometimes you need someone experienced to look at what you’re doing, tell you honestly what is and isn’t working, and give your team a plan.',
 'local_h': 'An independent view <span class="ghost">for Dubai businesses.</span>',
 'local': ['Many Dubai businesses already pay an agency, a freelancer or an in-house marketer, and still can’t tell what is working. A consultant’s job is to give an honest, independent answer and a plan.',
           'I have worked on both sides: running campaigns hands-on, and as Head of Marketing at Zee Real Estate and Modus D3, managing content, editors and campaigns across several brands. That is the view I bring to an audit.'],
 'incl_h': 'Consulting <span class="ghost">that ends in a plan you can use.</span>',
 'incl_p': 'Practical advice from someone who still runs campaigns every week.',
 'incl': [
   ('search', 'Ad account audit', 'A review of your Meta Ads set-up, tracking, creatives and spend.'),
   ('share', 'Social media audit', 'What your pages say about you and how to improve them.'),
   ('target', 'Growth strategy', 'Which channels to focus on, in what order and with what budget.'),
   ('team', 'Team guidance', 'Direction for in-house marketers, creative teams and video editors.'),
   ('funnel', 'Funnel review', 'From ad to enquiry to sale: where people drop off and why.'),
   ('cal', 'Action plan', 'A written plan with priorities your team can act on.'),
 ],
 'for': ['Founders who want a second opinion before spending more on ads', 'In-house teams that need senior direction', 'Businesses choosing between doing it themselves and hiring help'],
 'steps': [('Listen', 'We talk through your business, goals, numbers and current marketing.'),
           ('Review', 'I review your accounts, pages and funnel.'),
           ('Recommend', 'You get clear recommendations and a prioritised plan.')],
 'proof': ['cs-zee-real-estate'],
 'roas': False,
 'related': ['svc-performance', 'svc-meta-ads', 'svc-lead-generation'],
 'faq': [
   ('What’s the difference between consulting and management?', 'With consulting, I review and advise and your team does the work. With management, I run the campaigns and content myself.'),
   ('Can you work with my existing agency or team?', 'Yes. I can review their work, set priorities and guide them, as I did coordinating creative teams and editors at Zee Real Estate and Modus D3.'),
   ('Is consulting available for businesses in Kerala?', 'Yes. I work with businesses in Dubai and anywhere in Kerala, over calls, video meetings and WhatsApp.'),
   ('What do I need to share before we start?', 'Access to your ad account and pages if possible, your goals, and any numbers you track today, such as enquiries and sales.'),
   ('How much does a digital marketing consultant cost in Dubai?', 'It depends on the scope: a one-off audit and plan costs less than ongoing advice. I quote once I understand what you need, before any work starts.'),
 ],
},
{
 'id': 'svc-google-ads', 'slug': 'services/google-ads', 'crumb': 'Google Ads',
 'name': 'Google Ads Management',
 'seo_title': 'Google Ads Specialist in Dubai | PPC by Abhishek Prakash',
 'desc': 'Google Ads specialist in Dubai: search campaigns for customers ready to buy, with keyword research, ad copy, conversion tracking and honest reporting.',
 'pill': 'Service · Google Ads (PPC)',
 'h1': 'Google Ads specialist in Dubai <span class="ghost">for customers ready to buy.</span>',
 'lead': 'Meta Ads create demand; Google Ads capture it. When someone in Dubai searches for exactly what you sell, a well-built search campaign puts you in front of them at the moment they are ready to call.',
 'problems': [
   ('Paying for the wrong searches', 'Broad keywords and no negative list mean you pay for clicks from job seekers and DIY researchers.'),
   ('Every ad goes to the home page', 'People searching for one service should land on a page about that service, with a clear way to call or message.'),
   ('No idea which ads bring enquiries', 'Without call, form and WhatsApp tracking, Google optimises for clicks, not customers.'),
   ('Automated campaigns left alone', 'Smart campaigns still need someone checking search terms, placements and lead quality every week.'),
 ],
 'local_h': 'Google Ads <span class="ghost">in a competitive city.</span>',
 'local': ['Clicks in Dubai can be expensive in categories like real estate, clinics, legal and home services, because agencies and large brands bid on the same words. The answer is precision: tight keyword lists, negative keywords, sensible ad schedules and landing pages that answer the search.',
           'Most of my experience is in Meta Ads, and I use Google Ads as the second channel that catches people who are already looking. Search catches demand; Meta creates it. I report on calls, form leads and WhatsApp clicks, not just clicks, and I will tell you if Google Ads are not the right fit.'],
 'incl_h': 'Google Ads management, <span class="ghost">built around enquiries.</span>',
 'incl_p': 'Search campaigns planned, tracked and optimised by one person.',
 'incl': [
   ('search', 'Keyword and intent research', 'The searches your customers use when they are ready to buy, and the ones to exclude.'),
   ('megaphone', 'Search and call campaigns', 'Ads that bring calls, WhatsApp messages and form enquiries.'),
   ('pen', 'Ad copy and landing pages', 'Ads that match the search, sent to a page that answers it.'),
   ('chart', 'Conversion tracking', 'Calls, forms and WhatsApp clicks tracked so results can be trusted.'),
   ('sliders', 'Weekly optimisation', 'Search terms, bids, keywords and ads reviewed as the data comes in.'),
   ('cal', 'Clear reporting', 'Reports in enquiries and cost per enquiry, not just clicks.'),
 ],
 'for': ['Service businesses in Dubai with people actively searching for them', 'Real estate projects, clinics and training institutes', 'Businesses already on Meta Ads that want to catch search demand too'],
 'steps': [('Check the demand', 'I look at what people search for and what it costs before any budget is spent.'),
           ('Build and track', 'Campaigns, ads, landing pages and tracking set up for one clear goal.'),
           ('Optimise and report', 'Budget moves to what brings enquiries, and you get a clear report.')],
 'proof': ['cs-zee-real-estate', 'cs-unicorn-bakes'],
 'roas': False,
 'related': ['svc-meta-ads', 'svc-performance', 'svc-seo'],
 'faq': [
   ('Google Ads or Meta Ads: which is better for my business?', 'If people already search for what you sell, Google Ads catch them at the right moment. If they don’t search yet, Meta Ads create demand. Many businesses do best with both. <a class="v link" href="@google-vs-meta-uae">I compare the two here.</a>'),
   ('What budget do Google Ads need in Dubai?', 'It depends on how many people search for your service and how competitive the keywords are. I check the expected cost per click first, then recommend a starting budget and what it can realistically bring.'),
   ('Can you take over my existing Google Ads account?', 'Yes. I start with a review of search terms, tracking and structure, keep what works and fix the rest before spending more.'),
   ('Will I own the account?', 'Yes. Campaigns run in your own Google Ads account and you pay Google directly. I never hold your ad budget.'),
   ('Do you guarantee the top position?', 'No. Position depends on your bids, ad quality and competitors. I focus on cost per enquiry, which matters more than position.'),
 ],
},
{
 'id': 'svc-seo', 'slug': 'services/seo', 'crumb': 'SEO',
 'name': 'SEO Services',
 'seo_title': 'SEO Consultant in Dubai | Freelance SEO by Abhishek Prakash',
 'desc': 'Freelance SEO consultant in Dubai: technical SEO, local SEO, on-page content and AI search readiness for UAE businesses. Honest reporting, no ranking guarantees.',
 'pill': 'Service · SEO',
 'h1': 'SEO consultant in Dubai <span class="ghost">for businesses that want to be found.</span>',
 'lead': 'When a customer in Dubai searches for what you sell, your business should be in the results they trust. I handle the technical work, the pages and your local presence, and report in plain language on what changed.',
 'problems': [
   ('A website Google can’t read well', 'Slow pages, missing titles, broken links or no sitemap hold back everything else. I fix the foundations first.'),
   ('One page trying to rank for everything', 'Each service needs its own page with its own search intent, or your pages compete with each other.'),
   ('Invisible on Google Maps', 'If you are eligible for a Google Business Profile, a complete and active one is often the quickest local win.'),
   ('No idea what SEO is doing', 'You get Search Console numbers each month: impressions, clicks, top searches and enquiries.'),
 ],
 'local_h': 'SEO <span class="ghost">in the Dubai market.</span>',
 'local': ['Search results for Dubai services are crowded with agencies, directories and marketplaces. A smaller business wins with specific pages that answer real questions, a clean technical set-up, a complete Google Business Profile where it is eligible, and steady, genuine links.',
           'I built this website’s SEO myself: clean URLs, structured data, a sitemap, service and location pages and articles, all tracked in Google Search Console. I bring the same method to your site, sized to your budget. SEO takes months, nobody can honestly guarantee a ranking, and I report on real measures.',
           'Google’s AI Overviews and assistants such as ChatGPT and Perplexity now answer many questions directly. Clear, factual pages with consistent business details give them something accurate to use. I can’t promise you will be cited, but I make your site easy to understand.'],
 'incl_h': 'What SEO includes <span class="ghost">for a UAE business.</span>',
 'incl_p': 'Technical, on-page, local and off-page SEO, handled by one person.',
 'incl': [
   ('code', 'Technical SEO', 'Speed, mobile, indexing, sitemaps, redirects and structured data checked and fixed.'),
   ('search', 'Keyword research and mapping', 'The words your customers type, each mapped to one page so pages don’t compete.'),
   ('pen', 'On-page SEO and content', 'Titles, headings, copy, FAQs and internal links written for people first.'),
   ('pin', 'Local SEO', 'Google Business Profile set-up where eligible, categories, photos, posts and review requests.'),
   ('globe', 'Genuine links and listings', 'Directories, partners and press that make sense for your business. No bought links.'),
   ('chart', 'Search Console reporting', 'Monthly reports on impressions, clicks, top searches and enquiries.'),
 ],
 'for': ['Dubai service businesses with a website that brings few enquiries', 'WordPress sites that need a technical clean-up', 'Businesses running ads that want free search traffic too'],
 'steps': [('Audit', 'I check your site, your Google presence and the searches that matter, and list what to fix first.'),
           ('Fix and build', 'Technical fixes and page improvements first, then new pages and content.'),
           ('Grow and report', 'Steady monthly work and a clear report on what moved and what comes next.')],
 'proof': ['cs-theworldstories', 'cs-unicorn-bakes'],
 'roas': False,
 'related': ['svc-google-ads', 'svc-content', 'svc-consulting'],
 'faq': [
   ('How long does SEO take in Dubai?', 'Usually several months before results are steady, depending on your website, your category and the competition. Technical fixes and a good Google Business Profile can help sooner.'),
   ('Can you guarantee first page rankings?', 'No, and be careful with anyone who does. I promise the work, clear reporting and honest advice on what is realistic.'),
   ('Can I get a Google Business Profile without an office in Dubai?', 'Only if you serve customers at their location or have a real place where customers are served. Google does not allow virtual offices or addresses you don’t staff. I check eligibility before setting one up.'),
   ('Do you do WordPress SEO?', 'Yes. Most SEO work applies directly to WordPress, and I also manage WordPress websites.'),
   ('Do you build links?', 'Only genuine ones: directories, partners, suppliers and press. I don’t buy links or use link networks, because they put your site at risk.'),
   ('How much does SEO cost?', 'It depends on the size of your site and how competitive your category is. After a first conversation I recommend a starting scope and explain what it can realistically achieve.'),
 ],
},
]

# ---------------------------------------------------------------- case studies
CASE_STUDIES = [
{
 'id': 'cs-theworldstories', 'slug': 'case-studies/theworldstories', 'crumb': '@TheWorldStories',
 'industry': 'Travel media · Twitter',
 'summary': 'I started the page in 2011 with no budget or team, posted every day around destinations and travel photography, and grew it organically, without paid ads.',
 'result': '3.21M followers and 60.3K tweets, recorded by the Internet Archive on 26 July 2017. The most-followed travel page on Twitter in 2016.',
 'name': '@TheWorldStories', 'years': '2011 – 2018', 'where': 'Twitter · worldwide audience', 'role': 'Creator and sole manager',
 'channels': 'Twitter, organic content', 'logo': None,
 'seo_title': 'Case Study: Growing @TheWorldStories to 3.2M Followers',
 'desc': 'How Abhishek Prakash built @TheWorldStories, a travel page on Twitter, from scratch to 3.21M followers, with the archived proof and the lessons for brands.',
 'excerpt': 'A travel page on Twitter, started from scratch in 2011 and grown to 3.21M followers by 2017.',
 'h1': '@TheWorldStories: <span class="ghost">from zero to 3.2M followers on Twitter.</span>',
 'lead': 'Before I worked in marketing, I built a travel page on Twitter from scratch. It grew to over 3.2 million followers and taught me how audiences really grow.',
 'body': '''
<h2>The context</h2>
<p>In 2011 I created @TheWorldStories, a travel page on Twitter built around beautiful destinations and photography. There was no brand, budget or team behind it. It was a personal project.</p>
<h2>My role</h2>
<p>I created the page and managed it myself: choosing the content, posting, and learning what made people follow and share. This is my own work, not a team result.</p>
<h2>What I did</h2>
<ul>
<li>Built the page from scratch around one clear theme: travel destinations and photography</li>
<li>Posted consistently and learned how the platform’s algorithm rewarded engagement</li>
<li>Studied which posts people stopped for, shared and followed the page because of</li>
<li>Grew the audience organically, without paid advertising</li>
</ul>
<h2>The result</h2>
<p>The page grew to over <strong>3.2 million followers</strong>. The Internet Archive captured the profile, displayed as “Travel Scenes”, on 26 July 2017 with <strong>3.21M followers, 60.3K tweets and 13.7K following</strong>. You can <a href="https://web.archive.org/web/20170726141138/twitter.com/theworldstories" target="_blank" rel="noopener">view the archived profile on the Wayback Machine</a>.</p>
<p>In 2016 it was the most-followed travel page in its category. The account was suspended in Twitter’s 2018 purge, so the archive is the record that remains.</p>
<h2>What it taught me, and what it means for brands</h2>
<ul>
<li><strong>Audience before selling.</strong> People follow a page for what it gives them. Brands that lead with value earn the right to sell.</li>
<li><strong>Consistency compounds.</strong> Growth came from showing up every day with the same clear theme.</li>
<li><strong>Know what resonates.</strong> Watching what people share is the fastest way to learn what they want.</li>
</ul>
<p>These lessons shape how I plan <a href="@svc-social-media">social media marketing</a> and <a href="@svc-content">content strategy</a> for brands today.</p>
''',
},
{
 'id': 'cs-unicorn-bakes', 'slug': 'case-studies/unicorn-bakes', 'crumb': 'Unicorn Bakes',
 'industry': 'Customised cakes &amp; pastries',
 'summary': 'Four years running everything online for a cake shop in Payyanur: Meta Ads, content strategy and the content calendar, product shoots, and collaborations with local influencers.',
 'result': 'Helped make Unicorn Bakes one of the leading customised cake shops in its town. Sales figures stay with the business.',
 'name': 'Unicorn Bakes', 'years': '2020 – 2024', 'where': 'Payyanur, Kannur, Kerala', 'role': 'Digital marketing and social media lead',
 'channels': 'Meta Ads, Instagram, Facebook, influencers', 'logo': 'unicorn-bakes',
 'seo_title': 'Case Study: Unicorn Bakes, Payyanur | Abhishek Prakash',
 'desc': 'How Abhishek Prakash ran Meta Ads, social media and influencer marketing for Unicorn Bakes, a customised cake shop in Payyanur, Kerala, from 2020 to 2024.',
 'excerpt': 'Meta Ads, content and influencer marketing for a customised cake and pastry shop in Payyanur.',
 'h1': 'Unicorn Bakes: <span class="ghost">growing a Payyanur cake shop online.</span>',
 'lead': 'From 2020 to 2024 I handled the complete digital marketing and social media growth for Unicorn Bakes, a customised cake and pastry business in Payyanur, Kannur.',
 'body': '''
<h2>The context</h2>
<p>Unicorn Bakes is a customised cake and pastry business in Payyanur, in Kannur district. Customised cakes are a visual, local and occasion-driven product, so most customers discover a shop on Instagram and order over a message or a call.</p>
<h2>My role</h2>
<p>I was responsible for the brand’s complete digital marketing: Meta advertising, social media content strategy and influencer marketing. The baking, the product and the customer service were the business owners’ work.</p>
<h2>What I did</h2>
<ul>
<li>Planned and executed Meta advertising campaigns on Facebook and Instagram</li>
<li>Managed the complete social media content strategy</li>
<li>Developed creative concepts and advertising campaigns</li>
<li>Planned content calendars and coordinated shoots</li>
<li>Identified, onboarded and collaborated with influencers</li>
<li>Managed the brand’s overall online presence</li>
<li>Drove customer acquisition and sales through paid advertising</li>
</ul>
<h2>The outcome</h2>
<p>Over four years the marketing helped establish Unicorn Bakes as one of the leading customised cake shops in its town, and contributed significantly to business growth and increased sales.</p>
<p><strong>A note on numbers:</strong> sales figures belong to the business and are not published here, so the outcome is described in words rather than with a statistic.</p>
<h2>What other local businesses can take from it</h2>
<ul>
<li>For local, visual products, Instagram content and Meta Ads work best together.</li>
<li>Local influencers put a small brand in front of the right people quickly.</li>
<li>A steady content calendar keeps the brand in mind between occasions.</li>
</ul>
<p>Running a business in Kannur or elsewhere in Kerala? See <a href="@kannur">digital marketing in Kannur</a> or <a href="@kerala">my work across Kerala</a>.</p>
''',
},
{
 'id': 'cs-zee-real-estate', 'slug': 'case-studies/zee-real-estate', 'crumb': 'Zee Real Estate & Modus D3',
 'industry': 'Real estate · design agency',
 'summary': 'Set the marketing direction for a Dubai real estate company and its in-house design agency, Modus D3: strategy for several brands, real estate campaigns, video scripts, content calendars and a team of video editors.',
 'result': 'Several brands run by one creative team. A short, team-based role, so no campaign figures are published.',
 'name': 'Zee Real Estate & Modus D3', 'years': 'Aug – Oct 2026', 'where': 'Dubai, UAE', 'role': 'Head of Marketing',
 'channels': 'Content, video, Meta Ads, real estate campaigns', 'logo': 'zee-real-estate',
 'seo_title': 'Case Study: Zee Real Estate & Modus D3, Dubai',
 'desc': 'Abhishek Prakash’s work as Head of Marketing at Zee Real Estate and its in-house design agency Modus D3 in Dubai: content, video and real estate campaigns.',
 'excerpt': 'Head of Marketing for a Dubai real estate company and its in-house design agency.',
 'h1': 'Zee Real Estate &amp; Modus D3: <span class="ghost">leading marketing for multiple brands.</span>',
 'lead': 'From August to October 2026 I was Head of Marketing at Zee Real Estate in Dubai and its in-house design agency, Modus D3, managing marketing and content across several businesses.',
 'body': '''
<h2>The context</h2>
<p>Zee Real Estate is a Dubai real estate company. Modus D3 (Modus D3 Advertising Agency L.L.C) is its in-house design agency for advertising, branding, videography and digital publication. Together they needed marketing that could run across several brands at once.</p>
<h2>My role</h2>
<p>As Head of Marketing I set the content and marketing direction and led the creative work. Production was a <strong>team effort</strong>: the Modus D3 team and video editors produced the work, and I planned, scripted, coordinated and oversaw it.</p>
<h2>What I did</h2>
<ul>
<li>Managed digital marketing for multiple businesses</li>
<li>Developed content strategies for different industries</li>
<li>Wrote video scripts and developed creative concepts</li>
<li>Planned social media content calendars</li>
<li>Managed and coordinated video editors and oversaw content production</li>
<li>Built strategies for brand awareness, engagement and lead generation</li>
<li>Ran real estate marketing and property promotion campaigns</li>
</ul>
<h2>The outcome</h2>
<p>The role was about running marketing at scale: several brands, one creative team and a steady flow of content and campaigns. It built my experience in managing multiple brands at once, leading creative teams and executing strategy across different industries.</p>
<p><strong>A note on numbers:</strong> this was a short, team-based role, and no campaign figures are published here. Results belong to the companies and the team as a whole.</p>
<h2>What it means for your brand</h2>
<ul>
<li>I can direct a creative team as well as run campaigns myself.</li>
<li>I understand Dubai real estate marketing and property launches.</li>
<li>I can keep content consistent across several brands or projects.</li>
</ul>
<p>See how this feeds into my <a href="@svc-content">content strategy</a> and <a href="@svc-lead-generation">lead generation</a> work.</p>
''',
},
]

# ---------------------------------------------------------------- Kannur service pages (SEO phase 2, 19 Nov 2026)
# Flat URLs (/seo-expert-kannur ...). Rendered with the service template, with Kannur crumbs, areas and a local section.
# Rules: no invented results; SEO and Google Ads pages make no ranking promises and claim no SEO/Google Ads case figures.
KANNUR_PAGES = [
{
 'id': 'kn-seo', 'slug': 'seo-expert-kannur', 'crumb': 'SEO in Kannur', 'kannur': True,
 'name': 'SEO in Kannur',
 'seo_title': 'SEO Expert in Kannur | Local SEO by Abhishek Prakash',
 'desc': 'SEO and local SEO for Kannur businesses: technical fixes, on-page SEO, Google Business Profile, keyword research and clear monthly reports. No fake promises.',
 'pill': 'Kannur · SEO &amp; local SEO',
 'h1': 'SEO expert in Kannur <span class="ghost">for businesses that want to be found.</span>',
 'lead': 'When someone in Kannur searches for what you sell, your business should show up on Google and Google Maps. I handle the technical work, the content and your Google Business Profile, and I report in plain language on what changed.',
 'local_h': 'Why local SEO matters <span class="ghost">in Kannur.</span>',
 'local': ['Most local searches in Kannur end on Google Maps or the first few results: “cake shop near me”, “plots for sale in Payyanur”, “salon in Kannur”. Competition is still light in many categories, so a business that fixes the basics and keeps going can stand out.',
           'I built this website’s SEO myself: clean URLs, structured data, a sitemap, location pages and articles. I bring the same method to your site, sized to your budget. SEO takes months, not weeks, and nobody can honestly guarantee a ranking, so I report on real measures: impressions, clicks, calls and enquiries.'],
 'incl_h': 'What SEO includes <span class="ghost">for a Kannur business.</span>',
 'incl_p': 'Technical, on-page, off-page and local SEO, handled by one person.',
 'incl': [
   ('code', 'Technical SEO', 'Speed, mobile, indexing, sitemaps, redirects and structured data checked and fixed.'),
   ('search', 'Keyword research', 'The words Kannur customers actually type, mapped to the right pages.'),
   ('pen', 'On-page SEO', 'Titles, headings, page copy and internal links written for people first, then search.'),
   ('pin', 'Local SEO', 'Google Business Profile set-up and upkeep, categories, photos, posts and review requests.'),
   ('globe', 'Off-page SEO', 'Genuine listings and links from local partners and directories. No bought links.'),
   ('chart', 'Search Console reporting', 'Monthly reports on impressions, clicks, top searches and enquiries.'),
 ],
 'for': ['Kannur shops, clinics, salons, schools and service businesses with a website or Google profile', 'Property and land sellers in Payyanur and around Kannur', 'Businesses already running ads that want free traffic too'],
 'steps': [('Audit', 'I check your website, Google profile and the searches that matter, and list what to fix first.'),
           ('Fix and build', 'Technical fixes, page improvements and your Google Business Profile, then new content.'),
           ('Grow and report', 'Steady monthly work and a clear report on what moved and what comes next.')],
 'proof': ['cs-unicorn-bakes', 'cs-theworldstories'],
 'roas': False,
 'related': ['kn-meta-ads', 'kn-social', 'kn-google-ads'],
 'faq': [
   ('How long does SEO take for a Kannur business?', 'Usually several months before you see steady results, depending on your website, your category and the competition. Technical fixes and a good Google Business Profile can help sooner.'),
   ('Can you guarantee first page rankings?', 'No, and you should be careful with anyone who does. I can promise the work, clear reporting and honest advice on what is realistic.'),
   ('Do I need a website for local SEO?', 'A Google Business Profile alone can bring calls and visits. A website helps you rank for more searches and gives people a reason to trust you, so I recommend both when the budget allows.'),
   ('Do you build links?', 'Only genuine ones: local directories, partners, suppliers and press. I don’t buy links or use link networks, because they put your site at risk.'),
   ('How much does SEO cost?', 'It depends on the size of your site and how competitive your category is. After a first conversation I recommend a starting scope and explain what it can realistically achieve.'),
 ],
},
{
 'id': 'kn-social', 'slug': 'social-media-marketing-kannur', 'crumb': 'Social Media Marketing in Kannur', 'kannur': True,
 'name': 'Social Media Marketing in Kannur',
 'seo_title': 'Social Media Marketing in Kannur | Abhishek Prakash',
 'desc': 'Social media marketing in Kannur: Instagram and Facebook strategy, content calendars, Reels scripts and page management, from the marketer behind 3.2M+ followers.',
 'pill': 'Kannur · Social media marketing',
 'h1': 'Social media marketing <span class="ghost">for Kannur businesses.</span>',
 'lead': 'Your customers in Kannur are on Instagram and Facebook every day. I plan what you post, write the Reels scripts and captions, and manage your pages so they bring followers who turn into enquiries.',
 'local_h': 'What works on social media <span class="ghost">in Kannur.</span>',
 'local': ['Kannur audiences respond to real faces, real products and local moments: festival seasons, weddings, Onam and Vishu, and the families who follow from the Gulf. I plan content around those moments rather than generic templates.',
           'I learned social media by building @TheWorldStories from scratch to 3.21M followers on Twitter, and then grew Unicorn Bakes in Payyanur on Instagram and Facebook from 2020 to 2024. The same habits apply to any local brand: consistency, a clear voice and content people want to share.'],
 'incl_h': 'Social media marketing, <span class="ghost">planned and managed.</span>',
 'incl_p': 'From strategy to posting, with paid boosts when they make sense.',
 'incl': [
   ('target', 'Strategy and pillars', 'Who you are talking to, what you stand for and the themes you post around.'),
   ('cal', 'Content calendar', 'A monthly plan of posts, Reels and Stories agreed in advance.'),
   ('video', 'Reels scripts and concepts', 'Short-form video ideas and scripts your team or a local videographer can shoot.'),
   ('pen', 'Captions and design direction', 'Captions, hashtags and visual direction that keep your brand consistent.'),
   ('chat', 'Page management', 'Posting, comments and messages handled so enquiries are not missed.'),
   ('chart', 'Monthly reporting', 'Reach, followers, engagement and the enquiries social media brought in.'),
 ],
 'for': ['Bakeries, restaurants, boutiques and salons in Kannur', 'Local brands that post irregularly and want a plan', 'Businesses selling to Kerala and to families in the Gulf'],
 'steps': [('Strategy', 'We agree on your audience, voice and the content pillars to post around.'),
           ('Create', 'I plan the calendar and write the scripts and captions; your team or a videographer shoots.'),
           ('Post and improve', 'Content goes out on schedule, and I report on what worked each month.')],
 'proof': ['cs-theworldstories', 'cs-unicorn-bakes'],
 'roas': False,
 'related': ['kn-meta-ads', 'kn-seo', 'kn-google-ads'],
 'faq': [
   ('Which platforms do you manage?', 'Mainly Instagram and Facebook, where most Kannur customers are. I can advise on YouTube Shorts and WhatsApp channels where they fit.'),
   ('Do you shoot the videos?', 'I develop the concepts and write the scripts. Filming is done by your team or a local videographer I brief, which keeps costs sensible for a Kannur business.'),
   ('How often should a local business post?', 'Consistency matters more than volume. Most local businesses do well with a few strong posts and Reels a week, planned a month ahead.'),
   ('Will social media bring sales or just likes?', 'Organic content builds trust; targeted ads bring enquiries faster. I usually combine the two, with <a class="v link" href="@kn-meta-ads">Meta Ads</a> to reach people nearby who are ready to buy.'),
   ('How do we work together if you are in Dubai?', 'Over WhatsApp, calls and shared folders for content. You approve the calendar in advance and get regular reports.'),
 ],
},
{
 'id': 'kn-meta-ads', 'slug': 'meta-ads-expert-kannur', 'crumb': 'Meta Ads in Kannur', 'kannur': True,
 'name': 'Meta Ads in Kannur',
 'seo_title': 'Meta Ads Expert in Kannur | Facebook & Instagram Ads',
 'desc': 'Meta Ads for Kannur businesses: Facebook and Instagram ads for leads, sales and WhatsApp enquiries. An average 10–15X ROAS across the brands I manage.',
 'pill': 'Kannur · Meta Ads',
 'h1': 'Meta Ads expert in Kannur <span class="ghost">for Facebook and Instagram.</span>',
 'lead': 'Meta Ads are where most of my results come from. For Kannur businesses I run Facebook and Instagram campaigns that bring local enquiries, WhatsApp messages and sales, and I optimise them every week.',
 'local_h': 'Meta Ads for Kannur, <span class="ghost">and for the Gulf.</span>',
 'local': ['A Kannur campaign can target people within a few kilometres of your shop, across the district, or Malayalis in the UAE and other Gulf countries, all from one account. For property, weddings and gifting, that Gulf audience is often where the buying decision is made.',
           'Click-to-WhatsApp ads suit Kannur businesses well because customers already prefer to message. I set up the campaigns, the ad concepts and the tracking, so you can see which ads bring real enquiries.'],
 'incl_h': 'Meta Ads management <span class="ghost">for Kannur businesses.</span>',
 'incl_p': 'Facebook ads and Instagram ads run as one system from Meta Ads Manager.',
 'incl': [
   ('search', 'Account review', 'A look at past campaigns, tracking and creatives before anything new is launched.'),
   ('pin', 'Local and Gulf targeting', 'Audiences around your shop, across Kannur district, or Kerala families in the Gulf.'),
   ('pen', 'Ad concepts and scripts', 'Creative concepts and video scripts written for Reels, Stories and Feed.'),
   ('chat', 'Click-to-WhatsApp and lead forms', 'Campaigns that send enquiries straight to your WhatsApp or a simple form.'),
   ('sliders', 'Weekly optimisation', 'Creatives, audiences and budgets adjusted based on results.'),
   ('chart', 'ROAS and lead reporting', 'Reports on return on ad spend, cost per lead and what to do next.'),
 ],
 'for': ['Kannur shops and brands selling online or through WhatsApp', 'Property, land and service businesses that need enquiries', 'Businesses that want to reach Kerala families in the Gulf'],
 'steps': [('Review', 'I review your account, offer and audience, and agree on one clear goal.'),
           ('Create and launch', 'I write the concepts and scripts and launch campaigns with several creatives.'),
           ('Scale what works', 'Winning ads and audiences get more budget, and the rest are cut.')],
 'proof': ['cs-unicorn-bakes', 'cs-zee-real-estate'],
 'roas': True,
 'related': ['kn-social', 'kn-seo', 'kn-google-ads'],
 'faq': [
   ('What budget do Meta Ads need in Kannur?', 'It depends on your offer and goal. Local campaigns can start small; after a first conversation I recommend a starting budget and explain what it can realistically achieve.'),
   ('What ROAS can I expect?', 'Across the brands I manage, Meta Ads average a 10–15X return on ad spend. That is an average, not a promise; your result depends on your product, offer, budget and market.'),
   ('Can ads reach Kerala families in the UAE?', 'Yes. One campaign can target Kannur and Malayali audiences in the UAE and other Gulf countries, which helps property, wedding and gifting businesses.'),
   ('Do you make the ad creatives?', 'I develop the creative concepts and write the video scripts. Filming and editing are done by your team, a videographer or editors I coordinate.'),
   ('Can you take over an existing ad account?', 'Yes. I start with a review of what has run so far, keep what works and fix tracking or structure problems before scaling.'),
 ],
},
{
 'id': 'kn-google-ads', 'slug': 'google-ads-expert-kannur', 'crumb': 'Google Ads in Kannur', 'kannur': True,
 'name': 'Google Ads in Kannur',
 'seo_title': 'Google Ads Expert in Kannur | PPC by Abhishek Prakash',
 'desc': 'Google Ads for Kannur businesses: search, call and Maps ads for customers who are ready to buy, with conversion tracking and honest reporting.',
 'pill': 'Kannur · Google Ads (PPC)',
 'h1': 'Google Ads in Kannur <span class="ghost">for customers ready to buy.</span>',
 'lead': 'Google Ads put your business in front of people at the moment they search for it. I run Google Ads where search intent makes sense for the business, often alongside Meta Ads, and I track calls and enquiries so every rupee is accounted for.',
 'local_h': 'When Google Ads make sense <span class="ghost">in Kannur.</span>',
 'local': ['Google Ads work best when people already search for what you sell: a clinic, a driving school, a plot in Payyanur, a cake for tomorrow. If few people search for your product yet, Meta Ads usually reach them better, and I will tell you so.',
           'Most of my experience is in Meta Ads, and I use Google Ads as the second channel that catches people who are ready to act. Call ads, location extensions and a well-run Google Business Profile help a Kannur business show up on Maps as well as in search.'],
 'incl_h': 'Google Ads management, <span class="ghost">kept simple.</span>',
 'incl_p': 'Search campaigns built around enquiries, not clicks.',
 'incl': [
   ('search', 'Keyword and intent research', 'The searches Kannur customers use when they are ready to buy, and the ones to exclude.'),
   ('megaphone', 'Search and call campaigns', 'Ads that bring calls, WhatsApp messages and form enquiries.'),
   ('pin', 'Location targeting', 'Ads shown around your business, across Kannur district or wider Kerala.'),
   ('chart', 'Conversion tracking', 'Calls, forms and WhatsApp clicks tracked so results can be trusted.'),
   ('sliders', 'Ongoing optimisation', 'Bids, keywords and ads adjusted as the data comes in.'),
   ('cal', 'Clear reporting', 'Reports in enquiries and cost per enquiry, not just clicks.'),
 ],
 'for': ['Clinics, schools, repair and home services in Kannur', 'Property and land sellers with people searching for them', 'Businesses already on Meta Ads that want to catch search demand'],
 'steps': [('Check the demand', 'I look at whether people search for what you sell before any budget is spent.'),
           ('Build and track', 'Campaigns, ads and conversion tracking set up for one clear goal.'),
           ('Optimise and report', 'Budget moves to what brings enquiries, and you get a clear report.')],
 'proof': ['cs-unicorn-bakes'],
 'roas': False,
 'related': ['kn-meta-ads', 'kn-seo', 'kn-social'],
 'faq': [
   ('Google Ads or Meta Ads: which is better for my Kannur business?', 'If people already search for what you sell, Google Ads catch them at the right moment. If they don’t search yet, Meta Ads create demand. Many businesses do best with both, and I will recommend where to start.'),
   ('What budget do Google Ads need?', 'It depends on how many people search for your service and how competitive it is. After a first conversation I recommend a starting budget and explain what it can realistically achieve.'),
   ('Can Google Ads bring phone calls?', 'Yes. Call ads and call extensions let people ring you straight from the search results, and calls can be tracked.'),
   ('Will Google Ads help my SEO?', 'Not directly, but ads show which searches bring enquiries, and that tells us which pages to build for <a class="v link" href="@kn-seo">SEO</a>.'),
   ('Do you guarantee results?', 'No. I promise careful set-up, honest tracking and regular reports, and I will tell you if Google Ads are not the right channel for you.'),
 ],
},
]

# ---------------------------------------------------------------- website design work (12 Dec 2026)
# Websites Abhishek designed and built (confirmed by Hola). Copy describes only what is visible on the live sites:
# no traffic, ranking, lead or revenue figures, and none of the businesses' own stats are repeated as his results.
WEB_PROJECTS = [
{
 'id': 'cs-theglodoc', 'slug': 'case-studies/theglodoc-website', 'crumb': 'THEGLODOC website', 'kind': 'web',
 'name': 'THEGLODOC website', 'years': '2026', 'where': 'Kannur, Kerala', 'role': 'Website design and build',
 'channels': 'Brand partnerships, health education, YouTube and Instagram', 'facts_label': 'Built for',
 'url': 'https://theglodoc.in/', 'domain': 'theglodoc.in', 'shot': 'site-theglodoc',
 'shot_alt': 'Home page of theglodoc.in, the website for Dr. Athmika Prakash',
 'seo_title': 'Website Case Study: THEGLODOC (theglodoc.in)',
 'desc': 'Abhishek Prakash designed and built theglodoc.in for Dr. Athmika Prakash, a doctor and health creator in Kannur: a site for brand collabs and health education.',
 'excerpt': 'A personal website for a Kannur doctor and health creator, built to win brand collaborations and share health education.',
 'h1': 'THEGLODOC: <span class="ghost">a website for a doctor who creates content.</span>',
 'lead': 'I designed and built theglodoc.in for Dr. Athmika Prakash, a doctor and certified consultant medical cosmetologist in Kannur who makes health education videos on Instagram and YouTube.',
 'body': '''
<h2>The context</h2>
<p>THEGLODOC is the health education and brand collaboration work of Dr. Athmika Prakash, a BHMS doctor in Kannur, Kerala. She posts short videos about women’s health, gut health, skin and hair as <strong>@the.glodoc</strong>. Brands that want to work with a creator need to see quickly who she is, what she talks about and how a collaboration works, and her audience needs a place to learn more.</p>
<h2>What the website does</h2>
<ul>
<li><strong>Introduces her clearly:</strong> a home page that says who she is, her qualifications and where she posts, with a clear “Book a Paid Collab” button</li>
<li><strong>Sells collaborations:</strong> a brand partnerships page with the formats she offers, how a collab works and an enquiry section</li>
<li><strong>Media kit:</strong> a downloadable PDF media kit and an online version of it</li>
<li><strong>Health education:</strong> four topic pages (women’s health, gut and everyday health, skin and hair, medical cosmetology) and a videos page with her YouTube Shorts</li>
<li><strong>Trust pages a health site needs:</strong> an editorial policy, a medical disclaimer, a privacy policy and terms of use, and a paid-partnership label on sponsored work</li>
<li><strong>Built to be found:</strong> a page for each topic, an XML sitemap, structured data and a social share card</li>
</ul>
<h2>My role</h2>
<p>I designed and built the website. The health content, the videos and the brand collaborations are Dr. Athmika’s own work.</p>
<h2>What other creators and professionals can take from it</h2>
<ul>
<li>A creator’s website should make the next step obvious for a brand: see the work, read the media kit, send a brief.</li>
<li>In health, trust is the product. Clear qualifications, a disclaimer and an editorial policy belong on the site from day one.</li>
<li>One page per topic gives search engines and people a clear place to land.</li>
</ul>
<p>See the live site at <a href="https://theglodoc.in/" target="_blank" rel="noopener">theglodoc.in</a>. Need a website that brings in enquiries? <a href="@contact">Tell me about your project</a>.</p>
''',
},
{
 'id': 'cs-brandvo-website', 'slug': 'case-studies/brandvo-digital-website', 'crumb': 'Brandvo Digital website', 'kind': 'web',
 'name': 'Brandvo Digital Co. website', 'years': '2026', 'where': 'Payyanur, Kannur, Kerala', 'role': 'Website design and build',
 'channels': 'Agency services, local SEO pages, lead enquiries', 'facts_label': 'Built for',
 'url': 'https://brandvodigital.com/', 'domain': 'brandvodigital.com', 'shot': 'site-brandvo-digital',
 'shot_alt': 'Home page of brandvodigital.com, the website for Brandvo Digital Co.',
 'seo_title': 'Website Case Study: Brandvo Digital Co. (Payyanur)',
 'desc': 'Abhishek Prakash designed and built brandvodigital.com for Brandvo Digital Co., a Payyanur agency: service, industry and Kerala location pages built for enquiries.',
 'excerpt': 'An agency website for a Payyanur digital marketing company, with service, industry and Kerala location pages built to bring in enquiries.',
 'h1': 'Brandvo Digital Co.: <span class="ghost">an agency website built for local search.</span>',
 'lead': 'I designed and built brandvodigital.com for Brandvo Digital Co., a digital marketing and creative agency based in Payyanur, Kerala.',
 'body': '''
<h2>The context</h2>
<p>Brandvo Digital Co. is a digital marketing and creative agency in Payyanur, Kannur, working with businesses across Kerala. An agency is judged by its own website first, so the site had to look premium, explain the services clearly and turn visitors into strategy calls.</p>
<h2>What the website does</h2>
<ul>
<li><strong>A clear home page:</strong> what the agency does, the team behind it, a five-step process, client testimonials and a contact form that asks which service the visitor needs</li>
<li><strong>Service pages:</strong> separate pages for social media marketing, Meta Ads, performance marketing, lead generation, SEO, local SEO, website design and branding</li>
<li><strong>Industry pages:</strong> real estate, healthcare, beauty and salons, and food and restaurants</li>
<li><strong>Kerala location pages:</strong> 15 pages for places such as Kannur, Payyanur, Kozhikode, Kochi and Thiruvananthapuram, so local searches find a relevant page</li>
<li><strong>Proof and content:</strong> a Unicorn Bakes case study and a blog</li>
<li><strong>Easy to contact:</strong> phone, email and WhatsApp on every page, plus structured data for the business and an XML sitemap</li>
</ul>
<h2>My role</h2>
<p>I designed and built the website. The agency’s client work, testimonials and figures shown on the site belong to Brandvo Digital Co. and its team.</p>
<h2>What other agencies and local businesses can take from it</h2>
<ul>
<li>Give each service, industry and town its own page. Search engines match a page to a search, not a whole website.</li>
<li>Put the people and the process on the home page. Clients buy from people they can see.</li>
<li>Make contact one tap away on mobile, especially WhatsApp in Kerala.</li>
</ul>
<p>See the live site at <a href="https://brandvodigital.com/" target="_blank" rel="noopener">brandvodigital.com</a>, or read my <a href="@cs-unicorn-bakes">Unicorn Bakes case study</a>. Need a website that brings in enquiries? <a href="@contact">Tell me about your project</a>.</p>
''',
},
{
 'id': 'cs-thudakkam-website', 'slug': 'case-studies/thudakkam-website', 'crumb': 'Thudakkam website', 'kind': 'web',
 'name': 'Thudakkam Matrimony website', 'years': '2026', 'where': 'Kerala', 'role': 'Website design and build',
 'channels': 'Free sign-ups from Malayalis, families and marriage brokers', 'facts_label': 'Built for',
 'url': 'https://thudakkam.in/', 'domain': 'thudakkam.in', 'shot': 'site-thudakkam-2',
 'shot_alt': 'Home page of thudakkam.in, the website for Thudakkam Matrimony',
 'seo_title': 'Website Case Study: Thudakkam Matrimony (thudakkam.in)',
 'desc': 'Abhishek Prakash designed and built thudakkam.in for Thudakkam Matrimony, a Kerala matrimony site with match search, built around privacy and trust.',
 'excerpt': 'A website for a Kerala matrimony platform, with a match search on the first screen, built around privacy, trust and free sign-ups.',
 'h1': 'Thudakkam Matrimony: <span class="ghost">a matrimony website built on trust.</span>',
 'lead': 'I designed and built thudakkam.in, the website for Thudakkam Matrimony, a matrimony platform for Malayalis of every religion and community.',
 'body': '''
<h2>The context</h2>
<p>Thudakkam means “beginning” in Malayalam. It is a matrimony platform for Malayalis of every religion and community, where the team checks every profile and no one can contact you until you both say yes. In Kerala, finding a partner is usually a family affair, and people are careful about who sees their details. The website had to earn that trust in a few seconds and make signing up feel safe and simple.</p>
<h2>What the website does</h2>
<ul>
<li><strong>Feels like Kerala from the first second:</strong> a full-width photo of a couple in traditional Kerala dress by the backwaters, with the promise written over it</li>
<li><strong>Search on the first screen:</strong> pick age, religion and city or town and press “Find matches”, with the three things that matter right below (checked profiles, contact only when both agree, free to register)</li>
<li><strong>Explains how it works:</strong> four simple steps, from creating a profile to a private chat that opens only when an interest is accepted</li>
<li><strong>Privacy and safety:</strong> a section on how the platform protects members, such as adults only, OTP-confirmed accounts and phone numbers and email never shown</li>
<li><strong>Every faith and tradition:</strong> a section that makes clear the platform is for every religion and community, and that each family sets its own preferences</li>
<li><strong>Built for families:</strong> separate paths for a person looking for a partner, for parents and guardians, and for approved marriage brokers</li>
<li><strong>Answers questions early:</strong> an FAQ on who can join, profile checks and cost, plus help, terms and privacy pages</li>
</ul>
<h2>My role</h2>
<p>I designed and built the website. The matrimony service itself and its member community belong to Thudakkam.</p>
<h2>What other businesses can take from it</h2>
<ul>
<li>When people are nervous about signing up, lead with how you protect them, not with features.</li>
<li>Let visitors try the product straight away. A search on the first screen turns curiosity into a sign-up.</li>
<li>Give each kind of visitor (the person, their parents, a broker) their own clear next step.</li>
</ul>
<p>See the live site at <a href="https://thudakkam.in/" target="_blank" rel="noopener">thudakkam.in</a>. Need a website that brings in sign-ups or enquiries? <a href="@contact">Tell me about your project</a>.</p>
''',
},
]
