import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import shapiro, pearsonr, spearmanr

# ================= CONFIG =================
st.set_page_config(page_title="Survey Analysis App", layout="wide")

# ====== THEME / WARNA PASTEL (TEMPEL DI SINI) ======
st.markdown(
    """
    <style>
    /* ====== BACKGROUND UNGU PASTEL ====== */
    .stApp {
        background: linear-gradient(135deg, #EDE7F6, #F3EFFF);
    }

    /* ====== SIDEBAR ====== */
    section[data-testid="stSidebar"] {
        background-color: #E4DAF5;
    }

    /* ====== JUDUL ====== */
    h1, h2, h3 {
        color: #3E2F5B;
    }

    /* ====== TEKS ====== */
    p, span, label {
        color: #4A3B67;
    }

    /* ====== CARD / TABLE ====== */
    div[data-testid="stDataFrame"],
    div[data-testid="stFileUploader"],
    div[data-testid="stMetric"] {
        background-color: white;
        border-radius: 14px;
        padding: 12px;
    }

    /* ====== BUTTON ====== */
    button {
        background-color: #CFC3F4 !important;
        color: #34265A !important;
        border-radius: 12px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ================= LANGUAGE =================
lang = st.sidebar.selectbox("Language", ["Indonesia", "English"])

def t(id_text, en_text):
    return id_text if lang == "Indonesia" else en_text

# ================= SIDEBAR MENU =================
menu = st.sidebar.selectbox(
    "Menu",
    [
        t("Beranda", "Home"),
        t("Profil", "Profile"),
        t("Alat", "Tools")
    ]
)

# ================= HOME =================
if menu == t("Beranda", "Home"):
    st.title(t("📊 Aplikasi Analisis Survei", "📊 Survey Analysis Application"))

    col1, col2 = st.columns([1, 3])

    with col1:
        st.image("assets/beranda.jpg", width=240)

    with col2:
        st.markdown(
            t(
                "<div style='margin-left:-20px;'>"
                "<p><strong>Survey Analysis Application</strong> merupakan aplikasi berbasis web "
                "yang dirancang untuk membantu pengguna dalam mengolah dan menganalisis "
                "data survei secara sistematis dan mudah digunakan.</p>"
                "<p>Aplikasi ini menyediakan fitur statistik deskriptif, "
                "analisis korelasi, visualisasi data, serta interpretasi "
                "hasil untuk mendukung pengambilan keputusan berbasis data.</p>"
                "</div>",
                "<div style='margin-left:-20px;'>"
                "<p><strong>Survey Analysis Application</strong> is a web-based application "
                "designed to help users analyze survey data systematically "
                "and efficiently.</p>"
                "<p>The application provides descriptive statistics, "
                "correlation analysis, data visualization, "
                "and interpretation to support data-driven decisions.</p>"
                "</div>"
            ),
            unsafe_allow_html=True
        )


# ================= TEAM =================
elif menu == t("Profil", "Profile"):

    st.markdown(
        """
        <div style="display:flex; justify-content:center;">
            <h2>""" + t("Profile Anggota", "Profile Members") + """</h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div style="display:flex; justify-content:center;">
            <p style="opacity:0.75;">
                """ + t(
                    "Anggota tim yang mengembangkan aplikasi ini.",
                    "Team members who developed this application."
                ) + """
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("")  # spasi


    # ===== MEMBER CONTENT (CENTER PAGE) =====
    left, center, right = st.columns([1, 4, 1])

    with center:
        cols = st.columns(3)

        members = [
            ("Jeanny Sherenita", "Developer", "assets/jeanny.jpg"),
            ("Lasmaida Harianja", "Researcher", "assets/lasmaida.jpg"),
            ("Mutia Anggraini", "Designer", "assets/mutia.jpg"),
        ]

        for col, (name, role, img) in zip(cols, members):
            with col:
                st.image(img, width=220)

                st.markdown(
                    "<p style='text-align:center; font-weight:600;'>"
                    + name +
                    "</p>",
                    unsafe_allow_html=True
                )

                st.markdown(
                    "<p style='text-align:center; font-size:14px; opacity:0.7;'>"
                    + role +
                    "</p>",
                    unsafe_allow_html=True
                )


# =============== TOOLS =================
elif menu == t("Alat", "Tools"):
    st.title(t("Alat", "📊 Tools"))

    file = st.file_uploader(
        t("Upload data (CSV / Excel)", "Upload data (CSV / Excel)"),
        type=["csv", "xlsx"]
    )

    if file is None:
        st.info(t(
            "Silakan upload data terlebih dahulu.",
            "Please upload data first."
        ))
        st.stop()

    df = pd.read_csv(file) if file.name.endswith(".csv") else pd.read_excel(file)

    # ===== STEP 1 =====
    st.subheader(t("🔹 Data Primer", "🔹 Raw Data"))
    st.dataframe(df, use_container_width=True)

    # ===== STEP 2 =====
    st.subheader(t("🔹 Pemilihan Variabel", "🔹 Variable Selection"))

    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()

    if len(numeric_cols) < 2:
        st.error(t(
            "Data harus memiliki minimal dua kolom numerik.",
            "The data must contain at least two numeric columns."
        ))
        st.stop()

    x_items = st.multiselect(
        t("Pilih item Variabel X", "Select X variable items"), numeric_cols
    )
    y_items = st.multiselect(
        t("Pilih item Variabel Y", "Select Y variable items"), numeric_cols
    )

    if not x_items or not y_items:
        st.warning(t(
            "Silakan pilih item Variabel X dan Y.",
            "Please select items for X and Y variables."
        ))
        st.stop()

    # ===== STEP 3 =====
    st.subheader(t(
        "🔹 Statistik Deskriptif (Item)",
        "🔹 Descriptive Statistics (Item)"
    ))

    def desc_items(data):
        return pd.DataFrame({
            "Mean": data.mean(),
            "Median": data.median(),
            "Std Dev": data.std(),
            "Min": data.min(),
            "Max": data.max()
        }).round(3)

    c1, c2 = st.columns(2)
    with c1:
        st.write("Variabel X")
        st.dataframe(desc_items(df[x_items]), use_container_width=True)
    with c2:
        st.write("Variabel Y")
        st.dataframe(desc_items(df[y_items]), use_container_width=True)

    # ===== STEP 4 =====
    st.subheader(t(
        "🔹 Skor Total Variabel",
        "🔹 Total Variable Score"
    ))

    X = df[x_items].sum(axis=1)
    Y = df[y_items].sum(axis=1)

    st.dataframe(
        pd.DataFrame({"X Total": X, "Y Total": Y}).head(),
        use_container_width=True
    )

    # ===== STEP 5 =====
    st.subheader(t(
        "🔹 Statistik Deskriptif (Total)",
        "🔹 Descriptive Statistics (Total)"
    ))

    total_desc = pd.DataFrame({
        "Statistic": ["Mean", "Median", "Std Dev", "Min", "Max"],
        "X Total": [X.mean(), X.median(), X.std(), X.min(), X.max()],
        "Y Total": [Y.mean(), Y.median(), Y.std(), Y.min(), Y.max()]
    }).round(3)

    st.dataframe(total_desc, use_container_width=True)

    # ===== STEP 6 =====
    st.subheader(t(
        "🔹 Uji Normalitas (Shapiro–Wilk)",
        "🔹 Normality Test (Shapiro–Wilk)"
    ))

    px = shapiro(X)[1]
    py = shapiro(Y)[1]

    st.write(f"p-value X = {px:.4f}")
    st.write(f"p-value Y = {py:.4f}")

    # ===== STEP 7 =====
    st.subheader(t(
        "🔹 Analisis Korelasi & Interpretasi",
        "🔹 Correlation Analysis & Interpretation"
    ))

    if px >= 0.05 and py >= 0.05:
        method = "Pearson"
        r, p = pearsonr(X, Y)
        st.success(t(
            "✅ Kedua variabel berdistribusi normal.",
            "✅ Both variables are normally distributed."
        ))
        st.info(t(
            "Metode korelasi yang digunakan adalah Pearson.",
            "The Pearson correlation method is used."
        ))
    else:
        method = "Spearman"
        r, p = spearmanr(X, Y)
        st.warning(t(
            "⚠️ Salah satu atau kedua variabel tidak berdistribusi normal.",
            "⚠️ One or both variables are not normally distributed."
        ))
        st.info(t(
            "Metode korelasi yang digunakan adalah Spearman.",
            "The Spearman correlation method is used."
        ))

    st.write(f"{method} r = {r:.3f}, p-value = {p:.4f}")

    # ===== INTERPRETASI =====
    abs_r = abs(r)

    if abs_r < 0.3:
        strength_id, strength_en = "lemah", "weak"
    elif abs_r < 0.6:
        strength_id, strength_en = "sedang", "moderate"
    else:
        strength_id, strength_en = "kuat", "strong"

    direction_id = "positif" if r > 0 else "negatif"
    direction_en = "positive" if r > 0 else "negative"

    signif_id = "signifikan" if p < 0.05 else "tidak signifikan"
    signif_en = "statistically significant" if p < 0.05 else "not statistically significant"

    st.info(t(
        f"Terdapat hubungan {direction_id} dengan tingkat {strength_id} dan bersifat {signif_id} antara Variabel X dan Variabel Y.",
        f"There is a {strength_en} {direction_en} and {signif_en} relationship between Variable X and Variable Y."
    ))

    # ===== STEP 8 =====
    st.subheader(t(
        "🔹 Visualisasi Data",
        "🔹 Data Visualization"
    ))

    v1, v2, v3 = st.columns(3)

    with v1:
        fig, ax = plt.subplots(figsize=(4,4))
        ax.scatter(X, Y)
        m, b = np.polyfit(X, Y, 1)
        ax.plot(X, m*X+b)
        ax.set_title("Scatter Plot")
        st.pyplot(fig)

    with v2:
        fig2, ax2 = plt.subplots(figsize=(3.5,3))
        ax2.hist(X, bins=10, edgecolor="black")
        ax2.set_title("Histogram X")
        st.pyplot(fig2)

    with v3:
        fig3, ax3 = plt.subplots(figsize=(5, 4))  # lebih besar
    
        ax3.boxplot(
            Y,
            vert=True,                 # vertikal → lebih jelas
            patch_artist=True,
            boxprops=dict(linewidth=2),
            whiskerprops=dict(linewidth=2),
            capprops=dict(linewidth=2),
            medianprops=dict(linewidth=2, color="black")
        )

        ax3.set_title("Boxplot Variable Y", fontsize=12, fontweight="bold")
        ax3.set_ylabel("Score")
        ax3.grid(axis="y", linestyle="--", alpha=0.4)

        st.pyplot(fig3)
