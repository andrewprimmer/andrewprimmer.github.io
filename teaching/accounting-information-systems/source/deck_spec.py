"""Read the original ACCT 360 PowerPoints and turn every slide into a plain dict.

Both builders (build_lecture_decks.py for the web slides, build_lecture_pptx.py for the
PowerPoints) work from this, so the two sets always carry the same words. The course is
asynchronous, so wording written for a live room is swapped for solo wording here.
"""
import os, re
from pptx import Presentation

ASYNC = {
    'Find one accounting job advert online. Which systems skills does it ask for, and which do you already have?': 'Find one accounting job ad online. Which systems skills does it ask for, and which do you already have?',
    'Look at a payslip, yours or a sample. Which deductions surprised you the first time you saw one?': 'Look at a pay stub, yours or a sample. Which deductions surprised you the first time you saw one?',
    'Network outage at the tills': 'Network outage at the registers',
    'Recorded once at the till': 'Recorded once at the register',
    'Next: revise for the final exam': 'Next: review for the final exam',
    'Bring your phone': 'Six microteaches',
    'Six two-minute videos, one QR code each': 'Pause the lecture to watch each two-minute video',
    'Watch the video on your phone': 'Pause and watch the microteach',
    'Activity in pairs': 'Try the activity on your own',
    'Talk with the person next to you for two minutes.': 'Pause the video and give yourself two minutes.',
    'Be ready to share one answer with the room.': 'Write your answer down, then press play.',
    "We'll come back to your answers during the lecture.": "We'll come back to your answer during the lecture.",
    'Watch it on your phone': 'Pause the lecture and watch it',
    'Scan the code with your phone camera.': 'Scan the code, or open the link below.',
    'Watch the video. Use headphones or keep the sound low.': 'Watch the video, then come back and press play.',
    'In pairs': 'On your own', 'In groups': 'On your own', 'In your group': 'Your turn',
    'Your partner draws five symbols. Name each one and give an accounting example of where it would appear.':
        'Draw five flowchart symbols from memory. Name each one and give an accounting example of where it would appear.',
    'Swap your BPMN expense diagram with another pair. Check it against the five mistakes and give one piece of feedback.':
        'Go back to the BPMN expense diagram you drew earlier. Check it against the five mistakes and fix one thing.',
    'Write one exam-style question on any lecture, then swap with a partner and answer theirs in three minutes.':
        'Write one exam-style question on any lecture. Put your notes away and answer it in three minutes, then check it against the slides.',
}
TITLES = {'Activity: Peer review': 'Activity: Review your own diagram',
          'Activity: Exam question swap': 'Activity: Write your own exam question'}
# Lecture 2 teaches diagram symbols, so those cards show the symbol instead of a number.
SYMBOLS = {(2, 6): ['square', 'arrow', 'circle', 'open'],
           (2, 10): ['document', 'manual', 'process', 'decision', 'database', 'circle'],
           (2, 19): ['events', 'activity', 'decision', 'lanes']}


def swap(t):
    t = re.sub(r'\s+', ' ', t.strip())
    return ASYNC.get(t, t)


def load(root, L):
    prs = Presentation(os.path.join(root, 'source', 'lecture-pptx', f'ACCT360-Lecture-{L:02d}.pptx'))
    slides = list(prs.slides)
    out = [spec(s, L, i, len(slides)) for i, s in enumerate(slides, 1)]
    late = [s['title'] for s in out if s['kind'] == 'micro'][3:]
    for s in out:
        if s['kind'] == 'break':
            s['nxt'] = late      # what comes after the break
    return out


def spec(slide, L, i, n):
    title, tx, table, pic, badges, arrows = '', [], None, None, 0, 0
    for sh in slide.shapes:
        nm = sh.name
        if nm.startswith('Slide Number'):
            continue
        if nm.startswith('arrow'):
            arrows += 1
        elif nm.startswith('badge-text'):
            badges += 1
        elif sh.has_table if hasattr(sh, 'has_table') else False:
            table = [[swap(c.text) for c in r.cells] for r in sh.table.rows]
        elif sh.shape_type == 13:
            pic = sh.image
        elif sh.has_text_frame and sh.text_frame.text.strip():
            ls = [swap(p.text) for p in sh.text_frame.paragraphs if p.text.strip()]
            if sh.is_placeholder and sh.top < 914400 and not title:
                title = ' '.join(ls)
            else:
                tx.append(ls)
    title = TITLES.get(title, title)
    d = dict(L=L, i=i, title=title)
    j = lambda k: ' '.join(tx[k])
    if i == 1:
        # the cover's title placeholders come through in order: lecture, title, summary, phone note
        flat = ([title] if title else []) + [' '.join(t) for t in tx[:-1]]
        return dict(d, kind='cover', lec=flat[0], title=flat[1], sub=flat[2], phone=tx[-1])
    if pic is not None and i < n:
        m = re.match(r'Microteach (\S+)', tx[0][0])
        return dict(d, kind='micro', num=m.group(1), title=j(1), how=tx[2], url=tx[3][0], pic=pic)
    if i == n:
        return dict(d, kind='next', title=j(1), how=[x for x in tx[2] if not x.startswith('Next')],
                    nxt=next(x for x in tx[2] if x.startswith('Next')), url=tx[3][0], count=tx[5][0], pic=pic)
    if title.startswith('Session plan'):
        rows = [[r[0], r[2]] for r in table]
        rows = [['Take a break' if r[0] == 'Break' else re.sub(r'^(\d\.|\d\d\.)(\d)\s+', r'\1\2 ', r[0]), r[1]] for r in rows]
        return dict(d, kind='plan', table=rows, card=tx[0])
    if title == 'Warm-up':
        return dict(d, kind='warm', q=j(0), ins=tx[1])
    if tx and tx[0][0] == 'Break' or title == 'Break':
        flat = [title] * bool(title) + [' '.join(t) for t in tx]
        return dict(d, kind='break', mins='10', nxt=re.sub(r'^When we come back:\s*', '', flat[-1]))
    if title.startswith('Activity:'):
        lst = None if tx[4][0] == 'Be ready to share' else tx[4]
        return dict(d, kind='activity', title=title[9:].strip(), mins=tx[0][0], prompt=j(3), items=lst)
    if title.startswith('Case study'):
        return dict(d, kind='case', title=title.split(':', 1)[1].strip(), sit=j(1), qs=tx[3])
    if title == 'Exam practice':
        return dict(d, kind='exam', qs=[(j(0), j(1)), (j(2), j(3))])
    if table:
        return dict(d, kind='table', table=table)
    if badges:
        if len(tx) == badges and i in (2, n - 1):
            return dict(d, kind='outcome' if i == 2 else 'take', items=[' '.join(t) for t in tx])
        items = [(t[0], ' '.join(t[1:])) for t in tx] if len(tx) == badges else \
                [(' '.join(tx[k]), ' '.join(tx[k + 1])) for k in range(0, len(tx), 2)]
        assert len(items) == badges, (L, i, tx)
        return dict(d, kind='flow' if arrows else 'cards', items=items, sym=SYMBOLS.get((L, i)))
    if len(tx) == 4:
        return dict(d, kind='versus', a=(j(0), tx[1]), b=(j(2), tx[3]))
    if len(tx) == 2:
        return dict(d, kind='statement', text=j(0), items=tx[1])
    raise SystemExit(f'Unknown slide: lecture {L} slide {i}: {title} {tx}')


def load_script(root, L):
    """Recording script for lecture L: {slide number: text}."""
    path = os.path.join(root, 'source', 'lecture-scripts', f'lecture-{L:02d}.txt')
    if not os.path.exists(path):
        return {}
    raw = open(path, encoding='utf8').read()
    return {int(m.group(1)): m.group(2).strip()
            for m in re.finditer(r'^== Slide (\d+) .*?==\n(.*?)(?=^== Slide |\Z)', raw, re.S | re.M)}


if __name__ == '__main__':
    import collections, sys
    c = collections.Counter()
    for L in range(1, 15):
        for s in load(os.path.abspath('..'), L):
            c[s['kind'], len(s.get('items') or [])] += 1
    for k, v in sorted(c.items()):
        print(k, v)
