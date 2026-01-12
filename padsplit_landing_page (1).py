import streamlit as st
from PIL import Image

# ---- PAGE SETUP ----
st.set_page_config(page_title="Danielle Raschke | PadSplit Growth Systems", layout="centered")

# ---- HEADER IMAGE ----
header_image = Image.open("da30dce8-9574-4669-947f-362db68ddbfc.png")
st.image(header_image, caption="#PadSplit Instagram reach — 1,000+ posts (majority host-focused)")

# ---- STYLES ----
st.markdown(
    """
    <style>
    body {
        background-color: #FFFFFF;
        color: #1a1a1a;
        font-family: 'Inter', sans-serif;
        line-height: 1.6;
    }
    h1, h2, h3, h4 {
        color: #1E1E1E;
        font-weight: 700;
    }
    .accent-line {
        border-top: 4px solid #f9a825;
        width: 60px;
        margin: 20px 0;
    }
    .section {
        margin-bottom: 60px;
    }
    .highlight {
        color: #f9a825;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---- HEADLINE ----
st.title("PadSplit: Engineering Sustainable Growth Through Systems of Trust")
st.markdown('<div class="accent-line"></div>', unsafe_allow_html=True)

st.markdown("""
### Opening Note

I’ll start with the obvious: I haven’t led B2C growth in title. My background is in Customer Success and operational systems—the same disciplines that determine whether growth is sustainable. This page reflects how I diagnose and operate, not a résumé. It’s a preview of how I think about advocacy, community engagement, and measurable value.

---

### What Your Signals Suggest

PadSplit has achieved remarkable scale—**51,000+ members housed across 27 states**—and serves a population that earns roughly $30,000 annually. Organic traffic exceeds **1.3M monthly visits**, and member sentiment on **Trustpilot averages ~4 stars**, with ~89% saying they’d recommend PadSplit.

Still, public social visibility skews host-centric. Searching **#PadSplit** on Instagram shows ~1,000+ posts—most focused on host investment outcomes, not member experiences. That signals a gap between *impact created* and *impact communicated.*

At your current visibility, even a modest 10–15% increase in authentic member UGC could directionally offset acquisition costs and strengthen long-term brand equity.

**ROI:** Increased advocacy = reduced CAC, deeper trust, stronger referral loops.  
**COI:** Without balanced visibility, growth remains paid and host-weighted—limiting trust reach among workforce housing communities.

---

### How I Think About Member Growth and Advocacy

PadSplit’s model isn’t about customer tenure—it’s about *earned advocacy*. The success metric isn’t how long someone stays but whether they’d recommend PadSplit to someone they trust. In this model, growth and reputation are the same system.

That makes **NPS + Positive Churn** the real north star: how many members leave better off and how many amplify that story forward. My focus is on building the workflows, programs, and feedback systems that make that advocacy measurable and repeatable.

---

### Relevant Systems I’ve Built

**Retention Intelligence Engine**  
Built a real-time dashboard combining churn signals, escalation data, and sentiment—reducing reactive churn by 63% and preserving $584K ARR.  
*ROI:* Protected recurring revenue and surfaced expansion readiness.  
*COI:* Without visibility, teams debate risk instead of mitigating it.

**Adoption Loops & Workflow Design**  
Automated onboarding actions into structured habit loops—boosted adoption 79% and created repeatable playbooks.  
*ROI:* Converts onboarding into long-term engagement.  
*COI:* Friction at adoption compounds churn risk.

**AI Coaching & Risk Detection**  
Created an AI meeting coach trained on escalation playbooks—raising rep performance from 65% to 95%.  
*ROI:* Converts intuition into measurable judgment improvement.  
*COI:* Lost opportunities remain undocumented.

**Knowledge Governance System**  
Defined metric ownership, built dashboards, and created a single source of truth for post-sales execution.  
*ROI:* Faster decisions, fewer fire drills.  
*COI:* Leadership blind spots cost time and trust.

---

### PadSplit Pathways & Positive Churn Framework

PadSplit already measures what matters—occupancy, affordability, and access. The next evolution is tracking *mobility outcomes* and *trust advocacy*.

#### Pathways Framework
Partner with **local employers**, **trade schools**, and **community colleges** to host upskilling workshops and job fairs. Pair this with partnerships in **community advocacy organizations** that can amplify visibility.

- **Workforce Partnerships:** Align members with stable, local jobs → reduces payment volatility.  
- **Education Access:** Co-branded “PadSplit Pathways” events create new storytelling and UGC opportunities.  
- **Advocacy Integration:** Partner with housing nonprofits for visibility and credibility.

#### Positive Churn
Track members who *graduate* from PadSplit—those who buy homes, upskill, or become hosts. Their success is your proof of impact.

- **ROI:** Converts social mission into measurable growth and long-term network loyalty.  
- **COI:** Without tracking, PadSplit underreports its own success story.

---

### Leverage: Growth Network Advantage

Through the **Oneday MBA program**, I’ve built direct connections with experts in startup marketing, GTM strategy, and growth experimentation. This network allows me to test, refine, and operationalize new acquisition models quickly—bridging classic customer operations with modern GTM motion.

---

### How This Maps to PadSplit

- Define and govern *member advocacy metrics* (NPS + Positive Churn) as core business KPIs.  
- Launch **PadSplit Pathways** pilot in one metro—measure engagement, retention, and advocacy lift.  
- Operationalize community feedback to surface member insights in real-time.  
- Shift content strategy from host-only to **member trust loops**—building measurable, human UGC.  

---

### Close

PadSplit’s mission combines impact and innovation in a way few companies achieve. The systems are in place—the opportunity now is amplifying trust through advocacy and visibility. I’d love to explore how these ideas could evolve inside your next growth phase.

**Danielle Raschke**  
[LinkedIn](https://linkedin.com/in/danielleraschke)  
📧 ms.mary.danielle@gmail.com  

---
""", unsafe_allow_html=True)

# ---- CTA ----
if st.button("Connect with Danielle"):
    st.markdown("[Send an Email](mailto:ms.mary.danielle@gmail.com)")
