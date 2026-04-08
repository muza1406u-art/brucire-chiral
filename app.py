import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Brucine Chiral Analyzer", layout="wide")

st.title("Brucine Chiral Compound Analyzer")
st.write("Python-only web app (no custom HTML/CSS files).")

brucine_data = {
    "name": "Brucine",
    "molecular_formula": "C23H26N2O4",
    "chiral_center_count": 7,
    "rs_configuration": [
        ("C1", "S"),
        ("C5", "R"),
        ("C6", "S"),
        ("C7", "S"),
        ("C9", "R"),
        ("C10", "R"),
        ("C11", "S"),
    ],
}

student = {
    "Name": "Nalla Hari Hara Krishna",
    "Reg No": "RA2511026050036",
    "Department": "CSE-AIML",
    "Section": "A",
}

atoms = pd.DataFrame(
    [
        ("C1", "C", 0.0, 0.0, 0.0, "S"),
        ("C5", "C", 1.4, 0.8, 0.5, "R"),
        ("C6", "C", -1.2, 1.0, 0.3, "S"),
        ("C7", "C", 0.4, -1.3, 1.0, "S"),
        ("C9", "C", 2.2, 1.2, 0.9, "R"),
        ("C10", "C", -2.0, 1.7, 0.7, "R"),
        ("C11", "C", 1.1, -2.1, 1.8, "S"),
        ("O", "O", 0.2, 0.2, -1.6, ""),
        ("N1", "N", -0.9, 2.0, -0.2, ""),
        ("N2", "N", 0.5, -2.4, 0.1, ""),
    ],
    columns=["id", "type", "x", "y", "z", "chiral"],
)

bonds = [(0, 1), (0, 2), (0, 3), (0, 7), (1, 4), (2, 5), (3, 6), (2, 8), (3, 9)]


def atom_color(atom_type: str, chiral: str) -> str:
    if chiral:
        return "gold"
    if atom_type == "O":
        return "tomato"
    if atom_type == "N":
        return "mediumpurple"
    return "cornflowerblue"


left, right = st.columns(2)
with left:
    st.subheader("Compound Details")
    st.write(f"**Name:** {brucine_data['name']}")
    st.write(f"**Molecular Formula:** {brucine_data['molecular_formula']}")
    st.write(f"**Number of Chiral Centers:** {brucine_data['chiral_center_count']}")

    st.subheader("R/S Configuration")
    st.table(pd.DataFrame(brucine_data["rs_configuration"], columns=["Center", "Configuration"]))

with right:
    st.subheader("Student Details")
    st.table(pd.DataFrame(list(student.items()), columns=["Field", "Value"]))

st.subheader("2D Structure View")
fig2d = go.Figure()
for i, j in bonds:
    a = atoms.iloc[i]
    b = atoms.iloc[j]
    fig2d.add_trace(
        go.Scatter(
            x=[a.x, b.x],
            y=[a.y, b.y],
            mode="lines",
            line=dict(color="lightgray", width=3),
            hoverinfo="skip",
            showlegend=False,
        )
    )

for _, a in atoms.iterrows():
    label = a["id"] if not a["chiral"] else f"{a['id']} ({a['chiral']})"
    fig2d.add_trace(
        go.Scatter(
            x=[a["x"]],
            y=[a["y"]],
            mode="markers+text",
            text=[label],
            textposition="top center",
            marker=dict(size=14, color=atom_color(a["type"], a["chiral"])),
            showlegend=False,
        )
    )

fig2d.update_layout(height=500, xaxis_title="X", yaxis_title="Y")
fig2d.update_yaxes(scaleanchor="x", scaleratio=1)
st.plotly_chart(fig2d, use_container_width=True)

st.subheader("3D Structure View")
fig3d = go.Figure()
for i, j in bonds:
    a = atoms.iloc[i]
    b = atoms.iloc[j]
    fig3d.add_trace(
        go.Scatter3d(
            x=[a.x, b.x],
            y=[a.y, b.y],
            z=[a.z, b.z],
            mode="lines",
            line=dict(color="lightgray", width=6),
            hoverinfo="skip",
            showlegend=False,
        )
    )

fig3d.add_trace(
    go.Scatter3d(
        x=atoms["x"],
        y=atoms["y"],
        z=atoms["z"],
        mode="markers+text",
        text=[f"{row.id} ({row.chiral})" if row.chiral else row.id for row in atoms.itertuples()],
        textposition="top center",
        marker=dict(size=8, color=[atom_color(t, c) for t, c in zip(atoms["type"], atoms["chiral"])]),
        showlegend=False,
    )
)

fig3d.update_layout(height=650, scene=dict(xaxis_title="X", yaxis_title="Y", zaxis_title="Z"))
st.plotly_chart(fig3d, use_container_width=True)

st.caption("Educational model for Brucine stereochemistry; rendered in Python with Streamlit + Plotly.")
