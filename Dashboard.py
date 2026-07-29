import streamlit as st
import plotly.express as px
from model_utils import load_data
from labels import apply_display_labels, BLOOD_PRESSURE_CATEGORY_ORDER, HEART_DISEASE_COLORS

st.set_page_config(page_title="Heart Disease Dashboard", page_icon="📊", layout="wide")

df = load_data()
display_df = apply_display_labels(df)

# ---- Header row: title on the left, slicers on the top right ----
header_left, header_right1, header_right2 = st.columns([2.2, 1, 1])

with header_left:
    st.markdown("### 📊 Heart Disease Risk Dashboard")
    st.caption("Key predictors of heart disease in this dataset")

with header_right1:
    age_range = st.slider(
        "Age",
        int(df.Age.min()), int(df.Age.max()),
        (int(df.Age.min()), int(df.Age.max())),
    )

with header_right2:
    sex_filter = st.multiselect(
        "Sex",
        options=display_df.Sex.unique().tolist(),
        default=display_df.Sex.unique().tolist(),
    )

filtered = display_df[
    (display_df.Age.between(*age_range)) & (display_df.Sex.isin(sex_filter))
]

st.divider()

# ---- KPI row ----
disease_rate = (filtered.HeartDisease == "Heart Disease").mean() if len(filtered) else 0
k1, k2, k3 = st.columns(3)
k1.metric("Patients Shown", len(filtered))
k2.metric("Heart Disease Rate", f"{disease_rate*100:.1f}%")
k3.metric("Average Age", f"{filtered.Age.mean():.1f}" if len(filtered) else "—")

st.markdown("")

CHART_HEIGHT = 270


def pct_by_category(data, cat_col):
    counts = data.groupby([cat_col, "HeartDisease"]).size().reset_index(name="count")
    counts["percent"] = counts.groupby(cat_col)["count"].transform(lambda x: x / x.sum() * 100)
    counts["percent_label"] = counts["percent"].round(2).astype(int).astype(str) + "%"
    return counts


# ---- Row 1: Chest Pain Type & ST Slope (horizontal) ----
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.markdown("**Chest Pain Type**")
    data = pct_by_category(filtered, "ChestPainType")
    fig = px.bar(
        data, y="ChestPainType", x="percent", color="HeartDisease", barmode="group",
        orientation="h", text="percent_label",
        labels={"percent": "", "ChestPainType": "", "HeartDisease": ""},
        color_discrete_map=HEART_DISEASE_COLORS,
        category_orders={"HeartDisease": ["No Heart Disease", "Heart Disease"]},
    )
    fig.update_layout(height=CHART_HEIGHT, margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation="h", yanchor="bottom", y=1.02))
    fig.update_xaxes(visible=False)
    fig.update_traces(textposition="outside", textfont_size=12)
    st.plotly_chart(fig, use_container_width=True)

with row1_col2:
    st.markdown("**Heart Signal Slope During Exercise (ST Slope)**")
    data = pct_by_category(filtered, "ST_Slope")
    fig = px.bar(
        data, y="ST_Slope", x="percent", color="HeartDisease", barmode="group",
        orientation="h", text="percent_label",
        labels={"percent": "", "ST_Slope": "", "HeartDisease": ""},
        color_discrete_map=HEART_DISEASE_COLORS,
        category_orders={"HeartDisease": ["No Heart Disease", "Heart Disease"]},
    )
    fig.update_layout(height=CHART_HEIGHT, margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation="h", yanchor="bottom", y=1.02))
    fig.update_xaxes(visible=False)
    fig.update_traces(textposition="outside", textfont_size=12)
    st.plotly_chart(fig, use_container_width=True)

# ---- Row 2: Exercise Angina & Fasting Blood Sugar (vertical column charts) ----
row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.markdown("**Chest Pain During Exercise (Exercise Angina)**")
    data = pct_by_category(filtered, "ExerciseAngina")
    fig = px.bar(
        data, x="ExerciseAngina", y="percent", color="HeartDisease", barmode="group",
        text="percent_label",
        labels={"percent": "", "ExerciseAngina": "", "HeartDisease": ""},
        color_discrete_map=HEART_DISEASE_COLORS,
        category_orders={"HeartDisease": ["No Heart Disease", "Heart Disease"]},
    )
    fig.update_layout(height=CHART_HEIGHT, margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation="h", yanchor="bottom", y=1.02))
    fig.update_yaxes(visible=False)
    fig.update_traces(textposition="outside", textfont_size=12)
    st.plotly_chart(fig, use_container_width=True)

with row2_col2:
    st.markdown("**Fasting Blood Sugar**")
    data = pct_by_category(filtered, "FastingBS_Label")
    fig = px.bar(
        data, x="FastingBS_Label", y="percent", color="HeartDisease", barmode="group",
        text="percent_label",
        labels={"percent": "", "FastingBS_Label": "", "HeartDisease": ""},
        color_discrete_map=HEART_DISEASE_COLORS,
        category_orders={
            "HeartDisease": ["No Heart Disease", "Heart Disease"],
            "FastingBS_Label": ["Normal", "Pre-diabetic / Diabetic"],
        },
    )
    fig.update_layout(height=CHART_HEIGHT, margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation="h", yanchor="bottom", y=1.02))
    fig.update_yaxes(visible=False)
    fig.update_traces(textposition="outside", textfont_size=12)
    st.plotly_chart(fig, use_container_width=True)

# ---- Row 3: Oldpeak (box plot) & Resting Blood Pressure category (horizontal bar) ----
row3_col1, row3_col2 = st.columns(2)

with row3_col1:
    st.markdown("**Heart Strain Score (Oldpeak)**")
    fig = px.box(
        filtered, x="HeartDisease", y="Oldpeak", color="HeartDisease",
        labels={"HeartDisease": "", "Oldpeak": ""},
        color_discrete_map=HEART_DISEASE_COLORS,
        category_orders={"HeartDisease": ["No Heart Disease", "Heart Disease"]},
    )
    fig.update_layout(height=CHART_HEIGHT, margin=dict(l=10, r=10, t=10, b=10), showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

with row3_col2:
    st.markdown("**Resting Blood Pressure**")
    data = pct_by_category(filtered, "BloodPressureCategory")
    fig = px.bar(
        data, y="BloodPressureCategory", x="percent", color="HeartDisease", barmode="group",
        orientation="h", text="percent_label",
        labels={"percent": "", "BloodPressureCategory": "", "HeartDisease": ""},
        color_discrete_map=HEART_DISEASE_COLORS,
        category_orders={
            "HeartDisease": ["No Heart Disease", "Heart Disease"],
            "BloodPressureCategory": BLOOD_PRESSURE_CATEGORY_ORDER,
        },
    )
    fig.update_layout(height=CHART_HEIGHT, margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation="h", yanchor="bottom", y=1.02))
    fig.update_xaxes(visible=False)
    fig.update_traces(textposition="outside", textfont_size=12)
    st.plotly_chart(fig, use_container_width=True)

st.caption(
    "Note: 'No Chest Pain' having a high heart disease rate seems surprising at first — "
    "but heart disease can progress silently, without obvious chest pain. This is actually "
    "one of the more dangerous patterns clinically, since patients don't get an early warning sign."
)

st.sidebar.info("Use the **Predict** page (left) to try the model on a hypothetical patient.")
