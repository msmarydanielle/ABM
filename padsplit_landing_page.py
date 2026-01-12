import streamlit as st
from PIL import Image

# ---- PAGE SETUP ----
st.set_page_config(page_title="Danielle Raschke | PadSplit Growth Systems", layout="centered")

# ---- CUSTOM STYLES ----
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

# ---- HERO SECTION ----
st.title("PadSplit: Growth Starts with Trust")
st.markdown('<div class="accent-line"></div>', unsafe_allow_html=True)
st.subheader("A Systems-Driven Approach to Member Growth and Retention")

st.markdown("""
<div class='section'>

### Why This Page

I’ve followed PadSplit for years because your mission—expanding access to affordable housing through shared living—aligns directly with the kind of work I care about most: building systems that create opportunity and stability at scale.

My background is in Customer Success and operational leadership. I specialize in designing workflows, playbooks, and data systems that make adoption, retention, and trust measurable. I believe PadSplit’s next stage of growth depends on the same foundation: clarity, consistency, and value visibility.
</div>

<div class='section'>
<h3>My Foundation</h3>
<div class='accent-line'></div>

I grew up in my dad’s automotive shop—a true B2C business where reputation and follow-through were the only marketing that mattered. His philosophy was simple: earn trust, do the right thing, and customers will come back and bring others with them. That approach to loyalty shaped how I think about growth and why I built my career in Customer Success.

I bought my first house at 18, became a licensed Realtor at 19, and purchased my first investment property at 21. Real estate and housing systems have been a constant throughline ever since—working across property management, accounting, and utilities submetering for multifamily properties. Those roles deepened my understanding of what stable housing requires behind the scenes: operational discipline, trust, and clarity.
</div>

<div class='section'>
<h3>What Drew Me to PadSplit</h3>
<div class='accent-line'></div>

What first intrigued me about PadSplit was the creativity of the <span class='highlight'>Association Membership Agreement framework</span>—a simple but powerful structure that made the model both legally viable and scalable. It’s a perfect example of systems thinking applied to a social problem. That’s how I approach my own work: solving complex, human-centered challenges with operational innovation.

PadSplit’s mission resonates because it’s not just about affordable housing—it’s about <em>engineering trust at scale.</em> I’ve been looking for a role where I can contribute meaningfully while continuing to expand my expertise in growth and marketplace dynamics. This opportunity connects both.
</div>

<div class='section'>
<h3>Systems I’ve Built</h3>
<div class='accent-line'></div>

**Retention Intelligence Engine**  
Built an integrated retention dashboard combining churn signals, escalation data, and customer sentiment—reducing reactive churn by 60% and creating predictable renewal models.

**Adoption Loops & Workflow Design**  
Automated key onboarding actions, creating structured habit loops that increased adoption by 79%.

**AI Coaching & Risk Detection**  
Developed an AI-powered meeting coach trained on escalation paths and playbooks to identify risk and expansion opportunities in real time.

**Knowledge Governance System**  
Defined metric ownership, created single-source-of-truth dashboards, and aligned success metrics to customer outcomes.
</div>

<div class='section'>
<h3>PadSplit Pathways & Positive Churn Framework</h3>
<div class='accent-line'></div>

PadSplit’s mission is to provide affordable housing <em>and dignity</em>. The next step is extending that dignity into <em>mobility and opportunity</em>.

#### The Idea: PadSplit Pathways
Partner with <span class='highlight'>local colleges, trade schools, and employers</span> to host upskilling workshops and job fairs for members. These events would strengthen member stability and expand PadSplit’s brand trust.

- **Workforce partnerships:** Collaborate with local employers in logistics, healthcare, and service industries.  
- **Education access:** Partner with community colleges and trade programs to host free or low-cost classes for members.  
- **Community visibility:** Turn these gatherings into authentic UGC—member-led stories, video testimonials, and social content.

#### Positive Churn: Redefining Retention
Not all churn is bad. Some members “graduate” by achieving financial independence, buying homes, or becoming PadSplit hosts themselves.

- Track and celebrate <span class='highlight'>positive churn</span> as a core impact metric.  
- Showcase success stories to prove PadSplit’s mission impact.  
- Turn member advancement into community growth and PR momentum.

> Opportunity → Stability → Retention → Referrals → Growth
</div>

<div class='section'>
<h3>First 90 Days</h3>
<div class='accent-line'></div>

**Days 1–30:** Map current member journey data and align on a single source of truth for engagement and retention.  
**Days 31–60:** Design adoption and engagement loops tied to measurable metrics. Launch pilot community events for early member UGC.  
**Days 61–90:** Operationalize feedback systems, integrate retention insights into growth metrics, and refine the Positive Churn framework.
</div>

<div class='section'>
<h3>Close & Contact</h3>
<div class='accent-line'></div>

PadSplit’s mission combines impact and innovation in a way few companies achieve. I’d love to help strengthen that foundation—by building the systems that make trust scalable and outcomes measurable.

**Danielle Raschke**  
[LinkedIn](https://linkedin.com/in/danielleraschke)  
📧 ms.mary.danielle@gmail.com  
</div>
""", unsafe_allow_html=True)

# ---- CTA ----
if st.button("Connect with Danielle"):
    st.markdown("[Send an Email](mailto:ms.mary.danielle@gmail.com)")
