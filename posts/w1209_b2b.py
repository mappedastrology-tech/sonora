"""B2B Edit, Dec 9 2026: Canva's new sales rep is your AI assistant, plus 5 more."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import *
T = TOPICS["b2b"]; INK = T["ink"]; PEN = "#24407a"
def frame(n, title, body, small, y_small=1070):
    return (bg(T["bg"]) + labels([T["first"], n, "DECEMBER"], T["label"]) + head(title, INK, 104) + body
            + caps(small, T["sub"], y_small, 20, x=30, w=1020) + logo(T["logo"]))
S = []
# 1 cover: a business card for the new sales rep
S.append(slide("b2b-1", frame("THIS WEEK", "Canva&#8217;s New Sales Rep<br>Is Your AI Assistant",
 f'''<div class="a" style="left:220px;top:480px;width:640px;height:370px;background:#fbf8f2;transform:rotate(-4deg);box-shadow:0 18px 28px rgba(0,0,0,.28);padding:50px 56px;color:{INK}">
<div style="font-family:IN;font-weight:600;font-size:18px;letter-spacing:.34em">CANVA</div>
<div style="font-family:IS;font-size:74px;line-height:1;margin-top:46px">Your AI Assistant</div>
<div style="font-family:IN;font-size:17px;letter-spacing:.3em;margin-top:14px">NEW SALES REP</div>
<div style="height:1px;background:{INK};opacity:.4;margin:30px 0 16px"></div>
<div style="font-family:IN;font-size:15px;letter-spacing:.18em;opacity:.8">WORKS INSIDE CHATGPT AND CLAUDE</div></div>''',
 "PLUS 5 MORE B2B MOVES I&#8217;D COPY THIS WEEK.")))
# 2 sign-up sheet on a clipboard: 4 of 10 new to Canva
cw = 760; cx = 160; cy = 410
rows = "".join(f'<div style="display:flex;justify-content:space-between;border-bottom:1.5px solid rgba(0,0,0,.18);height:37px;align-items:end;padding-bottom:3px"><span>sign-up {i+1}</span><span style="font-family:CV;font-weight:700;font-size:30px;color:#c4241b;width:60px;text-align:center">{"&#10003;" if i in (1,4,6,8) else ""}</span></div>' for i in range(10))
S.append(slide("b2b-2", frame("No. 01", "4 in 10 Had Never<br>Used Canva Before", obj("clip2b", cx, cy, cw) +
 f'''<div class="a" style="left:{cx+160}px;top:{cy+95}px;width:520px;font-family:IN;font-size:20px;color:#333">
<div style="display:flex;justify-content:space-between;font-weight:600;letter-spacing:.16em;font-size:14px;margin-bottom:6px"><span>FROM AN AI ASSISTANT</span><span>NEW TO CANVA</span></div>{rows}</div>''',
 "NEARLY 500,000 PEOPLE SIGNED UP THROUGH AI ASSISTANTS<br>SINCE OCTOBER. WRITE YOUR TOOL DESCRIPTIONS<br>SO AGENTS PICK YOU.")))
# 3 name tag, renamed
S.append(slide("b2b-3", frame("No. 02", "Cursor Is Now<br>Called Grok Build",
 f'''<div class="a" style="left:210px;top:450px;width:660px;height:470px;background:#c4241b;border-radius:26px;transform:rotate(3deg);box-shadow:0 16px 26px rgba(0,0,0,.28);overflow:hidden">
<div style="color:#fff;text-align:center;font-family:IN;font-weight:600;font-size:96px;line-height:1;padding-top:34px">HELLO</div>
<div style="color:#fff;text-align:center;font-family:IN;font-size:30px;letter-spacing:.28em;margin-top:8px">MY NAME IS</div>
<div style="position:absolute;left:0;right:0;top:200px;height:210px;background:#fff;display:flex;align-items:center;justify-content:center;gap:34px">
<span style="font-family:CV;font-weight:700;font-size:70px;color:#999;text-decoration:line-through;text-decoration-color:#111;text-decoration-thickness:5px;transform:rotate(-4deg)">Cursor</span>
<span style="font-family:CV;font-weight:700;font-size:96px;color:#111;transform:rotate(-4deg)">Grok Build</span></div></div>''',
 "A FAMOUS DEVELOPER BRAND MOVED UNDER ITS PARENT&#8217;S NAME.<br>THE ANNOUNCEMENT SAYS EARLY ON<br>THAT YOUR SETUP STILL WORKS.")))
# 4 the vinyl, with a printed label
vw = 600; vx = 240; vy = 400; lr = 146
S.append(slide("b2b-4", frame("No. 03", "Dropbox Pressed<br>a Vinyl Record", obj("vy2", vx, vy, vw) +
 f'''<div class="a" style="left:{vx+300-lr}px;top:{vy+298-lr}px;width:{2*lr}px;height:{2*lr}px;border-radius:50%;background:#f3eee6;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{INK};text-align:center">
<div style="position:absolute;top:58px;font-family:IN;font-weight:600;font-size:15px;letter-spacing:.3em">DROPBOX</div><div style="position:absolute;top:168px;font-family:IS;font-size:32px;line-height:1">Sounds of New York</div><div style="position:absolute;top:220px;font-family:IN;font-size:12px;letter-spacing:.3em">SIDE A</div><i style="position:absolute;left:50%;top:50%;width:14px;height:14px;margin:-7px;border-radius:50%;background:#222"></i></div>''',
 "A SIX-PART SERIES TURNS DISAPPEARING<br>NEW YORK SOUNDS INTO A SONG.<br>SHOW WHAT PEOPLE MAKE WITH YOUR PRODUCT.")))
# 5 hockey puck printed for the guest
S.append(slide("b2b-5", frame("No. 04", "QuickBooks Gave the Mic<br>to Its Buyers",
 f'''<div class="a" style="left:220px;top:500px;width:640px;height:420px;transform:scale(1);filter:drop-shadow(0 22px 24px rgba(0,0,0,.35))">
<div style="position:absolute;left:0;top:130px;width:640px;height:220px;background:linear-gradient(90deg,#0b0b0b,#262626 35%,#151515 70%,#050505);border-radius:0 0 320px 320px / 0 0 120px 120px"></div>
<div style="position:absolute;left:0;top:130px;width:640px;height:220px;background:repeating-linear-gradient(90deg,transparent 0 5px,rgba(255,255,255,.05) 5px 7px);border-radius:0 0 320px 320px / 0 0 120px 120px"></div>
<div style="position:absolute;left:0;top:0;width:640px;height:260px;border-radius:50%;background:radial-gradient(ellipse at 40% 35%,#2c2c2c,#111 70%);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#f3eee6;text-align:center">
<div style="font-family:IN;font-weight:600;font-size:19px;letter-spacing:.32em">POST-GAME GUEST</div>
<div style="font-family:IS;font-size:60px;line-height:1;margin-top:10px">a small-business owner</div></div></div>''',
 "BUSINESS OWNERS TAKE THE INTERVIEW SEAT<br>BESIDE THREE NHL STARS.<br>PUT YOUR CUSTOMER WHERE THE STAR USUALLY SITS.")))
# 6 cassette, labeled by hand
tw = 640; tx = 220; ty = 480; k = tw/705
S.append(slide("b2b-6", frame("No. 05", "Notion&#8217;s Notetaker<br>Promises Memory", obj("cs1", tx, ty, tw) +
 f'''<div class="a" style="left:{tx+int(52*k)}px;top:{ty+int(47*k)}px;width:{int(600*k)}px;height:{int(64*k)}px;background:#f0eee8;display:flex;align-items:center;padding-left:26px">
<span style="font-family:CV;font-weight:500;font-size:50px;color:{PEN};transform:rotate(-1.5deg)">every meeting, kept</span></div>''',
 "THE LAUNCH LINE IS MEMORY FROM EVERY MEETING.<br>IN A CROWDED CATEGORY,<br>SELL WHAT PEOPLE WANT WEEKS LATER.")))
# 7 fortune cookie with the one sentence
S.append(slide("b2b-7", frame("No. 06", "Zapier&#8217;s AI Launch Fits<br>in One Sentence", obj("fc3", 330, 470, 420) +
 f'''<div class="a" style="left:200px;top:790px;width:680px;height:96px;background:#fdfcf8;transform:rotate(-5deg);box-shadow:0 8px 14px rgba(0,0,0,.2);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#2a2622">
<div style="font-family:TW;font-size:29px">Describe the Zap and an agent builds it.</div>
<div style="font-family:IN;font-size:12px;letter-spacing:.3em;color:#c4241b;margin-top:6px">LUCKY NUMBERS 1 &middot; 7 &middot; 12</div></div>''',
 "IF YOUR AI FEATURE NEEDS A PARAGRAPH,<br>KEEP CUTTING.")))
# 8 verdict on a typed memo
S.append(slide("b2b-8", bg(T["bg"]) + labels([T["first"], "THE VERDICT", "DECEMBER"], T["label"]) +
 head("Make It Easy to Pick You", INK, 104) +
 f'''<div class="a" style="left:200px;top:290px;width:680px;height:820px;background:#fbf8f2;transform:rotate(-2deg);box-shadow:0 18px 30px rgba(0,0,0,.25);padding:64px 66px;font-family:TW;color:#2a2622;font-size:30px;line-height:1.5">
<div style="font-size:40px;letter-spacing:.2em">MEMO</div>
<div style="border-bottom:2px solid #2a2622;padding-bottom:14px;margin-bottom:34px">RE: what to copy this week</div>
1. Write for agents.<br><br>2. Say what stays the same.<br><br>3. Show what customers make.<br><br>4. Give buyers the mic.<br><br>5. Sell it in one line.</div>''' + logo(T["logo"])))
print(page(S, "w1209-b2b.html"))
