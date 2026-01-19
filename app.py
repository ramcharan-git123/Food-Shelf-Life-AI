import streamlit as st
from rag_engine import load_rag_system

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Food Shelf-Life AI",
    page_icon="🥗",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
html, body, [class*="stApp"] {
    background: linear-gradient(135deg, #e8f5e9, #c8e6c9);
    color: #1b5e20;
    font-family: 'Segoe UI', sans-serif;
}

/* All text white inside dropdowns */
div[data-baseweb="select"] * {
    color: white !important;
}

div[data-baseweb="select"] {
    background-color: #1b5e20 !important;
    border-radius: 10px;
}

ul[role="listbox"] {
    background-color: #0f2f1c !important;
}

li[role="option"] {
    color: white !important;
}

li[role="option"]:hover {
    background-color: #2e7d32 !important;
}

/* Cards */
.card {
    background: #ffffff;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 6px 16px rgba(0,0,0,0.15);
    margin-bottom: 20px;
}

/* Button */
.stButton button {
    background: linear-gradient(135deg, #2e7d32, #43a047) !important;
    color: white !important;
    font-weight: bold;
    border-radius: 12px;
    padding: 12px 22px;
    font-size: 16px;
}

footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("## 🥗 AI-Inspired Food Shelf-Life & Storage Advisor")
st.markdown("Policy-driven decision support aligned with WHO & Government food safety standards")
st.markdown("---")

# ---------------- INPUTS ----------------
st.markdown("### 🧪 Food & Storage Details")

r1 = st.columns(3)
with r1[0]:
    food = st.text_input("🍽 Food Item", "Soup")

with r1[1]:
    climate = st.selectbox("🌡 Climate Condition", ["Hot", "Cold", "Humid", "Dry", "Tropical"])

with r1[2]:
    duration = st.text_input("⏱ Storage Duration", "3 hours")

r2 = st.columns(3)
with r2[0]:
    food_category = st.selectbox("📦 Food Category",
                                 ["Cooked Food", "Dairy", "Bakery", "Raw Food", "Processed Food"])

with r2[1]:
    storage_type = st.selectbox("🧊 Storage Type",
                                ["Room Temperature", "Refrigerated", "Frozen"])

with r2[2]:
    packaging = st.selectbox("📦 Packaging",
                             ["Open", "Covered", "Airtight"])

# ---------------- SHELF LIFE ESTIMATION FUNCTION ----------------
def estimate_shelf_life(food_category, storage_type, climate, packaging):
    base_hours = {
        "Cooked Food": 4,
        "Dairy": 2,
        "Bakery": 24,
        "Raw Food": 12,
        "Processed Food": 48
    }

    life = base_hours.get(food_category, 4)

    # Storage type multiplier
    if storage_type == "Refrigerated":
        life *= 4
    elif storage_type == "Frozen":
        life *= 20

    # Climate penalty
    if climate in ["Hot", "Humid", "Tropical"]:
        life *= 0.6

    # Packaging bonus
    if packaging == "Covered":
        life *= 1.2
    elif packaging == "Airtight":
        life *= 1.5

    return round(life, 1)

# ---------------- RUN BUTTON ----------------
if st.button("🚀 Run Food Safety Assessment"):
    engine = load_rag_system()

    result = engine({
        "food": food,
        "climate": climate,
        "duration": duration
    })

    shelf_life_hours = estimate_shelf_life(
        food_category, storage_type, climate, packaging
    )

    # Risk-based shelf-life message
    if shelf_life_hours < 4:
        shelf_color = "🔴"
        shelf_text = "Very Short Shelf Life"
    elif shelf_life_hours < 12:
        shelf_color = "🟡"
        shelf_text = "Moderate Shelf Life"
    else:
        shelf_color = "🟢"
        shelf_text = "Long Shelf Life"

    st.markdown("---")
    st.markdown("## 🔍 Risk Assessment")

    colA, colB = st.columns([2, 1])

    with colA:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        if result["risk"] == "HIGH":
            st.error("🔴 HIGH RISK – Unsafe storage detected")
        elif result["risk"] == "MEDIUM":
            st.warning("🟡 MEDIUM RISK – Caution advised")
        else:
            st.success("🟢 LOW RISK – Storage within safe limits")

        st.markdown("### 📌 Recommendation")
        st.write(result["recommendation"])

        st.markdown("### ⏳ Shelf-Life Estimation")
        st.info(f"{shelf_color} Estimated Shelf Life: **{shelf_life_hours} hours** ({shelf_text})")

        st.markdown('</div>', unsafe_allow_html=True)

    with colB:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### 🧠 System Insights")
        st.write(f"• Food Category: **{food_category}**")
        st.write(f"• Storage Type: **{storage_type}**")
        st.write(f"• Packaging: **{packaging}**")
        st.write(f"• Climate: **{climate}**")
        st.write("• Engine: **RAG + FAISS + AI Rules**")
        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("<center>© Food Shelf-Life AI | Academic Project</center>", unsafe_allow_html=True)
