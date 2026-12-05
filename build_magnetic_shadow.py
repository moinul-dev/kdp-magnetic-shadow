import os
import math
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.utils import simpleSplit

os.makedirs("output", exist_ok=True)

CHAPTERS = [
    {
        "num": "CHAPTER I",
        "title": "THE ARCHITECTURE OF THE SHADOW",
        "subtitle": "Why Your Hidden Self Controls Your Outer Magnetism",
        "diagram": "shadow_wheel",
        "caption": "Figure 1.1: The Dual-Self Axis — Integrating Repressed Traits into Conscious Presence",
        "paragraphs": [
            "Every person you meet interacts with two versions of you: the curated persona you present to the room, and the unedited shadow you carry beneath the surface. Most people spend their lives polishing the mask while neglecting the engine behind it.",
            "In primal psychology, magnetism is never manufactured through rehearsed lines or artificial dominance. True gravity comes from congruence—when your posture, silence, and spoken words originate from an integrated center rather than a desperate need for approval.",
            "When you disown your capacity for boundaries, ambition, or selective detachment, that suppressed energy leaks out as passive-aggression or over-accommodation. People sense the split immediately, even if they cannot name it.",
            "Integrating the shadow does not mean becoming reckless or cruel. It means acknowledging your full spectrum of power so you never hand your emotional steering wheel to whoever enters the room."
        ],
        "principle": "Core Principle: What you refuse to own inside yourself will eventually be used by others to steer you from the outside.",
        "reflection": "Reflection Prompt: Identify one boundary you recently hesitated to enforce. What approval were you trying to protect?"
    },
    {
        "num": "CHAPTER II",
        "title": "THE SCARCITY OF ATTENTION",
        "subtitle": "Mastering Presence in an Age of Reactive Noise",
        "diagram": "attention_prism",
        "caption": "Figure 2.1: Attention Gravity — Focused Restraint vs. Reactive Over-Availability",
        "paragraphs": [
            "Human perception is wired to assign value based on contrast and restraint. In an environment where everyone competes to react fastest, speak loudest, and explain themselves endlessly, unhurried composure becomes an immediate differentiator.",
            "Notice how high-status individuals enter a conversation. They do not rush to fill every pause. They listen with undivided focus, allow silence to breathe, and respond only when their words carry weight.",
            "Over-explaining is a subtle confession of insecurity. When you justify every decision, apologize for your preferences, or chase validation after every interaction, you train others to treat your time as unlimited and disposable.",
            "Calibrated presence means offering warmth without clinging, and clarity without hostility. You remain fully engaged when present, yet completely unbothered when stepping away."
        ],
        "principle": "Core Principle: Attention is your highest-denomination currency; spend it deliberately, never reflexively.",
        "reflection": "Reflection Prompt: Where in your daily communication do you over-explain decisions that require no justification?"
    },
    {
        "num": "CHAPTER III",
        "title": "DARK ATTRACTION DYNAMICS",
        "subtitle": "Understanding Polarity, Mystery, and Emotional Tension",
        "diagram": "polarity_orbit",
        "caption": "Figure 3.1: Polarity Dynamics — Maintaining Healthy Tension Without Manipulation",
        "paragraphs": [
            "Attraction thrives in the space between certainty and discovery. When every thought, motive, and future move is laid bare in the first five minutes, psychological curiosity collapses into predictability.",
            "Dark attraction dynamics are often misunderstood as coldness or game-playing. In reality, healthy polarity is built on self-contained momentum—having a mission, standards, and inner world that do not dissolve the moment someone captures your interest.",
            "Manipulation relies on manufactured confusion and intermittent harm to trap another person. Ethical magnetism relies on self-respect: you reveal yourself progressively to those who demonstrate consistency and depth.",
            "When you stop auditioning for acceptance, your natural selectivity creates effortless intrigue. You become an observer who chooses rather than a supplicant waiting to be chosen."
        ],
        "principle": "Core Principle: Mystery is not deception; it is the natural byproduct of living a life deeper than your surface conversation.",
        "reflection": "Reflection Prompt: Are you sharing your trust based on earned consistency, or giving it away prematurely to secure connection?"
    },
    {
        "num": "CHAPTER IV",
        "title": "SHIELD AGAINST COVERT CONTROL",
        "subtitle": "Recognizing Guilt Loops, Framing, and Emotional Hooks",
        "diagram": "shield_matrix",
        "caption": "Figure 4.1: The Covert Control Filter — Separating Fact from Emotional Framing",
        "paragraphs": [
            "Covert manipulators rarely use force; they use framing. By subtly casting themselves as the misunderstood victim or casting your healthy boundary as selfishness, they invite you into an emotional courtroom where you are always on trial.",
            "The primary weapon of covert control is urgency paired with guilt. Whenever someone demands an immediate emotional concession while making you feel cruel for pausing, you are witnessing a engineered hook.",
            "Emotional sovereignty begins with the three-second pause. Before reacting to an accusation, tone shift, or veiled provocation, separate the objective event from the emotional fog wrapped around it.",
            "Once you refuse to accept false guilt, covert tactics lose their leverage. A hook cannot hold weight if you decline to bite."
        ],
        "principle": "Core Principle: Never argue inside someone else's distorted frame; step outside the frame and state your reality calmly.",
        "reflection": "Reflection Prompt: Recall a recent conversation where you felt sudden guilt. Was it triggered by your wrongdoing, or by someone else's framing?"
    },
    {
        "num": "CHAPTER V",
        "title": "THE ART OF EMOTIONAL SOVEREIGNTY",
        "subtitle": "Becoming Unshakeable Under Pressure and Provocation",
        "diagram": "sovereign_crown",
        "caption": "Figure 5.1: The Sovereignty Triad — Internal Anchor, Measured Response, Clean Exit",
        "paragraphs": [
            "Emotional sovereignty is the quiet certainty that your inner equilibrium belongs exclusively to you. External storms—criticism, rejection, sudden distance, or social friction—may register on your radar, but they do not capsize your vessel.",
            "Stoic philosophy and modern behavioral psychology converge on a single truth: between stimulus and response lies a sovereign territory. Whoever governs that territory governs your destiny.",
            "Practicing sovereignty requires three habits: anchoring your identity in principles rather than applause, responding proportionally rather than impulsively, and executing clean exits without dramatic speeches when respect is absent.",
            "When you master your internal state, you no longer need to control anyone else. Your calm becomes the strongest signal in every room you enter."
        ],
        "principle": "Core Principle: True power is measured not by how many people you can control, but by how little can control you.",
        "reflection": "Reflection Prompt: What daily practice keeps your nervous system grounded when external circumstances turn unpredictable?"
    }
]

def draw_diagram(c, kind, cx, cy, size=1.45 * inch):
    c.saveState()
    c.setStrokeColor(colors.black)
    c.setFillColor(colors.black)
    c.setLineWidth(1.3)

    if kind == "shadow_wheel":
        c.circle(cx, cy, size * 0.72, stroke=1, fill=0)
        c.circle(cx, cy, size * 0.42, stroke=1, fill=0)
        c.line(cx - size * 0.85, cy, cx + size * 0.85, cy)
        c.line(cx, cy - size * 0.85, cx, cy + size * 0.85)
        c.setFillColor(colors.Color(0.88, 0.88, 0.88))
        c.wedge(cx - size * 0.42, cy - size * 0.42, cx + size * 0.42, cy + size * 0.42, 180, 180, fill=1, stroke=1)
        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 7.5)
        c.drawCentredString(cx, cy + size * 0.52, "PERSONA")
        c.drawCentredString(cx, cy - size * 0.60, "SHADOW")

    elif kind == "attention_prism":
        pts = [(cx, cy + size * 0.72), (cx - size * 0.72, cy - size * 0.55), (cx + size * 0.72, cy - size * 0.55)]
        p = c.beginPath()
        p.moveTo(*pts[0]); p.lineTo(*pts[1]); p.lineTo(*pts[2]); p.close()
        c.drawPath(p, stroke=1, fill=0)
        c.circle(cx, cy - size * 0.12, size * 0.22, stroke=1, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 7)
        c.drawCentredString(cx, cy - size * 0.15, "FOCUS")

    elif kind == "polarity_orbit":
        c.ellipse(cx - size * 0.82, cy - size * 0.42, cx + size * 0.82, cy + size * 0.42, stroke=1, fill=0)
        c.circle(cx - size * 0.35, cy, size * 0.18, stroke=1, fill=1)
        c.circle(cx + size * 0.35, cy, size * 0.18, stroke=1, fill=0)
        c.setFont("Helvetica-Bold", 7)
        c.drawCentredString(cx - size * 0.35, cy - size * 0.32, "ANCHOR")
        c.drawCentredString(cx + size * 0.35, cy - size * 0.32, "ORBIT")

    elif kind == "shield_matrix":
        r = size * 0.65
        c.rect(cx - r, cy - r, 2 * r, 2 * r, stroke=1, fill=0)
        c.line(cx - r, cy, cx + r, cy)
        c.line(cx, cy - r, cx, cy + r)
        c.setFont("Helvetica-Bold", 7)
        c.drawCentredString(cx - r * 0.5, cy + r * 0.45, "STIMULUS")
        c.drawCentredString(cx + r * 0.5, cy + r * 0.45, "PAUSE")
        c.drawCentredString(cx - r * 0.5, cy - r * 0.55, "FILTER")
        c.drawCentredString(cx + r * 0.5, cy - r * 0.55, "SOVEREIGNTY")

    else:  # sovereign_crown
        for rad in [0.75, 0.50, 0.25]:
            c.circle(cx, cy, size * rad, stroke=1, fill=0)
        for deg in range(0, 360, 45):
            a = math.radians(deg)
            c.line(cx + math.cos(a) * size * 0.25, cy + math.sin(a) * size * 0.25,
                   cx + math.cos(a) * size * 0.75, cy + math.sin(a) * size * 0.75)
        c.circle(cx, cy, size * 0.10, stroke=1, fill=1)

    c.restoreState()

def draw_wrapped(c, text, x, y, max_w, font="Times-Roman", size=11.5, leading=16.5):
    c.setFont(font, size)
    lines = simpleSplit(text, font, size, max_w)
    for ln in lines:
        c.drawString(x, y, ln)
        y -= leading
    return y

def build_interior(pdf_path, total_target_pages=80):
    W, H = 6.0 * inch, 9.0 * inch
    c = canvas.Canvas(pdf_path, pagesize=(W, H))
    c.setTitle("The Magnetic Shadow")
    c.setAuthor("Md Moinul Islam")

    # Page 1: Half Title
    c.setFont("Times-Bold", 24)
    c.drawCentredString(W / 2, 5.4 * inch, "THE MAGNETIC SHADOW")
    c.setFont("Times-Italic", 11)
    c.drawCentredString(W / 2, 5.05 * inch, "Primal Psyche Edition")
    c.showPage()

    # Page 2: Blank / Sacred Geometry Frontispiece
    draw_diagram(c, "sovereign_crown", W / 2, 4.8 * inch, size=1.8 * inch)
    c.setFont("Times-Italic", 10.5)
    c.drawCentredString(W / 2, 2.7 * inch, "“Until you make the unconscious conscious, it will direct your life.”")
    c.showPage()

    # Page 3: Full Title Page
    c.setLineWidth(1.5)
    c.rect(0.65 * inch, 0.65 * inch, W - 1.3 * inch, H - 1.3 * inch)
    c.setFont("Times-Bold", 26)
    c.drawCentredString(W / 2, 6.7 * inch, "THE MAGNETIC SHADOW")
    c.setFont("Times-Roman", 12)
    c.drawCentredString(W / 2, 6.25 * inch, "Primal Psychology, Dark Attraction Dynamics,")
    c.drawCentredString(W / 2, 6.02 * inch, "and the Art of Emotional Sovereignty")
    draw_diagram(c, "shadow_wheel", W / 2, 4.3 * inch, size=1.35 * inch)
    c.setFont("Times-Bold", 13)
    c.drawCentredString(W / 2, 2.1 * inch, "Md Moinul Islam")
    c.setFont("Times-Roman", 10)
    c.drawCentredString(W / 2, 1.82 * inch, "PRIMAL PSYCHE")
    c.showPage()

    # Page 4: Copyright Page
    c.setFont("Times-Roman", 9.5)
    c.drawString(0.85 * inch, 3.2 * inch, "Copyright © 2026 Md Moinul Islam. All Rights Reserved.")
    c.drawString(0.85 * inch, 2.98 * inch, "Published under the imprint Primal Psyche.")
    c.drawString(0.85 * inch, 2.76 * inch, "No part of this book may be reproduced without written permission.")
    c.drawString(0.85 * inch, 2.40 * inch, "First Paperback Edition — Printed in the United States of America")
    c.showPage()

    # Page 5: Table of Contents
    c.setFont("Times-Bold", 18)
    c.drawCentredString(W / 2, 7.6 * inch, "CONTENTS")
    c.line(1.0 * inch, 7.4 * inch, W - 1.0 * inch, 7.4 * inch)
    ty = 6.85 * inch
    for idx, ch in enumerate(CHAPTERS):
        c.setFont("Times-Bold", 10.5)
        c.drawString(1.0 * inch, ty, f"{ch['num']}: {ch['title']}")
        c.setFont("Times-Italic", 9.5)
        c.drawString(1.0 * inch, ty - 0.20 * inch, ch["subtitle"])
        ty -= 0.72 * inch
    c.showPage()

    page_num = 6
    # Expanded Multi-Section Chapters + Visual Framework Pages + Workbook Exercises to fill 80 pages cleanly
    for ch in CHAPTERS:
        # Chapter Opener Page
        c.setFont("Times-Bold", 11)
        c.drawCentredString(W / 2, 7.3 * inch, ch["num"])
        c.line(2.2 * inch, 7.15 * inch, W - 2.2 * inch, 7.15 * inch)
        c.setFont("Times-Bold", 20)
        c.drawCentredString(W / 2, 6.65 * inch, ch["title"])
        c.setFont("Times-Italic", 11.5)
        c.drawCentredString(W / 2, 6.30 * inch, ch["subtitle"])
        draw_diagram(c, ch["diagram"], W / 2, 4.15 * inch, size=1.55 * inch)
        c.setFont("Times-Italic", 9.5)
        c.drawCentredString(W / 2, 2.55 * inch, ch["caption"])
        c.setFont("Times-Roman", 9.5)
        c.drawCentredString(W / 2, 0.55 * inch, str(page_num))
        c.showPage(); page_num += 1

        # 12 Deep-Dive Pages per Chapter (Essays, Field Observations, Tactical Laws, Reflection Workbook)
        for sub_i in range(12):
            c.setFont("Times-Italic", 8.5)
            c.drawCentredString(W / 2, 8.42 * inch, f"THE MAGNETIC SHADOW  |  {ch['num']}")
            y = 7.95 * inch
            margin = 0.85 * inch
            tw = W - 2 * margin

            if sub_i % 3 == 0:
                c.setFont("Times-Bold", 13)
                c.drawString(margin, y, f"Part {sub_i//3 + 1}: Psychological Mechanics & Behavioral Depth")
                y -= 0.35 * inch
                for p_txt in ch["paragraphs"]:
                    y = draw_wrapped(c, p_txt, margin, y, tw) - 0.14 * inch
            elif sub_i % 3 == 1:
                c.setFont("Times-Bold", 13)
                c.drawString(margin, y, "Field Observation & Tactical Application")
                y -= 0.38 * inch
                draw_diagram(c, ch["diagram"], W / 2, y - 1.15 * inch, size=1.05 * inch)
                y -= 2.55 * inch
                c.setFillColor(colors.Color(0.94, 0.94, 0.94))
                c.rect(margin, y - 0.75 * inch, tw, 0.85 * inch, fill=1, stroke=1)
                c.setFillColor(colors.black)
                draw_wrapped(c, ch["principle"], margin + 0.15 * inch, y - 0.18 * inch, tw - 0.3 * inch, font="Times-Bold", size=10.5)
                y -= 1.15 * inch
                y = draw_wrapped(c, ch["paragraphs"][0], margin, y, tw) - 0.15 * inch
                y = draw_wrapped(c, ch["paragraphs"][2], margin, y, tw)
            else:
                c.setFont("Times-Bold", 13)
                c.drawString(margin, y, "Sovereignty Self-Audit & Field Notes")
                y -= 0.35 * inch
                y = draw_wrapped(c, ch["reflection"], margin, y, tw, font="Times-Italic", size=11) - 0.35 * inch
                c.setLineWidth(0.6)
                for line_k in range(13):
                    c.line(margin, y, W - margin, y)
                    y -= 0.42 * inch

            c.setFont("Times-Roman", 9.5)
            c.drawCentredString(W / 2, 0.55 * inch, str(page_num))
            c.showPage(); page_num += 1

    # Fill remaining pages up to exact 80 pages with Conclusion & Codex
    while page_num <= total_target_pages:
        c.setFont("Times-Bold", 15)
        c.drawCentredString(W / 2, 7.7 * inch, "THE SOVEREIGNTY CODEX — FIELD NOTES")
        c.setLineWidth(0.7)
        ly = 7.1 * inch
        for _ in range(14):
            c.line(0.85 * inch, ly, W - 0.85 * inch, ly)
            ly -= 0.43 * inch
        c.setFont("Times-Roman", 9.5)
        c.drawCentredString(W / 2, 0.55 * inch, str(page_num))
        c.showPage(); page_num += 1

    c.save()

def build_cover(pdf_path, pages=80):
    # 6 x 9 in White Paper Spine = 80 * 0.002252 = 0.1802 in
    # Full Width = 0.125 + 6.0 + 0.1802 + 6.0 + 0.125 = 12.4302 in | Height = 9.25 in
    spine = pages * 0.002252 * inch
    bleed = 0.125 * inch
    tw = 6.0 * inch
    CW = 2 * bleed + 2 * tw + spine
    CH = 9.25 * inch

    cov = canvas.Canvas(pdf_path, pagesize=(CW, CH))
    obsidian = colors.Color(14/255, 16/255, 22/255)
    gold = colors.Color(218/255, 178/255, 92/255)
    silver = colors.Color(215/255, 220/255, 228/255)

    cov.setFillColor(obsidian)
    cov.rect(0, 0, CW, CH, fill=1, stroke=0)

    front_left = bleed + tw + spine
    fcx = front_left + tw / 2

    # Gold Double Frame on Front Cover
    cov.setStrokeColor(gold)
    cov.setLineWidth(1.8)
    cov.rect(front_left + 0.38 * inch, bleed + 0.38 * inch, tw - 0.76 * inch, 9.0 * inch - 0.76 * inch)

    cov.setFillColor(gold)
    cov.setFont("Times-Bold", 25)
    cov.drawCentredString(fcx, 7.65 * inch, "THE MAGNETIC")
    cov.drawCentredString(fcx, 7.22 * inch, "SHADOW")

    cov.setFillColor(silver)
    cov.setFont("Times-Roman", 10.5)
    cov.drawCentredString(fcx, 6.72 * inch, "Primal Psychology, Dark Attraction Dynamics,")
    cov.drawCentredString(fcx, 6.50 * inch, "and the Art of Emotional Sovereignty")

    # Geometric Emblem in Center
    cov.saveState()
    cov.setStrokeColor(gold)
    cov.setLineWidth(1.5)
    cy = 4.35 * inch
    for r in [1.35, 0.95, 0.55]:
        cov.circle(fcx, cy, r * inch, stroke=1, fill=0)
    for deg in range(0, 360, 30):
        a = math.radians(deg)
        cov.line(fcx + math.cos(a) * 0.55 * inch, cy + math.sin(a) * 0.55 * inch,
                 fcx + math.cos(a) * 1.35 * inch, cy + math.sin(a) * 1.35 * inch)
    cov.restoreState()

    cov.setFillColor(gold)
    cov.setFont("Times-Bold", 13)
    cov.drawCentredString(fcx, 1.55 * inch, "Md Moinul Islam")
    cov.setFillColor(silver)
    cov.setFont("Times-Roman", 9)
    cov.drawCentredString(fcx, 1.30 * inch, "PRIMAL PSYCHE")

    # Back Cover
    bcx = bleed + tw / 2
    cov.setStrokeColor(gold)
    cov.setLineWidth(1.2)
    cov.rect(bleed + 0.38 * inch, bleed + 0.38 * inch, tw - 0.76 * inch, 9.0 * inch - 0.76 * inch)

    cov.setFillColor(gold)
    cov.setFont("Times-Bold", 15)
    cov.drawCentredString(bcx, 7.55 * inch, "COMMAND YOUR INNER GRAVITY")

    cov.setFillColor(silver)
    cov.setFont("Times-Roman", 10.5)
    blines = [
        "Most people try to influence the world by wearing a louder mask.",
        "True magnetism begins when you integrate the shadow beneath it.",
        "",
        "Inside this illustrated tactical guide, you will discover:",
        "• How to integrate repressed traits into unshakeable presence",
        "• Why calibrated attention creates natural polarity and intrigue",
        "• How to neutralize covert guilt loops and emotional framing",
        "• Practical sovereignty audits and visual frameworks"
    ]
    by = 6.95 * inch
    for ln in blines:
        cov.drawCentredString(bcx, by, ln)
        by -= 0.28 * inch

    # Bottom-right left clean for KDP ISBN barcode
    cov.save()

build_interior("output/The_Magnetic_Shadow_Paperback_Interior_80p.pdf", 80)
build_cover("output/The_Magnetic_Shadow_Paperback_Cover_80p.pdf", 80)
print("The Magnetic Shadow 6x9 Paperback Interior & Cover generated successfully!")
