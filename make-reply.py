"""Makes reply.html from feedback.html. Run it after every change to feedback.html.
They are the same page. Only the title on the card in a message differs."""
t = open('feedback.html', encoding='utf-8').read()
for a, b in [('What did you see in my lesson?', 'Feedback on your lesson'), ('Two short questions, for a colleague who has visited a lesson.', 'What a colleague saw, ready to save in DistillED Teach.')]:
    assert a in t, a
    t = t.replace(a, b)
open('reply.html', 'w', encoding='utf-8').write(t)
