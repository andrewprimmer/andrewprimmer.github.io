"""Build the ACCT 445 capstone pages.  Run:  python build.py
The practice tool on tax-clinic.html is taken from ../tax-clinic/index.html at build time and runs the same clinic.js,
so edit the tool there and rebuild here."""
import os, re, json, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.dirname(H); sys.path.insert(0, H)
from cases import CASES
from weeks import WEEKS
from exam import AREAS, Q
from build_decks import DECKS, DAYS, slug, build as build_deck

SUB = [('index.html', 'Course'), ('tax-clinic.html', 'Tax clinic'), ('research.html', 'Research'), ('cases.html', 'Cases'), ('portfolio.html', 'Portfolio'), ('exam.html', 'Senior exam'), ('rubrics.html', 'Rubrics'), ('syllabus.html', 'Syllabus')]

def page(fn, title, h1, lede, body, desc, wide=False, head='', scripts='', sub=None):
    nav = ''.join(f'<a href="{f}"{" aria-current=page" if f == (sub or fn) else ""}>{t}</a>' for f, t in SUB)
    s = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} &middot; Andrew Primmer</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="../../assets/style.css">
<link rel="stylesheet" href="capstone.css">
{head}</head>
<body id="top">

<header class="site-header">
  <div class="site-header-inner">
    <a href="../../index.html" class="site-wordmark">
      Andrew Primmer
      <span class="site-wordmark-sub">Accounting Historian</span>
    </a>
    <nav class="site-nav" aria-label="Main">
      <a href="../../index.html">Home</a>
      <a href="../../research.html">Research</a>
      <a href="../../publications.html">Publications</a>
      <a href="../../cv.html">CV</a>
      <a href="../../sources/">Primary Sources</a>
      <a href="../../teaching/" aria-current="page">Teaching</a>
      <a href="../../teaching/acca/">ACCA</a>
      <a href="../../teaching/accounting-information-systems/railway/">Rails &amp; Ledgers</a>
      <a href="../../contact.html">Contact</a>
    </nav>
  </div>
</header>

<main class="site-main">
  <div class="site-narrow">
    <header class="page-header">
      <div class="page-eyebrow"><a href="../">Teaching</a> &middot; <a href="index.html">ACCT 445</a></div>
      <h1 class="page-title">{h1}</h1>
      <p class="page-lede">{lede}</p>
    </header>
    <nav class="subnav" aria-label="Capstone course">{nav}</nav>
{body}
  </div>
</main>

<footer class="site-footer">
  <div class="site-footer-inner">
    <span>&copy; Andrew Primmer. All rights reserved.</span>
    <span>Aston Business School &middot; Aston University</span>
  </div>
</footer>
<script src="capstone.js"></script>
{scripts}</body>
</html>
'''
    open(os.path.join(O, fn), 'w', encoding='utf8', newline='\n').write(s)

def sec(h, b, id=''): return f'<section class="page-section"{f" id={chr(34)}{id}{chr(34)} style={chr(34)}scroll-margin-top:16px{chr(34)}" if id else ""}><h2 class="section-heading">{h}</h2>{b}</section>\n'
def deck_list(ds):
    return '<ol class="lesson-index">' + ''.join(f'<li><a href="class-slides/{slug(d["w"], d["c"])}"><span class="li-num">W{d["w"]}</span><span><span class="li-title">{d["title"]}</span><span class="li-case">{DAYS[d["c"]][0]}. {d["sub"]}</span></span><span class="li-done">Slides</span></a></li>' for d in ds) + '</ol>'
def ol(xs): return '<ol class="steps">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ol>'
def ul(xs): return '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
def table(head, rows, last=False, cls=''):
    h = f'<div class="tablewrap"><table{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}><thead><tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr></thead><tbody>'
    for i, r in enumerate(rows): h += f'<tr{" class=total" if last and i == len(rows) - 1 else ""}>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>'
    return h + '</tbody></table></div>'
PRIV = '<p>What you type is saved only in this browser, on this device. It is not sent anywhere, and your instructor cannot see it. Back it up to a file regularly, and print it or save it as a PDF to submit it on D2L.</p>'

# ------------------------------------------------------------ course home
PARTS = [('Part one · Getting ready', 0, 4), ('Part two · Judgment', 4, 9), ('Part three · Taking a position', 9, 14), ('Part four · Finishing', 14, 15)]
wk = ''
for name, a, b in PARTS:
    wk += f'<h3 class="part-heading">{name}</h3><ol class="lesson-index">'
    for i in range(a, b):
        t, s, _, _, _, due = WEEKS[i]
        wk += f'<li><a href="week-{i+1:02d}.html"><span class="li-num">W{i+1}</span><span><span class="li-title">{t}</span><span class="li-case">{s} <span class="li-read">Due: {"; ".join(due)}.</span></span></span><span class="li-done">Open</span></a></li>'
    wk += '</ol>'
WT = [['<a href="tax-clinic.html">Tax clinic and journal</a>', '250'], ['<a href="research.html">Research project</a>', '200'], ['<a href="cases.html">Case analyses</a>', '200'], ['<a href="portfolio.html">Learning portfolio</a>', '200'], ['<a href="exam.html">Senior exam</a>', '100'], ['Total', '950']]
page('index.html', 'ACCT 445 Accounting Capstone', 'ACCT 445 Accounting Capstone',
 'The senior-year course, in 15 weekly modules. Prepare real tax returns for people who need them, solve cases with no obvious answer, defend a position of your own, and show what your degree has taught you.',
 '<section class="page-section">'
 '<p>This course brings four years of accounting together. There are no new chapters to learn. Instead you use what you know on work that looks like the job: clients, messy facts, professional standards and an audience that expects a clear answer.</p>'
 '<a class="sim-feature" href="tax-clinic.html#practice"><span class="sim-badge">Interactive</span><span class="sim-title">Tax clinic practice returns</span><span class="sim-text">Prepare 2026 federal and Minnesota returns for low-income households before you meet a real client. Six casebook clients each teach one point, and random clients never run out. Every line is checked and every return has a worked solution. The course keeps a practice record for you to submit.</span><span class="sim-go">Start preparing returns &rarr;</span></a>'
 '</section>'
 + sec('What you will do', table(['Component', 'Points'], WT, True))
 + sec('Interactive tools', ul(['<a href="tax-clinic.html#practice">Practice tax returns</a>, with a printable record', '<a href="tax-clinic.html#journal">Clinic journal</a>', '<a href="research.html#proposal">Research proposal</a> and <a href="research.html#bibliography">annotated bibliography</a>', '<a href="cases.html">Case workspaces</a> for five original cases', '<a href="portfolio.html">Portfolio builder</a>, which tracks the program objectives you have covered', f'<a href="exam.html">Senior exam practice</a>, with {len(Q)} questions in {len(AREAS)} areas']) + PRIV)
 + sec('Weekly modules', '<p>Work is due on the Monday after each week. Your instructor will post the dates for your semester, including breaks.</p>' + wk, 'weeks')
 + sec('Class slides', '<p>One slide deck for each class. Use the arrow keys or click to move, N for notes and F for full screen.</p>' + deck_list(DECKS), 'class-slides')
 + '<section class="page-section"><p style="color:var(--muted);font-size:.95rem">The five components follow the ACCT 445 course at Southwest Minnesota State University. The cases, weekly notes and tools were written for this site, and the companies and people in them are fictional. Corrections welcome at <a href="mailto:a.primmer@aston.ac.uk">a.primmer@aston.ac.uk</a>.</p></section>',
 'An accounting capstone course in 15 weekly modules: a VITA tax clinic with interactive practice returns, five original cases, a research project, a learning portfolio and senior exam practice.')

# ------------------------------------------------------------ weeks
for i, (t, s, learn, todo, disc, due) in enumerate(WEEKS, 1):
    prev = f'<a href="week-{i-1:02d}.html">&larr; Week {i-1}</a>' if i > 1 else '<span></span>'
    nxt = f'<a href="week-{i+1:02d}.html">Week {i+1} &rarr;</a>' if i < 15 else '<span></span>'
    page(f'week-{i:02d}.html', f'Week {i}: {t} &middot; ACCT 445', t, f'Week {i}. {s}',
      f'<section class="page-section">{learn}</section>'
      + sec('Class slides', '<p>Use the arrow keys or click to move, N for notes and F for full screen.</p>' + deck_list([d for d in DECKS if d['w'] == i]), 'slides')
      + sec('This week', f'<ul class="check" data-week="{i}">' + ''.join(f'<li><label><input type="checkbox"><span>{x}</span></label></li>' for x in todo) + '</ul>')
      + sec('Discuss', f'<p>{disc}</p><p>Post by Thursday and reply to two classmates by Sunday. If you attend live, we will start here.</p>')
      + f'<div class="due"><p><b>Due Monday</b></p>{ul(due)}</div>'
      + f'<nav class="lecture-nav" aria-label="Weeks">{prev}<a href="index.html#weeks">All weeks</a>{nxt}</nav>',
      f'ACCT 445 Accounting Capstone, week {i}: {t}.', sub='index.html')

# ------------------------------------------------------------ tax clinic (tool shared with ../tax-clinic)
T = open(os.path.join(O, '..', 'tax-clinic', 'index.html'), encoding='utf8').read()
style = re.search(r'<style>.*?</style>', T, re.S)[0]
clients = re.search(r'<div id="cases"></div>', T)[0]
bench = re.search(r'<section class="page-section" id="workbench">(.*?)</section>', T, re.S)[1]
body = (sec('What it is', '<p>Low-income households can have their returns prepared free at sites run under the IRS Volunteer Income Tax Assistance program (VITA). In Marshall the clinic is run by <a href="https://www.unitedcapmn.org/programs/community-family-services/tax-clinics/">United Community Action Partnership</a>. You will work there as a tax preparer.</p><p>This is graded work, not a volunteer extra. If you live too far from Marshall, ask to join a VITA site near you. If no site is possible, propose another service project to your instructor by the end of week 2.</p>'
      + table(['What counts', 'Points'], [['Advanced certification, passed on time', '50'], ['Practice record: six casebook and four random clients', '50'], ['Clinic sessions and journal', '150'], ['Total', '250']], True))
 + sec('Before you meet a client', ol(['Open an account in the IRS <a href="https://apps.irs.gov/app/vita/">Link &amp; Learn Taxes</a> training.', 'Pass the Volunteer Standards of Conduct test, then the intake, interview and quality review test, then the Advanced tax law test. Each needs 80%, with two attempts.', 'Sign the volunteer agreement (Form 13615) and send your certificate to the site coordinator and your instructor.', 'Attend the site training and learn its software.', 'Prepare ten returns in the practice tool below.'])
      + '<p>If you already have experience preparing returns, tell your instructor. You will be a useful resource for everyone else.</p>')
 + sec('At the clinic', ol(['<b>Interview first.</b> Go through the intake sheet with the client. Confirm identity, everyone in the household and what changed this year.', '<b>Settle filing status and dependents</b> before you enter a number.', '<b>Enter each document,</b> then put it back in the client\'s folder.', '<b>Read the result.</b> Does it make sense beside last year\'s return?', '<b>Hand it to a second volunteer</b> for quality review, with the client present.', '<b>Explain the return</b> in plain words before the client signs.'])
      + '<div class="callout">If a return is outside your certification or the site\'s scope, say so and find the coordinator. Knowing when to stop is part of the job.</div>')
 + '</div><div class="site-wide" style="max-width:1100px;margin:0 auto">'
 + sec('Practice returns', '<p>Choose a client, read the intake sheet and documents, pick the filing status and fill in each line in whole dollars. Enter an amount owed as a negative number. Press <em>Check my return</em>, then fix what is marked ✗. All figures are for tax year 2026, so the returns are the kind filed in early 2027.</p>' + clients, 'practice')
 + f'<section class="page-section" id="workbench">{bench}</section>'
 + '</div><div class="site-narrow">'
 + sec('Your practice record', '<p>Complete all six casebook clients. You may use the worked solutions to learn from them. Then complete four random clients <em>without</em> opening the solution first. Your checks are listed here as you make them.</p><div class="doc" data-record></div>', 'record')
 + sec('Your clinic journal', '<p>Write up to a page after each session, while it is fresh. The journal is about how you are developing as an accountant. It is not a summary of the session. It is due in week 15.</p><div class="callout">Never write anything that could identify a client: no names, initials, jobs, addresses, family details or amounts.</div>' + PRIV + '<div class="doc" data-doc="journal"></div>', 'journal'))
page('tax-clinic.html', 'Tax clinic &middot; ACCT 445', 'Tax clinic', 'Prepare real returns for people in your community. Learn on practice clients first, then keep a journal of what the work teaches you. 250 points.', body,
 'The service-learning part of ACCT 445: VITA certification, interactive 2026 federal and Minnesota practice returns, a practice record and a reflective journal.', head=style + '\n', scripts='<script src="../tax-clinic/clinic.js"></script>\n')

# ------------------------------------------------------------ research
TOP = [('Financial reporting', ['Should public companies amortize goodwill?', 'Should US GAAP keep LIFO?', 'Should companies have to break down the expenses in the income statement in more detail?', 'Should companies capitalize more of what they spend on research and development?', 'Is fair value the right way to report crypto assets?']),
 ('Audit and the profession', ['Should states keep requiring 150 credit hours for a CPA license?', 'Should private equity be allowed to invest in CPA firms?', 'How far should auditors rely on evidence analyzed by artificial intelligence?', 'Do critical audit matters tell investors anything useful?', 'Should companies have to change audit firms after a fixed period?']),
 ('Tax', ['Should the IRS offer free direct filing to everyone?', 'Should the earned income credit for workers without children be larger?', 'Should paid tax preparers have to be licensed?', 'Should the government pay for social goals through the tax code or through direct spending?']),
 ('Management, systems and society', ['Should climate-related costs be reported in the financial statements?', 'Should employers be required to publish pay ratios by job level?', 'Should small charities have to be audited?', 'Who is responsible when an automated accounting system makes an error?'])]
page('research.html', 'Research project &middot; ACCT 445', 'Research project', 'Find a question in accounting that someone has to decide. Weigh the alternatives, take a position and defend it. 200 points.',
 sec('The assignment', '<p>Choose an issue with a clear link to accounting practice or theory, where a standard, policy or practice has to be chosen. You do not need to collect new data. You do need to read original sources, evaluate the options critically and reach a definite conclusion.</p>'
   + table(['Stage', 'Due', 'Points'], [['Preliminary topic, as a discussion post', 'Week 1', '&ndash;'], ['Research proposal', 'Week 5', '10'], ['Annotated bibliography, about ten sources', 'Week 8', '40'], ['Recorded presentation, 15 to 20 minutes', 'Week 13', '100'], ['Poster, 3 by 4 feet, for a general audience', 'Week 14', '50'], ['Total', '', '200']], True))
 + sec('Finding a question', '<p>These are starting points. Narrow one, or bring your own.</p>' + ''.join(f'<details class="more"><summary>{a}</summary>{ul(b)}</details>' for a, b in TOP) + '<p>A good question names a choice, has a primary source behind it, and has a serious argument on each side.</p>')
 + sec('Where to look', ul(['<a href="https://asc.fasb.org">FASB Accounting Standards Codification</a>, free to read', '<a href="https://www.fasb.org">FASB</a>, for proposals, comment letters and the basis for conclusions in each new standard', '<a href="https://pcaobus.org">PCAOB</a> and <a href="https://www.aicpa-cima.com">AICPA</a>, for auditing and ethics', '<a href="https://www.sec.gov/edgar">SEC EDGAR</a>, for how companies actually report', '<a href="https://www.irs.gov">IRS</a> and the <a href="https://www.taxpayeradvocate.irs.gov">Taxpayer Advocate Service</a>, for tax', 'Your library\'s databases, for peer-reviewed research']))
 + sec('Research proposal', PRIV + '<div class="doc" data-doc="proposal"></div>', 'proposal')
 + sec('Annotated bibliography', '<p>About ten sources, including at least two primary sources and at least two that disagree with you. Write 100 to 200 words on each.</p><div class="doc" data-doc="bib"></div>', 'bibliography')
 + sec('Presentation and poster', '<p>The presentation is for professional peers. Record 15 to 20 minutes with slides and post it for the class. <a href="week-12.html">Week 12</a> covers structure and rehearsal, and <a href="week-13.html">week 13</a> covers recording.</p><p>The poster makes the same argument to people who know no accounting. <a href="week-14.html">Week 14</a> covers design. Do not use the first person in either one.</p><p>See the <a href="rubrics.html">rubrics</a> before you start.</p>'),
 'The ACCT 445 research project: choosing a question, a proposal, an annotated bibliography, a recorded presentation and a poster, with interactive planners.')

# ------------------------------------------------------------ cases
rows = ''.join(f'<li><a href="case-{c["n"]}.html"><span class="li-num">Case {c["n"]}</span><span><span class="li-title">{c["title"]}</span><span class="li-case">{c["blurb"]} <span class="li-read">{c["area"]}</span></span></span><span class="li-done">Week {c["week"]}</span></a></li>' for c in CASES)
page('cases.html', 'Cases &middot; ACCT 445', 'Cases', 'Five original cases in which the numbers are easy and the judgment is not. 40 points each.',
 sec('The five cases', '<p>The first case has a published answer, so you can see what a good analysis looks like. The other four do not.</p><ol class="lesson-index">' + rows + '</ol>')
 + sec('How to write an analysis', ol(['<b>Issue.</b> Say what must be decided, in one or two sentences.', '<b>Facts.</b> Pick out the ones that affect the answer. Leave the rest.', '<b>Guidance.</b> Cite the paragraphs and say what they require in your own words.', '<b>Alternatives.</b> Set out each reasonable treatment at its strongest.', '<b>Analysis.</b> Apply the guidance to the facts, with calculations, and answer each numbered question.', '<b>Conclusion.</b> Commit to one answer.']) + '<p>Write 2 to 4 pages for professional peers, in a formal style, without the first person. You may discuss a case with classmates. The analysis you submit must be your own, and you should name anyone you worked with.</p>')
 + sec('Finding the guidance', '<p>US GAAP for companies is in the <a href="https://asc.fasb.org">FASB Accounting Standards Codification</a>, which is free to read. A reference such as ASC 606-10-25-1 gives the topic, subtopic, section and paragraph.</p>' + table(['Section', 'What it covers'], [['05', 'Overview and background'], ['15', 'Scope: always check this first'], ['20', 'Glossary'], ['25', 'Recognition'], ['30', 'Initial measurement'], ['35', 'Subsequent measurement'], ['45', 'Presentation'], ['50', 'Disclosure'], ['55', 'Implementation guidance and examples']]) + '<p>Guides from large accounting firms can help you understand a paragraph. Cite the Codification itself for what the rule is.</p>', 'research'),
 'Five original accounting cases for a capstone course, on nonmonetary exchanges, principal and agent, product-line decisions, cloud computing costs and contingencies.')
for c in CASES:
    n = c['n']
    ans = (f'<details class="more"><summary>Show the published answer</summary>{c["answer"]}</details>' if 'answer' in c else '')
    prev = f'<a href="case-{n-1}.html">&larr; Case {n-1}</a>' if n > 1 else '<span></span>'
    nxt = f'<a href="case-{n+1}.html">Case {n+1} &rarr;</a>' if n < 5 else '<span></span>'
    page(f'case-{n}.html', f'Case {n}: {c["title"]} &middot; ACCT 445', c['title'], f'Case {n}. {c["area"]}.',
     sec('The facts', c['facts']) + sec('Questions', ol(c['q'])) + sec('Where to look', ul(c['trail']))
     + sec('Your analysis', ('<p>Write your own answers before you open the published one.</p>' if ans else '') + PRIV + f'<div class="doc" data-doc="case{n}" data-title="Case {n}: {c["title"]}"></div>')
     + (sec('Published answer', '<p>There is more than one good way to write this up. Compare your reasoning, not your wording.</p>' + ans) if ans else '')
     + f'<div class="due"><p><b>Due</b> the Monday after <a href="week-{c["week"]:02d}.html">week {c["week"]}</a>. 40 points, marked on the <a href="rubrics.html#writing">writing rubric</a>.</p></div><nav class="lecture-nav" aria-label="Cases">{prev}<a href="cases.html">All cases</a>{nxt}</nav>',
     f'An original accounting case for ACCT 445: {c["blurb"]}', sub='cases.html')

# ------------------------------------------------------------ portfolio, exam, rubrics, syllabus
GOALS = [['Goal 1. Apply standards and methods', '1.1 Calculate and analyze in (a) financial and management accounting, (b) financial statements, (c) internal controls, (d) taxation and (e) auditing<br>1.2 Support an analysis with professional standards<br>1.3 Research and apply professional standards'], ['Goal 2. Communicate', '2.1 In writing and in speech<br>2.2 In digital forms'], ['Goal 3. Think critically', '3.1 Weigh arguments for and against a course of action<br>3.2 Solve complex accounting problems'], ['Goal 4. Act ethically', '4.1 Apply professional codes of ethics<br>4.2 Recognize ethical issues and respond to them']]
page('portfolio.html', 'Learning portfolio &middot; ACCT 445', 'Learning portfolio', 'Gather your best evidence and argue that you have met the goals of your degree. 200 points.',
 sec('What goes in it', ul(['<b>Artifacts.</b> Papers, workbooks, presentations or projects from any course, and from a job or internship if your employer agrees. You may revise them.', '<b>An explanation of each artifact,</b> up to one page. It says how the artifact shows you met a particular objective. If you use one artifact for two objectives, write two explanations.', '<b>An overall reflection,</b> up to eight pages. It argues that, taken together, your work meets all four goals.']) + '<p>You may use the first person. The audience is the accounting faculty. Remove client names and employer data from anything you include.</p>')
 + sec('The objectives', table(['Program goal', 'Objectives, in short form'], GOALS) + '<p>These summarize the learning objectives of the SMSU accounting program. The full wording is in your course materials on D2L.</p>')
 + sec('Where evidence can come from in this course', table(['Work', 'Objectives it can support'], [['Tax clinic returns and journal', '1.1d, 3.2, 4.1, 4.2'], ['Case 1, The Fuel Swap', '1.1a, 1.2, 1.3, 4.2'], ['Case 2, The Online Farm Market', '1.1b, 1.2, 1.3, 3.1'], ['Case 3, The Trail Mix Decision', '1.1a, 3.2, 4.1, 4.2'], ['Case 4, The Cloud Migration', '1.1a, 1.2, 1.3, 3.1'], ['Case 5, The Broken Hitch', '1.1d, 1.1e, 1.2, 3.2'], ['Research presentation and poster', '1.3, 2.1, 2.2, 3.1']]) + '<p>Nothing here covers internal controls (1.1c) in depth. Look for that in your systems or audit courses.</p>')
 + sec('Portfolio builder', PRIV + '<p>Attach the artifacts themselves on D2L with the printed portfolio.</p><div class="doc" data-doc="portfolio"></div>', 'builder'),
 'Build a learning portfolio for ACCT 445: match artifacts to program objectives, write explanations and an overall reflection, and print it.')
page('exam.html', 'Senior exam practice &middot; ACCT 445', 'Senior exam', f'Every senior sits a major field test that covers the whole degree. Practice here with {len(Q)} original questions in {len(AREAS)} areas. 100 points.',
 sec('How to use the practice exam', ul(['Take the full set in week 1 without studying, to find your weak areas.', 'Use the results table to choose what to review. Each area links to a course on this site.', 'Practice weak areas on their own, then take the full set again in week 12 with the timer on.']) + '<p>These questions were written for this course. They are not from the real exam, and your score here does not predict your score there.</p>')
 + sec('Practice', '<div class="doc" data-exam></div>', 'practice'),
 'Practice for an accounting senior exam: 40 original questions in eight areas, with explanations, an optional timer and a score by area.', scripts='<script src="exam-bank.js"></script>\n')
WR = [['Purpose and audience', 'Meets the assignment and shows a basic sense of who is reading', 'Keeps the reader in mind most of the time', 'Fits its purpose and reader throughout', 'Could go to a professional reader as it is'],
 ['Ideas', 'Main idea is clear and has some support', 'Support is relevant and uses accounting concepts correctly', 'Sources and analysis are woven into one argument', 'Tests the argument against the best objection, with insight from practice'],
 ['Organization', 'Has a beginning, middle and end', 'Each paragraph does one job, in a sensible order', 'Order follows the logic of the issue', 'The structure itself makes the argument easy to follow'],
 ['Style', 'Understandable', 'Clear, with occasional wordiness', 'Precise and professional', 'Precise, economical and confident'],
 ['Conventions', 'Errors do not block the meaning', 'Some errors', 'Few errors', 'Almost none'],
 ['Sources', 'Sources are named', 'Every source is cited', 'Citations are complete and consistent, including Codification paragraphs', 'Also uses the right source for each claim, and prefers primary ones']]
PR = [['Content and support', '10', 'Uses examples, figures or standards, though some sources are not named', 'Support is suitable and its sources are named aloud', 'Support is well chosen for this audience, and its quality is discussed'],
 ['Organization', '15', 'Has an introduction, main points and a conclusion', 'Previews its points, links them and restates the position at the end', 'Each part leads to the next, and the ending returns to the opening question'],
 ['Delivery', '20', 'Can be heard and followed; slides are readable', 'Natural pace and varied voice; slides support the talk', 'Engaging throughout; voice, slides and timing all serve the message'],
 ['Language', '5', 'Suitable for speaking', 'Chosen for this audience, and respectful', 'Exact, vivid and free of jargon where possible']]
page('rubrics.html', 'Rubrics &middot; ACCT 445', 'Rubrics', 'What your instructor looks for. Score your own work before you submit it.',
 sec('Writing', '<p>Used for cases, the journal, the poster and the portfolio.</p>' + table(['', 'Beginning', 'Developing', 'Practicing', 'Accomplished'], WR, cls='rubric'), 'writing')
 + sec('Presentation', '<p>Used for the research presentation. The total of 50 is doubled to give 100 points.</p>' + table(['', 'Points', 'Emerging', 'Developing', 'Advanced'], PR, cls='rubric'), 'presentation')
 + sec('Annotated bibliography', ul(['<b>Range:</b> about ten sources, with primary sources and opposing views', '<b>Accuracy:</b> each summary is fair to the source', '<b>Judgment:</b> each entry weighs how far the source can be trusted', '<b>Use:</b> each entry says what the source does for the argument', '<b>Citations:</b> complete and consistent'])),
 'Writing and presentation rubrics for ACCT 445 Accounting Capstone.')
sched = [[str(i), f'<a href="week-{i:02d}.html">{w[0]}</a>', '<br>'.join(w[5])] for i, w in enumerate(WEEKS, 1)]
page('syllabus.html', 'Syllabus &middot; ACCT 445', 'Syllabus', 'ACCT 445 Accounting Capstone. An integrated learning experience for the senior year, with applications, research and presentations.',
 '<div class="no-print" style="margin:0 0 26px;text-align:center"><button type="button" class="ex-btn" onclick="window.print()">Print or save as PDF</button></div>'
 + sec('The course', '<p><b>Prerequisites:</b> ACCT 312, 340, 350 and 421, and senior status.</p><p><b>Text:</b> none. Readings are free online or in your library.</p><p><b>Delivery:</b> weekly modules that you can work through at your own time. Your instructor will tell you about any live sessions, office hours and dates.</p>')
 + sec('What you will be able to do', ul(['Read and use professional standards and other professional literature', 'Design and carry out research on accounting issues from primary sources', 'Present the results in a form that suits a professional audience', 'Discuss the role of the professional in society, from your own experience', 'Take an active part in discussing developments in accounting', 'Analyze and discuss accounting cases with care']))
 + sec('Grading', table(['Component', 'Points'], [['Tax clinic: certification 50, practice record 50, sessions and journal 150', '250'], ['Research project: proposal 10, bibliography 40, presentation 100, poster 50', '200'], ['Five cases, 40 points each', '200'], ['Learning portfolio', '200'], ['Senior exam', '100'], ['Total', '950']], True) + '<p>A: 90 to 100%. B: 80 to 89%. C: 70 to 79%. D: 60 to 69%. F: below 60%. Plus and minus grades apply to the top and bottom 3% of each range.</p>')
 + sec('Schedule', '<p>Work is due on the Monday after the week shown.</p>' + table(['Week', 'Module', 'Due'], sched + [['Finals', 'Scheduled final exam period', 'Learning portfolio']]))
 + sec('Policies', '<p><b>Late work</b> is accepted only if you arrange it with your instructor first.</p><p><b>Your own work.</b> You may discuss cases with classmates, but write your own analysis and name the people you worked with. The research project is individual. Cite every source you use.</p><p><b>Confidentiality.</b> Never disclose anything about a tax clinic client in any assignment, discussion or post.</p><p><b>Updates.</b> Dates and details may change. Announcements on D2L take priority over this page.</p>'),
 'Syllabus for ACCT 445 Accounting Capstone: objectives, grading and a 15-week schedule.')

open(os.path.join(O, 'exam-bank.js'), 'w', encoding='utf8', newline='\n').write('/* Built by source/build.py. First option is the answer; the page shuffles them. */\nwindow.CAP_EXAM=' + json.dumps({'areas': AREAS, 'q': [dict(a=a, q=q, o=o, w=w) for a, q, o, w in Q]}, ensure_ascii=False) + ';\n')
print('built', len([f for f in os.listdir(O) if f.endswith('.html')]), 'pages')

# ------------------------------------------------------------ class slide decks
os.makedirs(os.path.join(O, 'class-slides'), exist_ok=True)
for i, d in enumerate(DECKS): build_deck(i, d)
print(len(DECKS), 'slide decks')
