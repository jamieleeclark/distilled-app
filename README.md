# DistillED app editions

The DistillED iPhone app collects its editions from here, so a new edition reaches teachers without an app update.

- `v1/editions.json`: every edition, newest first
- `v1/img/`: one picture for each edition
- `v1/wid/`: the same pictures at 800 x 421, for the Home Screen widget
- `v1/audio/`: one recording for each edition that has audio
- `check.py`: run this before publishing any change
- `feedback.html`: where a colleague writes feedback. `reply.html` is the same page with another title. Run `make-reply.py` after changing it

Never remove an edition, because teachers may have saved steps from it.

© Jamie Clark. DistillED is a newsletter for teachers: https://newsletter.jamieleeclark.com
