import streamlit as st
import plotly.express as px
from model_utils import load_data
from labels import (
    apply_display_labels,
    HEART_DISEASE_COLORS,
    NUMERIC_FEATURE_LABELS,
    CATEGORICAL_FEATURE_LABELS,
)

st.set_page_config(page_title="Heart Disease Explorer", page_icon="📊", layout="wide")

st.title("📊 Exploring the Data: What's Associated with Heart Disease?")
st.write(
    "This dashboard explores patterns in a dataset of patients evaluated for heart disease. "
    "Use the filters on the left to narrow down the group you're looking at."
)

df = load_data()
display_df = apply_display_labels(df)

# ---- Sidebar filters ----
st.sidebar.header("Filters")
age_range = st.sidebar.slider(
    "Age range", int(df.Age.min()), int(df.Age.max()),
    (int(df.Age.min()), int(df.Age.max())),
)
sex_filter = st.sidebar.multiselect(
    "Sex",
    options=display_df.Sex.unique().tolist(),
    default=display_df.Sex.unique().tolist(),
)

filtered = display_df[
    (display_df.Age.between(*age_range)) & (display_df.Sex.isin(sex_filter))
]

st.caption(f"Showing {len(filtered)} of {len(display_df)} patients based on current filters.")

# ---- Top-level metrics ----
disease_rate = (filtered.HeartDisease == "Heart Disease").mean()
c1, c2, c3 = st.columns(3)
c1.metric("Patients shown", len(filtered))
c2.metric("Heart disease rate", f"{disease_rate*100:.1f}%")
c3.metric("Average age", f"{filtered.Age.mean():.1f}")

st.divider()

# ---- Categorical breakdowns ----
st.subheader("Heart disease comparison by patient characteristic")
cat_col = st.selectbox(
    "Choose a characteristic to break down by",
    options=list(CATEGORICAL_FEATURE_LABELS.keys()),
    format_func=lambda c: CATEGORICAL_FEATURE_LABELS[c],
)

counts_by_cat = (
    filtered.groupby([cat_col, "HeartDisease"])
    .size()
    .reset_index(name="count")
)
counts_by_cat["percent"] = (
    counts_by_cat.groupby(cat_col)["count"].transform(lambda x: x / x.sum() * 100)
)
fig_cat = px.bar(
    counts_by_cat, x=cat_col, y="percent", color="HeartDisease",
    barmode="group",
    labels={"percent": "% of patients", cat_col: CATEGORICAL_FEATURE_LABELS[cat_col], "HeartDisease": ""},
    title=f"% with vs. without heart disease, by {CATEGORICAL_FEATURE_LABELS[cat_col]}",
    text_auto=".1f",
    color_discrete_map=HEART_DISEASE_COLORS,
    category_orders={"HeartDisease": ["No Heart Disease", "Heart Disease"]},
)
fig_cat.update_yaxes(ticksuffix="%")
st.plotly_chart(fig_cat, use_container_width=True)

if cat_col == "ChestPainType":
    st.caption(
        "Note: 'No Chest Pain' having the highest disease rate seems surprising at first — "
        "but heart disease can progress silently, without obvious chest pain. This is actually "
        "one of the more dangerous patterns clinically, since patients don't get an early warning sign."
    )

st.divider()

# ---- Numeric feature distributions by outcome ----
st.subheader("How measurements differ between patients with and without heart disease")
num_col = st.selectbox(
    "Choose a measurement",
    options=list(NUMERIC_FEATURE_LABELS.keys()),
    format_func=lambda c: NUMERIC_FEATURE_LABELS[c],
)
fig_box = px.box(
    filtered, x="HeartDisease", y=num_col, color="HeartDisease",
    labels={"HeartDisease": "", num_col: NUMERIC_FEATURE_LABELS[num_col]},
    title=f"{NUMERIC_FEATURE_LABELS[num_col]} — with vs. without heart disease",
    color_discrete_map=HEART_DISEASE_COLORS,
    category_orders={"HeartDisease": ["No Heart Disease", "Heart Disease"]},
)
st.plotly_chart(fig_box, use_container_width=True)

with st.expander("View filtered patient data"):
    st.dataframe(filtered, use_container_width=True)

st.sidebar.info("Use the **Predict** page (left) to try the model on a hypothetical patient.")
