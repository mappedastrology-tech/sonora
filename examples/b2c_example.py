"""The approved B2C reference carousel (Dec 9 2026), rebuilt with lib.py.
Run from the kit folder: python3 examples/b2c_example.py && python3 render.py b2c-example.html out/b2c
Copy this file for a new week and change the words and objects.
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import *

T = TOPICS["b2c"]
def frame(n, body, small=None, y_small=1110):
    s = bg(T["bg"]) + labels([T["first"], n, "WEEK 50"], T["label"]) + body
    if small: s += caps(small, T["sub"], y_small)
    return s + logo(T["logo"])

S = []
# 1 cover: the edit printed on a store bag
S.append(slide("b2c-1", frame("DECEMBER", head("Four Ideas Worth<br>Stealing This Week", T["ink"]) + obj("bag3", 350, 380, 380) +
  f'''<div class="a" style="left:350px;top:690px;width:380px;text-align:center;color:#3a1414;mix-blend-mode:multiply;opacity:.9">
<div style="font-family:IN;font-size:17px;letter-spacing:.34em">THE</div>
<div style="font-family:IS;font-size:92px;line-height:.9;margin:6px 0 10px">b2c<br>edit</div>
<div style="width:140px;height:1px;background:#3a1414;margin:0 auto 12px"></div>
<div style="font-family:IN;font-size:15px;letter-spacing:.3em">WEEK 50 &middot; 2026</div></div>''')))
# 2 mailer box, words printed inside the lid (made with warp_ink.py)
S.append(slide("b2c-2", frame("No. 01", head("The Box Is<br>the Billboard", T["ink"], 120) + obj("mb4p", 210, 380, 660),
  "THEY PRINTED THE UNBOXING STEPS INSIDE THE LID,<br>SO EVERY OPENING BECAME A VIDEO.", 1080)))
# 3 clapperboard filled in by hand in chalk
bx, by = 220, 610; stripes = "repeating-linear-gradient(115deg,#111 0 44px,#f2efe8 44px 88px)"
def chalk(x, y, t, s=46, r=-2): return f'<div class="a" style="left:{x}px;top:{y}px;font-family:CV;font-weight:500;font-size:{s}px;color:rgba(255,255,255,.88);transform:rotate({r}deg)">{t}</div>'
S.append(slide("b2c-3", frame("No. 02", head("Customers Wrote<br>the Ads", T["ink"], 120) +
  f'<div class="a sh" style="left:{bx+6}px;top:{by-60}px;width:630px;height:58px;background:{stripes};border-radius:4px 4px 0 0"></div>'
  f'<div class="a sh" style="left:{bx+6}px;top:{by-122}px;width:630px;height:56px;background:{stripes};border-radius:4px;transform-origin:0 100%;transform:rotate(-12deg)"></div>'
  + obj("clapbody", bx, by, 640) + chalk(bx+300, by+68, "the ad") + chalk(bx+252, by+130, "a customer") + chalk(bx+224, by+190, "her phone")
  + chalk(bx+40, by+358, "this week", 40) + chalk(bx+238, by+358, "unboxing", 40) + chalk(bx+500, by+346, "1", 58, 0),
  "THEY REPOSTED CUSTOMER VIDEOS ALL WEEK<br>INSTEAD OF SHOOTING NEW ADS.")))
# 4 take-a-number ticket (drawn in HTML)
perf = "radial-gradient(circle at 50% 0,transparent 9px,#000 10px) top/28px 51% repeat-x,radial-gradient(circle at 50% 100%,transparent 9px,#000 10px) bottom/28px 51% repeat-x"
S.append(slide("b2c-4", frame("No. 03", head("The Waitlist<br>Was the Launch", T["ink"], 120) +
  f'''<div class="a" style="left:330px;top:410px;width:420px;height:640px;transform:rotate(-5deg);filter:drop-shadow(0 18px 22px rgba(0,0,0,.35))">
<div style="width:100%;height:100%;background:#f3d3c8;-webkit-mask:{perf};display:flex;flex-direction:column;align-items:center;justify-content:center;color:#8c1c1c;text-align:center;position:relative">
<div style="position:absolute;inset:24px;border:2px dashed rgba(140,28,28,.5)"></div>
<div style="font-family:IN;font-weight:600;font-size:22px;letter-spacing:.3em">PLEASE TAKE<br>A NUMBER</div>
<div style="font-family:IN;font-size:18px;letter-spacing:.3em;margin-top:40px">YOU ARE</div>
<div style="font-family:IS;font-size:170px;line-height:.9">1,204</div>
<div style="font-family:IN;font-size:18px;letter-spacing:.3em">IN LINE</div>
<div style="width:200px;height:2px;background:#8c1c1c;margin:36px 0 22px"></div>
<div style="font-family:IN;font-size:17px;letter-spacing:.22em;line-height:1.7">DOORS OPEN<br>IN 14 DAYS</div></div></div>''',
  "THEY OPENED SIGN-UPS TWO WEEKS<br>BEFORE THE PRODUCT EXISTED.")))
# 5 recap handwritten on the notepad
S.append(slide("b2c-5", frame("RECAP", head("Steal These Three", T["ink"], 120) + obj("note1", 290, 300, 500, 2) +
  hand("1. put one line in the box<br>&nbsp;&nbsp;&nbsp;that's worth filming<br>2. ask a customer for a<br>&nbsp;&nbsp;&nbsp;ten-second video<br>3. open the waitlist<br>&nbsp;&nbsp;&nbsp;before the doors", 345, 520, 40, 2, "#3a1414", 420),
  "SAVE THIS FOR YOUR NEXT LAUNCH.")))
# 6 end card
S.append(slide("b2c-6", bg(T["bg"]) + labels([T["first"], "SEE YOU", "WEEK 50"], T["label"]) +
  head("The B2C Edit Is<br>Back Next Week.", T["ink"], 150, x=60, y=400, w=960) +
  caps("FOLLOW ALONG FOR THE BEST CONSUMER MARKETING,<br>PICKED APART FOR SMALL BRANDS.", T["sub"], 770) + logo(T["ink"], 920, 70)))
print(page(S, "b2c-example.html"))
