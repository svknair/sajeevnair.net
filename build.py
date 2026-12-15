# -*- coding: utf-8 -*-
NAV=[("index.html","Home"),("about.html","About"),("research.html","Research"),("teaching.html","Teaching"),("service.html","Service"),("presentations.html","Presentations"),("honors-awards.html","Honors &amp; Awards")]
DESC="Sajeev Nair is an Assistant Professor of Marketing at the University of Kansas School of Business. His research studies AI in marketing, online reviews, new product management, and digital marketing."

def page(fname,title,body,desc=DESC):
    nav="\n".join(f'      <a href="{h}"{" aria-current=\"page\"" if h==fname else ""}>{t}</a>' for h,t in NAV)
    full = "Sajeev Nair | Marketing Professor | University of Kansas" if fname=="index.html" else f"{title} | Sajeev Nair"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://www.sajeevnair.net/{'' if fname=='index.html' else fname}">
<link rel="canonical" href="https://www.sajeevnair.net/{'' if fname=='index.html' else fname}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400&amp;family=Public+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<div class="shell">
  <header class="side">
    <a class="brand" href="index.html">Sajeev Nair</a>
    <p class="role">Assistant Professor of Marketing<br>University of Kansas School of Business</p>
    <nav class="nav" aria-label="Main">
{nav}
    </nav>
    <div class="side-foot">
      <a href="mailto:sajeev.nair@ku.edu">sajeev.nair@ku.edu</a><br>
      <a href="assets/Sajeev_Nair_CV.pdf">Download CV (PDF)</a><br>
      <a href="https://linkedin.com/in/vksajeev">LinkedIn</a>
    </div>
  </header>
  <main id="content">
{body}
    <p class="foot">Last updated December 2026</p>
  </main>
</div>
</body>
</html>
'''

def paper(cite,authors,status,summary=None,award=None):
    tags=f'<span class="tag">{status}</span>' if status else ""
    if award: tags+=f'<span class="tag award">{award}</span>'
    s=f'<p class="summary">{summary}</p>' if summary else ""
    return f'<article class="paper"><h3>{cite}</h3><p class="authors">{authors}</p><p class="cite">{tags}</p>{s}</article>'

# ---------- HOME ----------
home='''
    <div class="hero">
      <div>
        <h1>Sajeev Nair</h1>
        <p class="lede">I am an assistant professor of marketing at the University of Kansas School of Business. I study how firms&#8217; marketing decisions shape consumer choices, sales, and firm value, and what happens when consumers rely on artificial intelligence to process marketplace information for them.</p>
        <p>I am an empirical researcher who works with large field datasets. My work combines econometrics and causal inference with text and image analysis, machine learning, and large language models to produce insights practitioners can use. Before my doctoral studies, I spent nearly a decade in industry in sales and marketing roles.</p>
        <p><a class="btn" href="research.html">Read my research</a></p>
        <ul class="links">
          <li><a href="mailto:sajeev.nair@ku.edu">sajeev.nair@ku.edu</a></li>
          <li><a href="assets/Sajeev_Nair_CV.pdf">CV (PDF)</a></li>
          <li><a href="https://linkedin.com/in/vksajeev">LinkedIn</a></li>
        </ul>
      </div>
      <div>
        <img class="photo" src="images/sajeev.jpg" alt="Portrait of Sajeev Nair" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
        <div class="photo-fallback" aria-hidden="true">SN</div>
      </div>
    </div>

'''
open("index.html","w",encoding="utf-8").write(page("index.html","Home",home))

# ---------- ABOUT ----------
about='''
    <h1>About</h1>
    <p class="lede">I joined the University of Kansas in 2022 after earning my Ph.D. in Marketing from the Marshall School of Business at the University of Southern California.</p>
    <p>My research looks at AI in marketing, innovation and new product management, and how prices, online ratings, and brand news shape consumer choices. Several of my projects ask whether the information consumers see reflects true product quality, which matters for consumers, platforms, and policymakers.</p>
    <p>My path to academia ran through industry. I worked in sales and marketing for nearly a decade, mostly in consumer goods, and that experience draws me to questions that matter to managers and to large field datasets such as retail scanner data.</p>

    <h2>Research interests</h2>
    <dl class="facts">
      <dt>Substantive</dt><dd>AI in marketing, online reviews, digital marketing, innovation, new product management, marketing strategy</dd>
      <dt>Methods</dt><dd>Natural experiments, causal inference, large language models, text and image analysis, machine learning</dd>
    </dl>

    <h2>Education</h2>
    <div class="yr"><span class="y">2022</span><p class="t"><b>Ph.D. in Marketing</b>, Marshall School of Business, University of Southern California</p></div>
    <div class="yr"><span class="y">2015</span><p class="t"><b>M.S. in Business Administration</b>, Marshall School of Business, University of Southern California</p></div>
    <div class="yr"><span class="y">2005</span><p class="t"><b>Post Graduate Diploma in Management (MBA)</b>, Indian Institute of Management, Lucknow, India</p></div>
    <div class="yr"><span class="y">2002</span><p class="t"><b>B.Tech in Mechanical Engineering</b>, University of Kerala, India</p></div>

    <h2>Academic position</h2>
    <div class="yr"><span class="y">2022–</span><p class="t"><b>Assistant Professor of Marketing</b>, University of Kansas School of Business</p></div>

    <h2>Industry experience</h2>
    <div class="yr"><span class="y">2013–14</span><p class="t"><b>Zonal Business Manager</b>, Bharti Airtel Limited, India</p></div>
    <div class="yr"><span class="y">2005–13</span><p class="t"><b>Various sales and marketing roles</b>, PepsiCo India</p></div>
    <div class="yr"><span class="y">2002–03</span><p class="t"><b>Programmer Analyst</b>, Cognizant Technology Solutions, India</p></div>

    <h2>Professional affiliations</h2>
    <p>American Marketing Association; INFORMS</p>

    <h2>Contact</h2>
    <p>Department of Marketing, School of Business<br>University of Kansas<br>1654 Naismith Drive, Lawrence, KS 66045<br><a href="mailto:sajeev.nair@ku.edu">sajeev.nair@ku.edu</a></p>
'''
open("about.html","w",encoding="utf-8").write(page("about.html","About",about))

# ---------- RESEARCH ----------
R='''
    <h1>Research</h1>
    <p class="lede">My research has three streams: AI in marketing, innovation and new product management, and marketing mix strategies and consumer response. A common thread is whether the information and products consumers encounter are what they appear to be.</p>
    <p>Abstracts and full papers are available on request.</p>

    <h2>Published</h2>
'''
R+=paper("Lockdown Without Loss? A Natural Experiment of Net Payoffs from COVID-19 Lockdowns","Gerard J. Tellis, Ashish Sood, <b>Sajeev Nair</b>, and Nitish Sood (2023), <i>Journal of Public Policy &amp; Marketing</i>, 42(2), 133–151","Published",
 "Using a natural experiment, we show that COVID-19 lockdowns reduced infections but at substantial cost to consumers and the economy. Media coverage: Forbes.com (“Here’s How Much It Cost To Prevent A Single Covid Infection Via Lockdown”) and Phys.org (“COVID-19 lockdowns reduced disease spread, but with costs”).")
R+='''
    <h2>AI in marketing</h2>
'''
R+=paper("When AI Reads AI: How AI-Generated Summaries Hurt the Winners","Andrea Pescher, <b>Sajeev Nair</b>, Francesca Bonetti, and Gerard J. Tellis","Under first-round review, <i>Journal of the Academy of Marketing Science</i>",
 "Review platforms increasingly summarize customer reviews with AI, and consumers increasingly let AI agents shop for them. In a full factorial experiment pairing six AI summarizers with six AI readers on 95 Amazon products, we find that AI readers relying on summaries systematically demote top-rated products in favor of lower-rated ones. Summarizers drop infrequently mentioned content, and readers overweight the negative content that survives.","Best Business Research Award, Rise AI Summit Latin America 2026")
R+=paper("Do LLMs Succumb to Neutrality Bias? Evidence from LLMs Predicting the Future from CEO Letters","<b>Sajeev Nair</b>, Francesca Bonetti, Andrea Pescher, and Gerard J. Tellis","Working paper",
 "We use six LLMs to measure future focus, a core dimension of a firm’s innovation culture, from CEO letters to shareholders, and show that these measures predict long-term firm value. The models avoid the extremes of rating scales and so understate the boldest innovation signals, a bias that contextual information reduces.","Stephen Shugan Award for Best Junior Faculty Paper, 2026")
R+='''
    <h2>Innovation and new product management</h2>
'''
R+=paper("Keep It Simple – Or Not? The Role of Visual Complexity in New Product Success","<b>Sajeev Nair</b>, Majedeh Esmizadeh, Larisa Kovalenko, and Deepa Chandrasekaran","Preparing for submission, <i>Journal of Marketing</i>",
 "Using computer vision, we measure the shape, color, and text complexity of packaging for about a thousand U.S. product launches and link these measures to retail sales. Combining multiple forms of complexity hurts sales, so designers need to balance these dimensions.")
R+=paper("Wider and Faster? An Empirics-First Investigation of New Product Rollouts","<b>Sajeev Nair</b>, Gerard J. Tellis, and S. Siddarth","Preparing for submission, <i>International Journal of Research in Marketing</i>",
 "Linking a large sample of consumer packaged goods launches to store-level sales data, we characterize each rollout by its scope (how many markets and chains it reaches) and its speed. After accounting for managers’ choice of rollout, wider launches are more likely to survive, but faster rollouts are less likely to.")
R+='''
    <h2>Marketing mix strategies and consumer response</h2>
'''
R+=paper("Are Average Yelp Ratings Misleading? How Price and Reviewing Expertise Significantly Moderate Restaurant Ratings","<b>Sajeev Nair</b>, Gerard J. Tellis, Lan Luo, and S. Siddarth","Revising for submission, <i>Journal of the Academy of Marketing Science</i>",
 "Using over two million Yelp reviews and a quasi-experiment based on restaurant price changes, we show that infrequent reviewers rate high-priced restaurants more harshly than experienced reviewers, whose reviews are also more informative. We propose that platforms report ratings separately by reviewer expertise.")
R+=paper("Consumers Support Well-Intentioned Brands More Than High-Ability Brands Following Moral Transgressions","Jessica Li, Jenny G. Olson, Shailendra P. Jain, and <b>Sajeev Nair</b>","Preparing for submission, <i>Journal of Marketing Research</i>",
 "In five experiments, we show that after identical moral transgressions, consumers keep supporting brands seen as well-intentioned more than brands seen as highly capable. A consumer survey and a field study linking social media brand perceptions to NielsenIQ retail sales show the same pattern for real brands.")
R+='''
    <h2>Research in progress</h2>
    <ul>
      <li>Ajmal Basheer, <b>Sajeev Nair</b>, and Ahreum Maeng, “That One’s Better: Meritocratic Beliefs and Brand Quality Perceptions.”</li>
      <li><b>Sajeev Nair</b> and Kissan Joseph, “Optimizing Steal Promotions.”</li>
    </ul>
'''
open("research.html","w",encoding="utf-8").write(page("research.html","Research",R))

# ---------- TEACHING ----------
T='''
    <h1>Teaching</h1>
    <p class="lede">Marketing is a practical, career-oriented discipline. I want students to think analytically, apply concepts creatively to real problems, and present recommendations convincingly.</p>

    <h2>Courses</h2>
    <h3>University of Kansas (undergraduate)</h3>
    <ul>
      <li><b>Digital Marketing and Social Media</b> (MKTG 443), two sections, ongoing</li>
      <li><b>Marketing Analytics</b> (MKTG 470), ongoing</li>
      <li><b>Sales Analytics</b> (MKTG 428), first taught Spring 2023; I developed this new course</li>
    </ul>
    <h3>University of Southern California</h3>
    <ul><li><b>Marketing Fundamentals</b>, the undergraduate marketing core course (instructor, Spring 2020)</li></ul>

    <h2>How I teach</h2>
    <h3>Students learn by doing</h3>
    <p>In Digital Marketing and Social Media, students enter a digital marketing competition to solve a firm’s challenge, or build a digital marketing strategy for a small business in Lawrence, Kansas. They also run a Stukent simulation, building search, display, and shopping ads and managing a budget over several rounds.</p>
    <p>In Marketing Analytics, student teams pick a public real-world dataset, pose questions the data can answer, and use course methods to develop recommendations. In class, I present methods through mini-case studies with data, so students see how analytics informs business decisions.</p>
    <h3>The classroom connects to practice</h3>
    <p>Guest speakers from organizations such as Garmin, AMC Theatres, Kubota, and Greystar show students how concepts are applied, what employers value, and what careers look like. I also draw on my own industry experience.</p>
    <p>Generative AI is changing marketing practice, so students use it. In digital marketing, working sessions use large language models to generate search keywords and write ad copy. In analytics, I encourage students without programming backgrounds to use generative AI to help write code for statistical software.</p>
    <h3>Feedback runs both ways</h3>
    <p>Group projects are completed in three stages so teams can act on my feedback, and students give one another structured feedback on presentations. I ask for mid-semester feedback on my teaching and adjust, for example by adding self-recorded video walkthroughs of advanced methods, small-group activities, short videos, and live polls.</p>

    <h2>Mentoring</h2>
    <p>I have worked closely with doctoral students at Kansas, adapting to each student’s stage: giving an advanced student a dataset to explore and develop research questions from, and working hands-on with a first-year student on data analysis and visualization.</p>

    <h2>Teaching interests</h2>
    <p>Digital marketing, principles of marketing, marketing management, marketing strategy, marketing analytics, and integrated marketing communications, at the undergraduate, MS, and MBA levels, along with new coursework at the intersection of marketing and AI.</p>
'''
open("teaching.html","w",encoding="utf-8").write(page("teaching.html","Teaching",T))

# ---------- SERVICE ----------
S='''
    <h1>Service</h1>
    <p class="lede">I see service as part of building a strong academic community, in my department and in the marketing discipline.</p>

    <h2>University of Kansas</h2>
    <ul>
      <li>Doctoral student recruitment every year since 2022: reviewing applications, shortlisting, and interviewing prospective students</li>
      <li>Faculty search committees in 2023 and 2025 (two hires each)</li>
      <li>Dissertation committee member for Ajmal Basheer</li>
      <li>Second-year comprehensive exam committee member for Majedeh Esmizadeh</li>
    </ul>

    <h2>Service to the discipline</h2>
    <ul>
      <li>Ad hoc reviewer, <i>Journal of International Marketing</i>, 2025–present</li>
      <li>Ad hoc reviewer, <i>Journal of Public Policy &amp; Marketing</i>, 2023–present</li>
      <li>Co-Chief Moderator, ISMS Marketing Science Conference, University of Rochester, 2021</li>
      <li>Chief Moderator, ISMS Marketing Science Conference, Duke University, 2020</li>
    </ul>

    <h2>Community</h2>
    <ul>
      <li><b>Scouting America</b> (2024–present): helping at camps and Eagle Scout courts of honor, and serving on Eagle Scout boards of review</li>
      <li><b>Educate A Kid</b> (2022–present): partnering with this Southern California-based nonprofit, which provides financial aid to underprivileged students in India, and connecting it with contacts in India who screen eligible students. <a href="https://www.educateakid.org">educateakid.org</a></li>
    </ul>
'''
open("service.html","w",encoding="utf-8").write(page("service.html","Service",S))

# ---------- PRESENTATIONS ----------
def pres(year,html,sub=None,award=None):
    a=f'<span class="tag award">{award}</span> ' if award else ""
    s=f'<span class="sub">{sub}</span>' if sub else ""
    return f'<div class="yr"><span class="y">{year}</span><p class="t">{a}{html}{s}</p></div>\n'
P='''
    <h1>Presentations</h1>
    <p class="lede">Conference and consortium presentations. An asterisk (*) marks the presenting author.</p>
    <h2>Conference presentations</h2>
'''
P+=pres("Oct 2026","Andrea Pescher*, <b>Sajeev Nair</b>, Francesca Bonetti, and Gerard J. Tellis, “When AI Reads AI: How AI-Generated Summaries Hurt the Winners.” The Rise AI Summit Latin America, Santiago, Chile.",award="Best Business Research Award")
P+=pres("Jun 2026","<b>Sajeev Nair</b>*, Majedeh Esmizadeh, Deepa Chandrasekaran, and Larisa Kovalenko, “The Role of Visual Complexity in New Product Success.” ISMS Marketing Science Conference, Nova School of Business and Economics, Portugal.")
P+=pres("Mar 2026","<b>Sajeev Nair</b>*, Francesca Bonetti*, Andrea Pescher, and Gerard J. Tellis, “Do LLMs Succumb to Neutrality Bias? Evidence from LLMs Predicting the Future from CEO Letters.” Artificial Intelligence in Management Conference, University of Southern California, Los Angeles.",award="Stephen Shugan Award for Best Junior Faculty Paper")
P+=pres("Mar 2026","<b>Sajeev Nair</b>*, Majedeh Esmizadeh, Deepa Chandrasekaran, and Larisa Kovalenko, “The Role of Visual Complexity in New Product Success.” Artificial Intelligence in Management Conference, University of Southern California, Los Angeles.")
P+=pres("Jun 2025","<b>Sajeev Nair</b>* and Kissan Joseph, “Optimizing Steal Promotions.” Global Retail Brand Management Conference, Southern Methodist University, Dallas.")
P+=pres("Mar 2025","<b>Sajeev Nair</b>*, Francesca Bonetti*, Andrea Pescher, and Gerard J. Tellis, “Do Dimensions of Innovation Drive Market Cap? Using AI to Identify Dimensions of Innovation in Top Management’s Communication.” Artificial Intelligence in Management Conference, University of Southern California, Los Angeles.")
P+=pres("May 2024","<b>Sajeev Nair</b>*, Francesca Bonetti, Andrea Pescher, and Gerard J. Tellis, “Do Dimensions of Innovation Drive Market Cap? Using AI to Identify Dimensions of Innovation in Top Management’s Communication.” AMA Marketing Strategy Conference &amp; Marketing Strategy Meets Wall Street Conference, University of Cologne, Germany.")
P+=pres("Jun 2023","<b>Sajeev Nair</b>* and Kissan Joseph, “Brands on Steal: An Empirical Investigation.” ISMS Marketing Science Conference, University of Miami, Florida.")
P+=pres("2019–21","<b>Sajeev Nair</b>*, Gerard J. Tellis, and S. Siddarth, “Do Online Ratings Accurately Reflect Quality? The Impact of Price and Reviewer Expertise on the Reviewed Quality of Restaurants.”",
 "Theory + Practice Conference, University of Pennsylvania (2021); ISMS Marketing Science Conference, University of Rochester (2021); Artificial Intelligence in Management Conference, USC Marshall (2021); Doctoral Symposium, University of Houston (2021); Marketing Strategy Doctoral Consortium, University of Texas at Austin (2020); ISMS Marketing Science Conference, Duke University (2020)")
P+=pres("2019","<b>Sajeev Nair</b>*, Gerard J. Tellis, and S. Siddarth, “New Product Entry for Long-Term Survival: Waterfall, Sprinkler, or Niche?”",
 "Marketing Strategy Doctoral Consortium, Indiana University; PDMA Doctoral Consortium, University of Illinois at Urbana-Champaign; ISMS Marketing Science Conference, Roma Tre University")
open("presentations.html","w",encoding="utf-8").write(page("presentations.html","Presentations",P))

# ---------- HONORS ----------
H='''
    <h1>Honors &amp; Awards</h1>
    <h2>Honors and awards</h2>
'''
for y,t in [("2026","<b>Stephen Shugan Award for Best Junior Faculty Paper</b>, jointly with Francesca Bonetti ($5,000), Artificial Intelligence in Management Conference, USC"),
 ("2026","<b>Best Business Research Award</b>, The Rise AI Summit Latin America"),
 ("2024","Marketing Strategy Consortium Fellow, University of Cologne, Germany"),
 ("2021","Dissertation Completion Grant, USC Marshall School of Business"),
 ("2021","ISMS Marketing Science Doctoral Consortium Fellow, University of Rochester"),
 ("2020","Marketing Strategy Doctoral Consortium Fellow, University of Texas at Austin"),
 ("2020","ISMS Marketing Science Doctoral Consortium Fellow, Duke University"),
 ("2019","PDMA Doctoral Consortium Fellow, University of Illinois at Urbana-Champaign"),
 ("2019","Marketing Strategy Doctoral Consortium Fellow, Indiana University, Bloomington"),
 ("2015","Inducted into Beta Gamma Sigma, the honor society for business schools")]:
    H+=f'<div class="yr"><span class="y">{y}</span><p class="t">{t}</p></div>\n'
H+='''
    <h2>Grants</h2>
    <h3>External</h3>
'''
H+='<div class="yr"><span class="y">2025</span><p class="t">$5,500, Institute of Outlier Research in Business, University of Southern California. “Do LLMs Succumb to Neutrality Bias? Evidence from LLMs Predicting the Future from CEO Letters.” With Francesca Bonetti, Andrea Pescher, and Gerard J. Tellis.</p></div>\n<h3>Internal (University of Kansas General Research Fund)</h3>\n'
H+='<div class="yr"><span class="y">2026–27</span><p class="t">$2,420. “Do LLMs Succumb to Neutrality Bias? Evidence from LLMs Predicting the Future from CEO Letters.” Principal investigator, with Francesca Bonetti, Andrea Pescher, and Gerard J. Tellis.</p></div>\n'
H+='<div class="yr"><span class="y">2025–26</span><p class="t">$6,596. “The Impact of Consumers’ Political Ideology on Their Variety-Seeking Behavior.” Principal investigator with Ahreum Maeng; Ajmal Basheer, co-investigator.</p></div>\n'
H+='<div class="yr"><span class="y">2024–25</span><p class="t">$4,963. “Established Conservatives and Novice Liberals: Political Ideology and Brand Consumption.” Principal investigator with Ahreum Maeng; Ajmal Basheer, co-investigator.</p></div>\n'
open("honors-awards.html","w",encoding="utf-8").write(page("honors-awards.html","Honors & Awards",H))
print("built")
