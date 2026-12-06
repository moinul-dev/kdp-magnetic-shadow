import os
import math
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.utils import simpleSplit

os.makedirs("output", exist_ok=True)

BOOK_DATA = [
    {
        "roman": "I",
        "num": "CHAPTER I",
        "title": "THE ARCHITECTURE OF THE SHADOW",
        "subtitle": "Why Your Hidden Self Governs Your Outer Magnetism",
        "opener_quote": "“Power does not come from the mask you polish; it comes from the shadow you refuse to fear.”",
        "diagram": "shadow_wheel",
        "caption": "Figure 1.1 — The Dual-Self Axis: Aligning Conscious Presence with the Unowned Shadow",
        "sections": [
            {
                "heading": "1.1 The Split Between Persona and Gravity",
                "body": [
                    "Every room you enter responds to two distinct signals: the curated persona you consciously project, and the unedited shadow you carry beneath the surface. Most people exhaust themselves perfecting polite expressions while leaving their core instincts unintegrated.",
                    "In primal psychology, true magnetism is never manufactured through rehearsed lines or forced dominance. Human nervous systems detect incongruence within seconds. When your words claim confidence while your posture begs for reassurance, observers instinctively pull back.",
                    "Integration begins the moment you stop apologizing for having boundaries, standards, and ambition. When your inner intent and outer stillness align, your presence acquires natural gravity without raising your voice."
                ],
                "pull_quote": "“What you disown inside yourself does not disappear—it leaks out as hesitation, over-accommodation, or sudden resentment.”",
                "law_title": "SHADOW LAW I — THE LAW OF CONGRUENCE",
                "law_text": "Never project a strength you have not anchored internally. Quiet self-acceptance outlasts every borrowed tactic."
            },
            {
                "heading": "1.2 How Suppressed Power Leaks",
                "body": [
                    "When individuals suppress their capacity to say no, they rarely become peaceful; they become covertly resentful. That suppressed energy surfaces through passive-aggressive remarks, chronic fatigue, or sudden emotional withdrawal.",
                    "People around you subconsciously test where your real boundaries sit. If you smile while accepting disrespect, you train others to ignore your stated preferences and watch only what you tolerate.",
                    "Owning your shadow means acknowledging your capacity for firmness so you can deploy restraint by choice rather than weakness. A person who can walk away calmly never needs to threaten."
                ],
                "pull_quote": "“Gentleness is only respected when it comes from someone clearly capable of firm boundaries.”",
                "law_title": "SHADOW LAW II — TOLERANCE SETS THE STANDARD",
                "law_text": "Others treat you according to the threshold you enforce in silence, not the speeches you deliver in frustration."
            }
        ],
        "comparison": ("REACTIVE PERSONA", "Seeks instant approval; explains every choice; fears awkward silence.",
                       "INTEGRATED SHADOW", "Anchors in self-respect; speaks concisely; lets silence carry weight."),
        "audit_prompts": [
            "1. Which personal boundary did you soften recently just to keep the atmosphere comfortable?",
            "2. Where in your life are you saying 'yes' with your mouth while your energy says 'no'?",
            "3. What truth about your standards would change your relationships if you lived it consistently?"
        ]
    },
    {
        "roman": "II",
        "num": "CHAPTER II",
        "title": "THE SCARCITY OF ATTENTION",
        "subtitle": "Commanding Presence in an Era of Reactive Noise",
        "opener_quote": "“In a world addicted to immediate reaction, unhurried composure is the rarest form of authority.”",
        "diagram": "attention_prism",
        "caption": "Figure 2.1 — Attention Gravity: Concentrated Presence vs. Fragmented Availability",
        "sections": [
            {
                "heading": "2.1 The Economics of Psychological Value",
                "body": [
                    "Human perception assigns value through contrast and restraint. Anything endlessly available without effort is mentally categorized as background noise, regardless of its underlying quality.",
                    "Watch how high-status individuals navigate a conversation. They do not rush to fill every pause, nor do they compete for airtime. They listen with steady eye contact, allow a beat of silence before answering, and speak only when their words add clarity.",
                    "Over-explaining is one of the fastest ways to erode your own authority. Every unnecessary justification signals that you view the other person as a judge whose verdict you must win."
                ],
                "pull_quote": "“The moment you begin defending a decision no one had the right to question, you surrender the frame.”",
                "law_title": "SHADOW LAW III — THE ECONOMY OF EXPLANATION",
                "law_text": "State your decision clearly once. Repeating or justifying it invites negotiation over your self-respect."
            },
            {
                "heading": "2.2 Calibrated Warmth and Strategic Distance",
                "body": [
                    "Coldness is often mistaken for strength, yet chronic coldness is simply another form of defensiveness. True magnetism pairs genuine warmth when present with effortless detachment when stepping back.",
                    "When you give someone your undivided focus for twenty minutes—without checking your phone or rehearsing your next reply—that concentrated attention feels rare and unforgettable.",
                    "Equally important is knowing when to exit at the peak of an interaction. Leaving while energy is still high preserves intrigue far better than lingering until conversation turns repetitive."
                ],
                "pull_quote": "“Attention is your highest-denomination currency; invest it where it is reciprocated, never where it is squandered.”",
                "law_title": "SHADOW LAW IV — EXIT AT THE PEAK",
                "law_text": "End conversations and engagements while energy remains sharp. Overstaying turns intrigue into familiarity."
            }
        ],
        "comparison": ("OVER-AVAILABLE", "Replies impulsively; over-explains; lingers past natural endings.",
                       "CALIBRATED PRESENCE", "Responds deliberately; states clarity; exits while respect is high."),
        "audit_prompts": [
            "1. In which relationships do you offer unlimited availability without receiving equal effort?",
            "2. Notice your next three conversations: how often do you rush to fill a two-second pause?",
            "3. What commitment can you decline this week with a simple, unapologetic 'That won't work for me'?"
        ]
    },
    {
        "roman": "III",
        "num": "CHAPTER III",
        "title": "DARK ATTRACTION DYNAMICS",
        "subtitle": "Polarity, Mystery, and Ethical Psychological Tension",
        "opener_quote": "“Mystery is not deceit—it is the natural aura of an inner life deeper than your surface words.”",
        "diagram": "polarity_orbit",
        "caption": "Figure 3.1 — Polarity Orbit: Maintaining Independent Momentum Within Connection",
        "sections": [
            {
                "heading": "3.1 Why Predictability Kills Intrigue",
                "body": [
                    "Attraction thrives in the space between certainty and discovery. When someone reveals every ambition, insecurity, and future plan in the first encounter, psychological curiosity collapses into routine.",
                    "Dark attraction dynamics are frequently misunderstood as manipulative games. In truth, manipulative tactics rely on manufactured confusion and intermittent harm, which eventually breed distrust and exhaustion.",
                    "Authentic polarity rests on self-contained momentum: having a mission, creative pursuits, and personal standards that remain intact whether or not someone applauds them."
                ],
                "pull_quote": "“When you stop auditioning for acceptance, your natural selectivity becomes magnetic.”",
                "law_title": "SHADOW LAW V — PROGRESSIVE REVELATION",
                "law_text": "Reveal depth incrementally as trust is earned through consistency, never all at once to buy instant closeness."
            },
            {
                "heading": "3.2 Choosing Rather Than Chasing",
                "body": [
                    "Chasing operates from a hidden premise of scarcity—the fear that if you do not push, nothing will remain. Choosing operates from quiet abundance—observing how others show up before deciding how far to open the door.",
                    "When you observe behavior over time rather than falling for early promises, you protect your energy from short-lived infatuation and superficial charm.",
                    "People respect those whose trust has real entry standards. What is earned slowly is guarded carefully."
                ],
                "pull_quote": "“Watch patterns over weeks, not promises made in moments of high emotion.”",
                "law_title": "SHADOW LAW VI — EARNED ACCESS",
                "law_text": "Warmth can be offered freely; deep trust and inner access must always be earned through consistent action."
            }
        ],
        "comparison": ("SUPPLICANT MINDSET", "Chases validation; overshares early; ignores inconsistent behavior.",
                       "SELECTIVE MAGNETISM", "Observes patterns; shares progressively; lets actions prove intent."),
        "audit_prompts": [
            "1. Have you recently confused intense early chemistry with proven character?",
            "2. What personal mission or craft keeps your life anchored outside social validation?",
            "3. How does your behavior change when you shift from 'Will they like me?' to 'Do they meet my standards?'"
        ]
    },
    {
        "roman": "IV",
        "num": "CHAPTER IV",
        "title": "SHIELD AGAINST COVERT CONTROL",
        "subtitle": "Dismantling Guilt Loops, Framing, and Emotional Hooks",
        "opener_quote": "“Never argue inside someone else’s distorted frame; step outside it and state your reality calmly.”",
        "diagram": "shield_matrix",
        "caption": "Figure 4.1 — The Covert Control Filter: Separating Objective Facts from Emotional Framing",
        "sections": [
            {
                "heading": "4.1 Anatomy of a Covert Frame",
                "body": [
                    "Covert manipulators rarely rely on open confrontation; they rely on framing. By subtly casting themselves as the wounded party whenever you set a reasonable boundary, they place you on trial for crimes you never committed.",
                    "The signature tool of covert control is manufactured urgency paired with guilt. Whenever someone demands an immediate concession while implying you are heartless for pausing, you are looking at an engineered hook.",
                    "Once you recognize the structure of a guilt loop, its emotional charge drops immediately. You see the tactic as a pattern rather than a personal verdict."
                ],
                "pull_quote": "“A hook cannot hold weight if you decline to bite.”",
                "law_title": "SHADOW LAW VII — THE THREE-SECOND PAUSE",
                "law_text": "Insert three silent seconds between any provocation and your reply. That pause dissolves impulsive compliance."
            },
            {
                "heading": "4.2 Separating Fact from Fog",
                "body": [
                    "When emotions rise in a tense exchange, ask yourself one clarifying question: 'What happened objectively, and what story is being layered on top of it?'",
                    "If you declined an unreasonable favor, the objective fact is a boundary—not cruelty. Refusing to apologize for healthy limits prevents manipulative framing from taking root.",
                    "Calm repetition—stating your position in the same neutral tone without escalating—exhausts every tactic that depends on your anger."
                ],
                "pull_quote": "“Those who cannot control your emotions can no longer control your decisions.”",
                "law_title": "SHADOW LAW VIII — NEUTRAL REPETITION",
                "law_text": "Answer emotional bait with calm, unvaried clarity. Do not feed drama with defensive heat."
            }
        ],
        "comparison": ("EMOTIONAL HOOK", "Reacts to false guilt; defends every motive; escalates into argument.",
                       "SOVEREIGN FILTER", "Pauses three seconds; separates fact from framing; holds calm clarity."),
        "audit_prompts": [
            "1. Recall a moment you felt sudden guilt—was it caused by your mistake or another's framing?",
            "2. What phrase can you keep ready when someone pressures you for an instant answer?",
            "3. Which recurring dynamic in your life relies on your fear of seeming 'difficult'?"
        ]
    },
    {
        "roman": "V",
        "num": "CHAPTER V",
        "title": "THE ART OF EMOTIONAL SOVEREIGNTY",
        "subtitle": "Becoming Unshakeable Under Pressure and Provocation",
        "opener_quote": "“True power is measured not by how many people you control, but by how little can control you.”",
        "diagram": "sovereign_crown",
        "caption": "Figure 5.1 — The Sovereignty Triad: Internal Anchor, Measured Response, Clean Exit",
        "sections": [
            {
                "heading": "5.1 Governing Stimulus and Response",
                "body": [
                    "Emotional sovereignty is the quiet certainty that your inner equilibrium belongs solely to you. External storms—criticism, sudden distance, rejection, or social friction—may register on your awareness, yet they do not capsize your vessel.",
                    "Stoic philosophy and modern behavioral science converge on a timeless principle: between stimulus and response lies a sovereign territory. Whoever governs that territory governs your life.",
                    "When you no longer outsource your self-worth to fluctuating opinions, praise becomes pleasant rather than addictive, and criticism becomes data rather than devastation."
                ],
                "pull_quote": "“Your calm is the clearest proof that nothing in the room owns you.”",
                "law_title": "SHADOW LAW IX — INTERNAL ANCHORING",
                "law_text": "Build your identity on daily discipline and principles so external applause or silence cannot destabilize you."
            },
            {
                "heading": "5.2 The Art of the Clean Exit",
                "body": [
                    "Immature strength announces its departure with speeches, threats, and dramatic slams of the door. Sovereign strength exits cleanly without bitterness or spectacle.",
                    "When a space, partnership, or environment consistently violates respect, prolonged debate only drains your vitality. Stepping away quietly preserves both your dignity and your focus.",
                    "In the end, the magnetic shadow is not about dominating others—it is about becoming so whole within yourself that your presence elevates, clarifies, and commands respect effortlessly."
                ],
                "pull_quote": "“Walk away without hatred, return without weakness, and stand without needing permission.”",
                "law_title": "SHADOW LAW X — THE CLEAN EXIT",
                "law_text": "Where respect is persistently absent, leave without theatrics. Your absence speaks louder than any lecture."
            }
        ],
        "comparison": ("FRAGILE EGO", "Needs final word; lashes out when bruised; clings to toxic spaces.",
                       "EMOTIONAL SOVEREIGN", "Anchors in principles; responds proportionally; exits cleanly without drama."),
        "audit_prompts": [
            "1. What daily ritual restores your mental stillness when external pressures build up?",
            "2. Where are you still seeking closure from someone who has already shown their character?",
            "3. Define your three non-negotiable personal laws for the next ninety days."
        ]
    }
]

SCENARIOS = [
    ("SCENARIO 01 — THE SUDDEN SILENCE TEST",
     "Situation: Someone who previously engaged warmly suddenly turns distant without explanation, testing whether you will chase for reassurance.",
     "Reactive Trap: Sending multiple follow-up messages, asking 'Did I do something wrong?', or over-accommodating to restore warmth.",
     "Sovereign Move: Match the space calmly. Redirect your energy back to your mission and let silence reveal their true intent without chasing."),
    ("SCENARIO 02 — THE GUILT-TRIP BOUNDARY",
     "Situation: You decline an unreasonable request, and the other person responds with 'I guess I expected too much from you.'",
     "Reactive Trap: Immediately apologizing, justifying your schedule for ten minutes, or reversing your boundary out of guilt.",
     "Sovereign Move: Hold a three-second pause and answer neutrally: 'I understand you're disappointed, and I still won't be able to take that on.'"),
    ("SCENARIO 03 — THE PUBLIC PROVOCATION",
     "Situation: In a group or workplace setting, someone makes a subtle sarcastic jab aimed at provoking an emotional reaction.",
     "Reactive Trap: Snapping back defensively, losing composure, or appearing visibly rattled in front of observers.",
     "Sovereign Move: Maintain relaxed posture, hold brief steady eye contact, and either let the remark hang in silence or pivot calmly to the core topic."),
    ("SCENARIO 04 — THE BREADCRUMB LOOP",
     "Situation: An acquaintance or romantic interest offers minimal, sporadic effort just enough to keep you waiting on standby.",
     "Reactive Trap: Accepting last-minute plans while keeping your calendar open in hopes of deeper consistency.",
     "Sovereign Move: Invest only in reciprocal energy. Keep your standards clear and step away cleanly when consistency fails to appear.")
]

INK = colors.Color(24/255, 24/255, 28/255)
CHARCOAL = colors.Color(18/255, 20/255, 26/255)
MUTED = colors.Color(95/255, 98/255, 108/255)
LIGHT_BOX = colors.Color(244/255, 243/255, 239/255)
RULE_GRAY = colors.Color(185/255, 182/255, 172/255)

def draw_safe_dark_plate(c, W, H):
    """Draws the charcoal luxury card strictly inside KDP safe margins (0.55 in) for No-Bleed compliance."""
    pad = 0.55 * inch
    c.setFillColor(CHARCOAL)
    c.rect(pad, pad, W - 2 * pad, H - 2 * pad, fill=1, stroke=0)
    c.setStrokeColor(colors.Color(214/255, 184/255, 118/255))
    c.setLineWidth(1.0)
    c.rect(pad + 0.08 * inch, pad + 0.08 * inch, W - 2 * (pad + 0.08 * inch), H - 2 * (pad + 0.08 * inch), fill=0, stroke=1)

def draw_diagram(c, kind, cx, cy, size=1.35 * inch, dark_mode=False):
    c.saveState()
    fg = colors.white if dark_mode else INK
    accent = colors.Color(214/255, 184/255, 118/255) if dark_mode else colors.Color(70/255, 72/255, 80/255)
    c.setStrokeColor(fg)
    c.setFillColor(fg)
    c.setLineWidth(1.25)

    if kind == "shadow_wheel":
        c.circle(cx, cy, size * 0.74, stroke=1, fill=0)
        c.circle(cx, cy, size * 0.44, stroke=1, fill=0)
        c.line(cx - size * 0.88, cy, cx + size * 0.88, cy)
        c.line(cx, cy - size * 0.88, cx, cy + size * 0.88)
        c.setFillColor(colors.Color(42/255, 45/255, 55/255) if dark_mode else colors.Color(225/255, 223/255, 216/255))
        c.wedge(cx - size * 0.44, cy - size * 0.44, cx + size * 0.44, cy + size * 0.44, 180, 180, fill=1, stroke=1)
        c.setFillColor(fg)
        c.setFont("Helvetica-Bold", 6.5)
        c.drawCentredString(cx, cy + size * 0.56, "CONSCIOUS PERSONA")
        c.drawCentredString(cx, cy - size * 0.65, "INTEGRATED SHADOW")

    elif kind == "attention_prism":
        pts = [(cx, cy + size * 0.74), (cx - size * 0.74, cy - size * 0.56), (cx + size * 0.74, cy - size * 0.56)]
        p = c.beginPath()
        p.moveTo(*pts[0]); p.lineTo(*pts[1]); p.lineTo(*pts[2]); p.close()
        c.drawPath(p, stroke=1, fill=0)
        c.setStrokeColor(accent)
        c.circle(cx, cy - size * 0.14, size * 0.34, stroke=1, fill=0)
        c.setFillColor(fg)
        c.circle(cx, cy - size * 0.14, size * 0.20, stroke=1, fill=1)
        c.setFillColor(CHARCOAL if dark_mode else colors.white)
        c.setFont("Helvetica-Bold", 6.5)
        c.drawCentredString(cx, cy - size * 0.17, "FOCUS")

    elif kind == "polarity_orbit":
        c.ellipse(cx - size * 0.90, cy - size * 0.42, cx + size * 0.90, cy + size * 0.42, stroke=1, fill=0)
        c.ellipse(cx - size * 0.66, cy - size * 0.28, cx + size * 0.66, cy + size * 0.28, stroke=1, fill=0)
        c.circle(cx - size * 0.38, cy, size * 0.17, stroke=1, fill=1)
        c.circle(cx + size * 0.38, cy, size * 0.17, stroke=1, fill=0)
        c.setFont("Helvetica-Bold", 6.2)
        c.drawCentredString(cx - size * 0.44, cy - size * 0.58, "CORE ANCHOR")
        c.drawCentredString(cx + size * 0.44, cy - size * 0.58, "POLARITY ORBIT")

    elif kind == "shield_matrix":
        r = size * 0.74
        c.rect(cx - r, cy - r, 2 * r, 2 * r, stroke=1, fill=0)
        c.line(cx - r, cy, cx + r, cy)
        c.line(cx, cy - r, cx, cy + r)
        c.setFont("Helvetica-Bold", 5.8)
        c.drawCentredString(cx - r * 0.50, cy + r * 0.46, "1. STIMULUS")
        c.drawCentredString(cx + r * 0.50, cy + r * 0.46, "2. 3-SEC PAUSE")
        c.drawCentredString(cx - r * 0.50, cy - r * 0.54, "3. FACT FILTER")
        c.drawCentredString(cx + r * 0.50, cy - r * 0.54, "4. SOVEREIGNTY")

    else:
        for rad in [0.76, 0.52, 0.28]:
            c.circle(cx, cy, size * rad, stroke=1, fill=0)
        for deg in range(0, 360, 45):
            a = math.radians(deg)
            c.line(cx + math.cos(a) * size * 0.28, cy + math.sin(a) * size * 0.28,
                   cx + math.cos(a) * size * 0.76, cy + math.sin(a) * size * 0.76)
        c.circle(cx, cy, size * 0.10, stroke=1, fill=1)

    c.restoreState()

def draw_running_header_footer(c, W, page_num, chapter_label):
    c.saveState()
    c.setStrokeColor(RULE_GRAY)
    c.setLineWidth(0.5)
    c.line(0.85 * inch, 8.32 * inch, W - 0.85 * inch, 8.32 * inch)
    c.setFillColor(MUTED)
    c.setFont("Times-Italic", 8.5)
    c.drawString(0.85 * inch, 8.40 * inch, "THE MAGNETIC SHADOW")
    c.drawRightString(W - 0.85 * inch, 8.40 * inch, chapter_label)
    c.line(0.85 * inch, 0.72 * inch, W - 0.85 * inch, 0.72 * inch)
    c.setFont("Times-Roman", 9)
    c.drawCentredString(W / 2, 0.52 * inch, f"— {page_num} —")
    c.restoreState()

def draw_dropcap_paragraph(c, text, x, y, max_w, font="Times-Roman", size=11.3, leading=16.5):
    first_char = text[0]
    rest = text[1:]
    c.saveState()
    c.setFillColor(INK)
    c.setFont("Times-Bold", 38)
    drop_w = c.stringWidth(first_char, "Times-Bold", 38) + 6
    c.drawString(x, y - 24, first_char)

    c.setFont(font, size)
    indent_w = max_w - drop_w
    words = rest.split(" ")
    cur_line = ""
    line_idx = 0
    while words:
        w_next = words[0]
        avail = indent_w if line_idx < 3 else max_w
        test = (cur_line + " " + w_next).strip()
        if c.stringWidth(test, font, size) <= avail:
            cur_line = test
            words.pop(0)
        else:
            draw_x = (x + drop_w) if line_idx < 3 else x
            c.drawString(draw_x, y, cur_line)
            y -= leading
            line_idx += 1
            cur_line = ""
    if cur_line:
        draw_x = (x + drop_w) if line_idx < 3 else x
        c.drawString(draw_x, y, cur_line)
        y -= leading
    c.restoreState()
    return y

def draw_wrapped(c, text, x, y, max_w, font="Times-Roman", size=11.3, leading=16.5, color=INK):
    c.saveState()
    c.setFillColor(color)
    c.setFont(font, size)
    for ln in simpleSplit(text, font, size, max_w):
        c.drawString(x, y, ln)
        y -= leading
    c.restoreState()
    return y

def draw_pull_quote(c, quote, x, y, max_w):
    c.saveState()
    lines = simpleSplit(quote, "Times-Italic", 11.5, max_w - 0.35 * inch)
    box_h = len(lines) * 16 + 14
    c.setStrokeColor(INK)
    c.setLineWidth(2.5)
    c.line(x + 0.08 * inch, y + 6, x + 0.08 * inch, y - box_h + 10)
    c.setFillColor(INK)
    c.setFont("Times-Italic", 11.5)
    qy = y - 6
    for ln in lines:
        c.drawString(x + 0.26 * inch, qy, ln)
        qy -= 16
    c.restoreState()
    return y - box_h - 8

def draw_law_box(c, title, body, x, y, max_w):
    c.saveState()
    lines = simpleSplit(body, "Times-Roman", 10.2, max_w - 0.36 * inch)
    box_h = len(lines) * 14.5 + 34
    c.setFillColor(LIGHT_BOX)
    c.setStrokeColor(INK)
    c.setLineWidth(0.9)
    c.rect(x, y - box_h + 10, max_w, box_h, fill=1, stroke=1)
    c.setFillColor(CHARCOAL)
    c.rect(x, y - 12, max_w, 22, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 8.2)
    c.drawString(x + 0.16 * inch, y - 4, title)
    c.setFillColor(INK)
    c.setFont("Times-Roman", 10.2)
    by = y - 27
    for ln in lines:
        c.drawString(x + 0.16 * inch, by, ln)
        by -= 14.5
    c.restoreState()
    return y - box_h - 6

def build_interior(pdf_path):
    W, H = 6.0 * inch, 9.0 * inch
    c = canvas.Canvas(pdf_path, pagesize=(W, H))
    c.setTitle("The Magnetic Shadow")
    c.setAuthor("Md Moinul Islam")

    # Page 1: Half Title
    c.setFont("Times-Roman", 10)
    c.setFillColor(MUTED)
    c.drawCentredString(W / 2, 5.85 * inch, "P R I M A L   P S Y C H E   E D I T I O N")
    c.setFillColor(INK)
    c.setFont("Times-Bold", 25)
    c.drawCentredString(W / 2, 5.35 * inch, "THE MAGNETIC SHADOW")
    c.setLineWidth(1.0)
    c.line(2.1 * inch, 5.12 * inch, W - 2.1 * inch, 5.12 * inch)
    c.showPage()

    # Page 2: Safe-Margin Dark Frontispiece Plate
    draw_safe_dark_plate(c, W, H)
    draw_diagram(c, "sovereign_crown", W / 2, 5.15 * inch, size=1.55 * inch, dark_mode=True)
    c.setFillColor(colors.white)
    c.setFont("Times-Italic", 11)
    c.drawCentredString(W / 2, 3.05 * inch, "“Until you make the unconscious conscious,")
    c.drawCentredString(W / 2, 2.82 * inch, "it will direct your life and you will call it fate.”")
    c.setFillColor(colors.Color(185/255, 165/255, 115/255))
    c.setFont("Helvetica-Bold", 8)
    c.drawCentredString(W / 2, 2.42 * inch, "— CARL JUNG")
    c.showPage()

    # Page 3: Full Architectural Title Page
    c.setStrokeColor(INK)
    c.setLineWidth(1.6)
    c.rect(0.62 * inch, 0.62 * inch, W - 1.24 * inch, H - 1.24 * inch)
    c.setLineWidth(0.5)
    c.rect(0.70 * inch, 0.70 * inch, W - 1.40 * inch, H - 1.40 * inch)
    c.setFillColor(INK)
    c.setFont("Times-Bold", 26)
    c.drawCentredString(W / 2, 6.85 * inch, "THE MAGNETIC SHADOW")
    c.setFont("Times-Italic", 11.5)
    c.drawCentredString(W / 2, 6.42 * inch, "Primal Psychology, Dark Attraction Dynamics,")
    c.drawCentredString(W / 2, 6.18 * inch, "and the Art of Emotional Sovereignty")
    draw_diagram(c, "shadow_wheel", W / 2, 4.35 * inch, size=1.35 * inch)
    c.setFont("Times-Bold", 13)
    c.drawCentredString(W / 2, 2.05 * inch, "Md Moinul Islam")
    c.setFont("Helvetica-Bold", 8.5)
    c.setFillColor(MUTED)
    c.drawCentredString(W / 2, 1.78 * inch, "P R I M A L   P S Y C H E")
    c.showPage()

    # Page 4: Copyright Page
    c.setFillColor(INK)
    c.setFont("Times-Bold", 10)
    c.drawString(0.85 * inch, 4.10 * inch, "THE MAGNETIC SHADOW")
    c.setFont("Times-Roman", 9.2)
    meta = [
        "Copyright © 2026 Md Moinul Islam. All Rights Reserved.",
        "Published under the imprint Primal Psyche.",
        "",
        "No part of this publication may be reproduced, stored in a retrieval system,",
        "or transmitted in any form without prior written permission of the author.",
        "",
        "First Illustrated Paperback Edition",
        "Printed in the United States of America"
    ]
    my = 3.82 * inch
    for m in meta:
        c.drawString(0.85 * inch, my, m)
        my -= 0.21 * inch
    c.showPage()

    # Page 5: Architectural Table of Contents
    c.setFillColor(INK)
    c.setFont("Times-Bold", 20)
    c.drawCentredString(W / 2, 7.65 * inch, "CONTENTS")
    c.setLineWidth(1.2)
    c.line(1.2 * inch, 7.42 * inch, W - 1.2 * inch, 7.42 * inch)
    ty = 6.85 * inch
    for ch in BOOK_DATA:
        c.setFont("Helvetica-Bold", 8.5)
        c.setFillColor(MUTED)
        c.drawString(0.95 * inch, ty + 0.16 * inch, ch["num"])
        c.setFillColor(INK)
        c.setFont("Times-Bold", 11.2)
        c.drawString(0.95 * inch, ty - 0.02 * inch, ch["title"])
        c.setFont("Times-Italic", 9.5)
        c.setFillColor(MUTED)
        c.drawString(0.95 * inch, ty - 0.21 * inch, ch["subtitle"])
        c.setStrokeColor(RULE_GRAY)
        c.setLineWidth(0.4)
        c.line(0.95 * inch, ty - 0.32 * inch, W - 0.95 * inch, ty - 0.32 * inch)
        ty -= 0.80 * inch
    c.setFont("Helvetica-Bold", 8.5)
    c.setFillColor(MUTED)
    c.drawString(0.95 * inch, ty + 0.14 * inch, "APPENDIX & FIELD PLAYBOOKS")
    c.setFillColor(INK)
    c.setFont("Times-Bold", 11.2)
    c.drawString(0.95 * inch, ty - 0.04 * inch, "THE TEN SHADOW LAWS & REAL-WORLD SCENARIOS")
    c.showPage()

    page_num = 6
    margin = 0.85 * inch
    tw = W - 2 * margin

    for ch in BOOK_DATA:
        # Safe-Margin Dark Chapter Opener
        draw_safe_dark_plate(c, W, H)
        c.setFillColor(colors.Color(30/255, 33/255, 42/255))
        c.setFont("Times-Bold", 150)
        c.drawCentredString(W / 2, 5.45 * inch, ch["roman"])

        c.setFillColor(colors.Color(214/255, 184/255, 118/255))
        c.setFont("Helvetica-Bold", 9.5)
        c.drawCentredString(W / 2, 7.25 * inch, ch["num"])
        c.setStrokeColor(colors.Color(214/255, 184/255, 118/255))
        c.setLineWidth(1.0)
        c.line(2.2 * inch, 7.08 * inch, W - 2.2 * inch, 7.08 * inch)

        c.setFillColor(colors.white)
        c.setFont("Times-Bold", 19.5)
        t_lines = simpleSplit(ch["title"], "Times-Bold", 19.5, W - 1.7 * inch)
        ty_op = 6.62 * inch
        for tl in t_lines:
            c.drawCentredString(W / 2, ty_op, tl)
            ty_op -= 0.32 * inch

        c.setFillColor(colors.Color(200/255, 204/255, 212/255))
        c.setFont("Times-Italic", 10.5)
        c.drawCentredString(W / 2, ty_op - 0.05 * inch, ch["subtitle"])

        draw_diagram(c, ch["diagram"], W / 2, 3.90 * inch, size=1.18 * inch, dark_mode=True)

        q_lines = simpleSplit(ch["opener_quote"], "Times-Italic", 10.2, W - 2.0 * inch)
        qy_op = 2.05 * inch
        c.setFillColor(colors.Color(214/255, 184/255, 118/255))
        for ql in q_lines:
            c.drawCentredString(W / 2, qy_op, ql)
            qy_op -= 0.21 * inch

        c.setFillColor(colors.Color(150/255, 155/255, 165/255))
        c.setFont("Times-Roman", 9)
        c.drawCentredString(W / 2, 0.85 * inch, f"— {page_num} —")
        c.showPage(); page_num += 1

        # Section 1 Essay + Drop Cap + Pull Quote
        sec1 = ch["sections"][0]
        draw_running_header_footer(c, W, page_num, ch["num"])
        y = 7.95 * inch
        y = draw_wrapped(c, sec1["heading"], margin, y, tw, font="Times-Bold", size=14, leading=18) - 0.14 * inch
        y = draw_dropcap_paragraph(c, sec1["body"][0], margin, y, tw) - 0.14 * inch
        y = draw_pull_quote(c, sec1["pull_quote"], margin, y, tw) - 0.08 * inch
        y = draw_wrapped(c, sec1["body"][1], margin, y, tw) - 0.14 * inch
        y = draw_wrapped(c, sec1["body"][2], margin, y, tw)
        c.showPage(); page_num += 1

        # Diagram + Shadow Law I + Comparison Matrix
        draw_running_header_footer(c, W, page_num, ch["num"])
        y = 7.92 * inch
        c.setFillColor(INK)
        c.setFont("Times-Bold", 13)
        c.drawString(margin, y, "Architectural Framework & Tactical Law")
        y -= 0.25 * inch
        draw_diagram(c, ch["diagram"], W / 2, y - 1.15 * inch, size=1.08 * inch, dark_mode=False)
        y -= 2.48 * inch
        c.setFillColor(MUTED)
        c.setFont("Times-Italic", 8.8)
        c.drawCentredString(W / 2, y, ch["caption"])
        y -= 0.28 * inch
        y = draw_law_box(c, sec1["law_title"], sec1["law_text"], margin, y, tw) - 0.18 * inch

        left_h, left_b, right_h, right_b = ch["comparison"]
        col_w = (tw - 0.18 * inch) / 2
        box_h = 1.50 * inch
        c.setStrokeColor(INK)
        c.setLineWidth(0.8)
        c.rect(margin, y - box_h, col_w, box_h, fill=0, stroke=1)
        c.rect(margin + col_w + 0.18 * inch, y - box_h, col_w, box_h, fill=0, stroke=1)
        c.setFillColor(LIGHT_BOX)
        c.rect(margin, y - 0.30 * inch, col_w, 0.30 * inch, fill=1, stroke=1)
        c.setFillColor(CHARCOAL)
        c.rect(margin + col_w + 0.18 * inch, y - 0.30 * inch, col_w, 0.30 * inch, fill=1, stroke=1)

        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 8)
        c.drawCentredString(margin + col_w / 2, y - 0.20 * inch, left_h)
        c.setFillColor(colors.white)
        c.drawCentredString(margin + col_w + 0.18 * inch + col_w / 2, y - 0.20 * inch, right_h)

        draw_wrapped(c, left_b, margin + 0.12 * inch, y - 0.52 * inch, col_w - 0.24 * inch, size=9.8, leading=14)
        draw_wrapped(c, right_b, margin + col_w + 0.30 * inch, y - 0.52 * inch, col_w - 0.24 * inch, size=9.8, leading=14)
        c.showPage(); page_num += 1

        # Section 2 Deep Dive + Shadow Law II
        sec2 = ch["sections"][1]
        draw_running_header_footer(c, W, page_num, ch["num"])
        y = 7.95 * inch
        y = draw_wrapped(c, sec2["heading"], margin, y, tw, font="Times-Bold", size=14, leading=18) - 0.14 * inch
        y = draw_wrapped(c, sec2["body"][0], margin, y, tw) - 0.14 * inch
        y = draw_wrapped(c, sec2["body"][1], margin, y, tw) - 0.14 * inch
        y = draw_pull_quote(c, sec2["pull_quote"], margin, y, tw) - 0.08 * inch
        y = draw_wrapped(c, sec2["body"][2], margin, y, tw) - 0.22 * inch
        draw_law_box(c, sec2["law_title"], sec2["law_text"], margin, y, tw)
        c.showPage(); page_num += 1

        # Sovereignty Self-Audit Workbook Page
        draw_running_header_footer(c, W, page_num, ch["num"])
        y = 7.95 * inch
        c.setFillColor(INK)
        c.setFont("Times-Bold", 14)
        c.drawString(margin, y, f"{ch['num']} — SOVEREIGNTY FIELD AUDIT")
        y -= 0.26 * inch
        c.setFont("Times-Italic", 10)
        c.setFillColor(MUTED)
        c.drawString(margin, y, "Answer concisely in writing. Clarity on paper prevents hesitation in real life.")
        y -= 0.36 * inch
        for prompt in ch["audit_prompts"]:
            y = draw_wrapped(c, prompt, margin, y, tw, font="Times-Bold", size=10.5, leading=15) - 0.14 * inch
            c.setStrokeColor(RULE_GRAY)
            c.setLineWidth(0.6)
            for _ in range(4):
                c.line(margin, y, W - margin, y)
                y -= 0.34 * inch
            y -= 0.14 * inch
        c.showPage(); page_num += 1

    # Pages 31-34: Real-World Scenario Playbooks
    for sc_title, sc_sit, sc_trap, sc_move in SCENARIOS:
        draw_running_header_footer(c, W, page_num, "TACTICAL PLAYBOOK")
        y = 7.92 * inch
        c.setFillColor(INK)
        c.setFont("Times-Bold", 14)
        c.drawString(margin, y, sc_title)
        y -= 0.22 * inch
        c.setLineWidth(1.0)
        c.line(margin, y, W - margin, y)
        y -= 0.34 * inch
        y = draw_wrapped(c, sc_sit, margin, y, tw, font="Times-Roman", size=11.2, leading=16) - 0.26 * inch
        y = draw_law_box(c, "THE REACTIVE TRAP (WHAT ERODES GRAVITY)", sc_trap, margin, y, tw) - 0.22 * inch
        y = draw_law_box(c, "THE SOVEREIGN RESPONSE (HOW TO HOLD FRAME)", sc_move, margin, y, tw) - 0.28 * inch
        c.setFont("Times-Bold", 10.5)
        c.setFillColor(INK)
        c.drawString(margin, y, "Personal Field Note for Similar Situations:")
        y -= 0.28 * inch
        c.setStrokeColor(RULE_GRAY)
        for _ in range(5):
            c.line(margin, y, W - margin, y)
            y -= 0.35 * inch
        c.showPage(); page_num += 1

    # Pages 35-38: Complete Ten Shadow Laws Master Codex
    all_laws = []
    for ch in BOOK_DATA:
        for s in ch["sections"]:
            all_laws.append((s["law_title"], s["law_text"]))

    for batch_idx in range(0, len(all_laws), 3):
        draw_running_header_footer(c, W, page_num, "THE TEN SHADOW LAWS")
        y = 7.92 * inch
        c.setFillColor(INK)
        c.setFont("Times-Bold", 15)
        c.drawString(margin, y, "CODEX OF THE TEN SHADOW LAWS")
        y -= 0.24 * inch
        c.setFont("Times-Italic", 9.8)
        c.setFillColor(MUTED)
        c.drawString(margin, y, "Quick-reference tactical synthesis for daily calibration.")
        y -= 0.38 * inch
        for l_title, l_body in all_laws[batch_idx:batch_idx+3]:
            y = draw_law_box(c, l_title, l_body, margin, y, tw) - 0.24 * inch
        c.showPage(); page_num += 1

    # Page 39: Personal Sovereignty Charter
    draw_running_header_footer(c, W, page_num, "SOVEREIGNTY CHARTER")
    y = 7.92 * inch
    c.setFillColor(INK)
    c.setFont("Times-Bold", 14.5)
    c.drawString(margin, y, "MY PERSONAL SOVEREIGNTY CHARTER")
    y -= 0.26 * inch
    c.setFont("Times-Italic", 10)
    c.setFillColor(MUTED)
    c.drawString(margin, y, "Write your non-negotiable standards below and sign your commitment.")
    y -= 0.42 * inch
    c.setStrokeColor(RULE_GRAY)
    for _ in range(13):
        c.line(margin, y, W - margin, y)
        y -= 0.42 * inch
    c.setFillColor(INK)
    c.setFont("Times-Bold", 10)
    c.drawString(margin, 1.35 * inch, "Signature: ___________________________      Date: ___________________")
    c.showPage(); page_num += 1

    # Page 40: Safe-Margin Dark Closing Colophon Plate
    draw_safe_dark_plate(c, W, H)
    draw_diagram(c, "sovereign_crown", W / 2, 5.20 * inch, size=1.35 * inch, dark_mode=True)
    c.setFillColor(colors.Color(214/255, 184/255, 118/255))
    c.setFont("Times-Bold", 16)
    c.drawCentredString(W / 2, 3.25 * inch, "P R I M A L   P S Y C H E")
    c.setFillColor(colors.white)
    c.setFont("Times-Italic", 10.5)
    c.drawCentredString(W / 2, 2.85 * inch, "“Master your inner gravity, and the world adjusts its orbit.”")
    c.setFillColor(colors.Color(150/255, 155/255, 165/255))
    c.setFont("Times-Roman", 9)
    c.drawCentredString(W / 2, 0.85 * inch, f"— {page_num} —")
    c.showPage()
    c.save()

def draw_head_maze_emblem(cov, fcx, cy, scale=1.0):
    cov.saveState()
    p = cov.beginPath()
    p.moveTo(fcx - 0.55 * inch * scale, cy - 1.45 * inch * scale)
    p.curveTo(fcx - 0.65 * inch * scale, cy - 0.85 * inch * scale,
              fcx - 1.25 * inch * scale, cy - 0.45 * inch * scale,
              fcx - 1.25 * inch * scale, cy + 0.30 * inch * scale)
    p.curveTo(fcx - 1.25 * inch * scale, cy + 1.15 * inch * scale,
              fcx - 0.55 * inch * scale, cy + 1.65 * inch * scale,
              fcx + 0.25 * inch * scale, cy + 1.60 * inch * scale)
    p.curveTo(fcx + 0.85 * inch * scale, cy + 1.55 * inch * scale,
              fcx + 1.12 * inch * scale, cy + 1.05 * inch * scale,
              fcx + 1.12 * inch * scale, cy + 0.58 * inch * scale)
    p.lineTo(fcx + 1.36 * inch * scale, cy + 0.12 * inch * scale)
    p.lineTo(fcx + 1.14 * inch * scale, cy + 0.02 * inch * scale)
    p.lineTo(fcx + 1.22 * inch * scale, cy - 0.14 * inch * scale)
    p.lineTo(fcx + 1.12 * inch * scale, cy - 0.24 * inch * scale)
    p.lineTo(fcx + 1.18 * inch * scale, cy - 0.34 * inch * scale)
    p.curveTo(fcx + 1.12 * inch * scale, cy - 0.62 * inch * scale,
              fcx + 0.85 * inch * scale, cy - 0.72 * inch * scale,
              fcx + 0.42 * inch * scale, cy - 0.72 * inch * scale)
    p.curveTo(fcx + 0.35 * inch * scale, cy - 1.05 * inch * scale,
              fcx + 0.40 * inch * scale, cy - 1.30 * inch * scale,
              fcx + 0.48 * inch * scale, cy - 1.45 * inch * scale)
    p.close()
    cov.clipPath(p, stroke=0, fill=0)

    maze_cx = fcx + 0.05 * inch * scale
    maze_cy = cy + 0.35 * inch * scale
    gold_bright = colors.Color(214/255, 184/255, 118/255)
    gold_mid = colors.Color(158/255, 134/255, 82/255)

    cov.setLineWidth(1.5 * scale)
    radii = [0.22, 0.40, 0.58, 0.76, 0.94, 1.12, 1.30, 1.48, 1.66]
    for idx, r in enumerate(radii):
        cov.setStrokeColor(gold_bright if idx % 2 == 0 else gold_mid)
        r_pt = r * inch * scale
        gap1 = (idx * 47) % 360
        gap2 = (idx * 113 + 160) % 360
        for seg_start in range(0, 360, 30):
            if abs((seg_start - gap1 + 180) % 360 - 180) < 22:
                continue
            if abs((seg_start - gap2 + 180) % 360 - 180) < 22:
                continue
            cov.arc(maze_cx - r_pt, maze_cy - r_pt, maze_cx + r_pt, maze_cy + r_pt, seg_start, 31)

    for idx in range(len(radii) - 1):
        r1 = radii[idx] * inch * scale
        r2 = radii[idx + 1] * inch * scale
        for wall_deg in [(idx * 65 + 15) % 360, (idx * 135 + 95) % 360, (idx * 210 + 200) % 360]:
            rad_a = math.radians(wall_deg)
            cov.line(maze_cx + math.cos(rad_a) * r1, maze_cy + math.sin(rad_a) * r1,
                     maze_cx + math.cos(rad_a) * r2, maze_cy + math.sin(rad_a) * r2)

    steps = 28
    for s in range(steps):
        alpha = 0.95 * (1.0 - s / float(steps)) ** 1.4
        cov.setFillColor(colors.Color(13/255, 13/255, 15/255, alpha=alpha))
        strip_w = (2.1 * inch * scale) / steps
        sx = (fcx - 1.35 * inch * scale) + s * strip_w
        cov.rect(sx, cy - 1.6 * inch * scale, strip_w + 0.5, 3.4 * inch * scale, fill=1, stroke=0)
    cov.restoreState()

    cov.saveState()
    cov.setStrokeColor(colors.Color(196/255, 166/255, 102/255, alpha=0.75))
    cov.setLineWidth(1.2 * scale)
    cov.drawPath(p, stroke=1, fill=0)
    for s in range(20):
        alpha = 0.96 * (1.0 - s / 20.0) ** 1.3
        cov.setFillColor(colors.Color(13/255, 13/255, 15/255, alpha=alpha))
        strip_w = (1.65 * inch * scale) / 20.0
        sx = (fcx - 1.38 * inch * scale) + s * strip_w
        cov.rect(sx, cy - 1.6 * inch * scale, strip_w + 0.5, 3.4 * inch * scale, fill=1, stroke=0)
    cov.restoreState()

def build_cover(pdf_path, pages=40):
    spine = pages * 0.002252 * inch
    bleed = 0.125 * inch
    tw = 6.0 * inch
    CW = 2 * bleed + 2 * tw + spine
    CH = 9.25 * inch

    cov = canvas.Canvas(pdf_path, pagesize=(CW, CH))
    matte_black = colors.Color(13/255, 13/255, 15/255)
    gold_title = colors.Color(214/255, 184/255, 118/255)
    gold_muted = colors.Color(178/255, 154/255, 102/255)

    cov.setFillColor(matte_black)
    cov.rect(0, 0, CW, CH, fill=1, stroke=0)

    front_left = bleed + tw + spine
    fcx = front_left + tw / 2

    cov.setFillColor(gold_title)
    cov.setFont("Times-Roman", 31)
    cov.drawCentredString(fcx, 7.62 * inch, "THE MAGNETIC")
    cov.drawCentredString(fcx, 7.12 * inch, "SHADOW")

    draw_head_maze_emblem(cov, fcx, 4.72 * inch, scale=1.18)

    cov.setFillColor(gold_muted)
    cov.setFont("Times-Roman", 8.8)
    cov.drawCentredString(fcx, 2.38 * inch, "PRIMAL PSYCHOLOGY, DARK ATTRACTION DYNAMICS,")
    cov.drawCentredString(fcx, 2.20 * inch, "AND THE ART OF EMOTIONAL SOVEREIGNTY")

    cov.setFillColor(gold_title)
    cov.setFont("Times-Roman", 15.5)
    cov.drawCentredString(fcx, 1.48 * inch, "P R I M A L   P S Y C H E")

    bcx = bleed + tw / 2
    cov.setStrokeColor(colors.Color(178/255, 154/255, 102/255, alpha=0.45))
    cov.setLineWidth(1.0)
    cov.rect(bleed + 0.45 * inch, bleed + 0.45 * inch, tw - 0.90 * inch, 9.0 * inch - 0.90 * inch)

    cov.setFillColor(gold_title)
    cov.setFont("Times-Roman", 16)
    cov.drawCentredString(bcx, 7.50 * inch, "COMMAND YOUR INNER GRAVITY")

    cov.setFillColor(colors.Color(215/255, 212/255, 202/255))
    cov.setFont("Times-Roman", 10.5)
    blines = [
        "Most people try to influence the world by wearing a louder mask.",
        "True magnetism begins when you integrate the shadow beneath it.",
        "",
        "Inside this illustrated tactical guide, you will discover:",
        "• How to integrate repressed traits into unshakeable presence",
        "• Why calibrated attention creates natural polarity and intrigue",
        "• How to neutralize covert guilt loops and emotional framing",
        "• The 10 Shadow Laws & Real-World Tactical Playbooks"
    ]
    by = 6.90 * inch
    for ln in blines:
        cov.drawCentredString(bcx, by, ln)
        by -= 0.28 * inch

    cov.setFillColor(gold_muted)
    cov.setFont("Times-Roman", 10)
    cov.drawCentredString(bcx, 3.85 * inch, "Written by Md Moinul Islam")
    cov.drawCentredString(bcx, 3.62 * inch, "PRIMAL PSYCHE")
    cov.save()

build_interior("output/The_Magnetic_Shadow_Paperback_Interior_40p.pdf")
build_cover("output/The_Magnetic_Shadow_Paperback_Cover_40p.pdf", 40)
print("Safe-Margin 40-Page Edition generated successfully!")
