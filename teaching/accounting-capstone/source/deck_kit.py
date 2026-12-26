"""Short names for the slide types used in decks_1.py to decks_3.py. Notes are talking points, split with |."""
def C(title, items, note): return dict(kind='cards', title=title, items=items, sym=None, note=note)
def F(title, items, note): return dict(kind='flow', title=title, items=items, note=note)
def V(title, a, b, note): return dict(kind='versus', title=title, a=a, b=b, note=note)
def S(title, text, items, note): return dict(kind='statement', title=title, text=text, items=items, note=note)
def T(title, rows, note): return dict(kind='table', title=title, table=rows, note=note)
def A(title, mins, who, prompt, items, note): return dict(kind='activity', title=title, mins=mins, who=who, prompt=prompt, items=items, note=note)
def Q(title, items, note): return dict(kind='discuss', title=title, items=items, note=note)
def R(title, head, rows, note): return dict(kind='reveal', title=title, head=head, rows=rows, note=note)
def X(title, chip, sit, qs, note, fs=36): return dict(kind='case', title=title, chip=chip, sit=sit, qs=qs, note=note, fs=fs)
def deck(w, c, title, sub, open, out, plan, need, warm, slides, take, prep):
    return dict(w=w, c=c, title=title, sub=sub, open=open, out=out, plan=plan, need=need, warm=warm, slides=slides, take=take, prep=prep)
