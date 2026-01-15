import streamlit as st
import pandas as pd
import random

# -----------------------------
# Grundkonfiguration
# -----------------------------
st.set_page_config(page_title="FC26 Trading App", layout="wide", page_icon="⚽")
st.title("⚽ FC26 Trading App")
st.markdown("Dark Mode, Dashboard-first, professionelle Trading-Ansicht")

# -----------------------------
# Sidebar Navigation
# -----------------------------
tabs = ["Dashboard", "Preise", "Analyse", "Watchlist", "KI-Empfehlungen", "Leaks", "Settings"]
tab = st.sidebar.radio("Navigation", tabs)

# -----------------------------
# Dummy Daten für Preise
# -----------------------------
def load_dummy_prices():
    players = []
    for i in range(1, 21):
        start_price = random.randint(5000, 120000)
        drop_pct = random.uniform(0.05, 0.40)
        current_price = int(start_price * (1 - drop_pct))
        players.append({
            "Player": f"Player {i}",
            "Current Price": current_price,
            "Low Price": int(start_price * (1 - drop_pct)),
            "Drop %": round(drop_pct * 100, 2)
        })
    df = pd.DataFrame(players)
    df = df.sort_values("Drop %", ascending=False)
    return df

# -----------------------------
# Dummy Leaks
# -----------------------------
def load_dummy_leaks():
    leaks = [
        {"Type": "Evo", "Player": "ZM Player X", "Source": "@FutSheriff", "Relevance": "⭐⭐⭐⭐"},
        {"Type": "SBC", "Player": "LM Player Y", "Source": "@DonkTrading", "Relevance": "⭐⭐⭐"},
        {"Type": "Promo", "Player": "ST Player Z", "Source": "@FutScoreboard", "Relevance": "⭐⭐⭐⭐⭐"}
    ]
    return pd.DataFrame(leaks)

# -----------------------------
# Session State
# -----------------------------
if "watchlist" not in st.session_state:
    st.session_state.watchlist = {}

# -----------------------------
# DASHBOARD
# -----------------------------
if tab == "Dashboard":
    st.subheader("📊 Dashboard")
    st.markdown("**Marktstatus:** 🟢 Stabil  |  **Beste Methode heute:** Rebound-Trading  |  **Letztes Update:** Heute")
    
    df = load_dummy_prices()
    
    st.markdown("### 🔥 Top Kaufchancen")
    st.dataframe(df.head(5), use_container_width=True)
    
    st.markdown("### 🚨 Aktive Signale")
    for _, row in df.head(5).iterrows():
        signal = "🟢 Kaufen" if row["Drop %"] > 20 else "🟡 Beobachten"
        st.write(f"{row['Player']} – Preis: {row['Current Price']} – Signal: {signal}")
    
    st.markdown("### 📰 Wichtige Leaks")
    leaks_df = load_dummy_leaks()
    st.dataframe(leaks_df, use_container_width=True)

# -----------------------------
# PREISE
# -----------------------------
elif tab == "Preise":
    st.subheader("📊 Preise eingeben")
    st.markdown("Trage hier die aktuellen Preise ein oder lade CSV hoch.")
    
    uploaded_file = st.file_uploader("CSV hochladen", type=["csv"])
    if uploaded_file is not None:
        user_prices = pd.read_csv(uploaded_file)
        st.dataframe(user_prices)
    else:
        st.info("Keine CSV hochgeladen – benutze Dummy-Daten.")
        st.dataframe(load_dummy_prices())

# -----------------------------
# ANALYSE
# -----------------------------
elif tab == "Analyse":
    st.subheader("📉 Marktanalyse")
    st.markdown("Hier werden Drops, Rebounds und Trends analysiert.")
    df = load_dummy_prices()
    st.dataframe(df, use_container_width=True)

# -----------------------------
# WATCHLIST
# -----------------------------
elif tab == "Watchlist":
    st.subheader("⭐ Watchlist")
    df = load_dummy_prices()
    for _, row in df.head(5).iterrows():
        if st.button(f"Beobachten: {row['Player']}"):
            st.session_state.watchlist[row["Player"]] = row["Current Price"]

    if st.session_state.watchlist:
        st.markdown("### Deine beobachteten Spieler")
        watchlist_rows = []
        for player, low_price in st.session_state.watchlist.items():
            current_price = int(low_price * random.uniform(0.95, 1.30))
            alert = "🚨 +10% erreicht" if current_price >= low_price * 1.10 else "—"
            watchlist_rows.append({"Player": player, "Marked Low": low_price, "Current Price": current_price, "Alert": alert})
        st.dataframe(pd.DataFrame(watchlist_rows), use_container_width=True)

# -----------------------------
# KI-EMPFEHLUNGEN
# -----------------------------
elif tab == "KI-Empfehlungen":
    st.subheader("🤖 KI-Empfehlungen")
    df = load_dummy_prices()
    for _, row in df.head(5).iterrows():
        signal = "Kaufen 🟢" if row["Drop %"] > 25 else "Beobachten 🟡"
        st.write(f"{row['Player']} – Signal: {signal} – Drop: {row['Drop %']}%")

# -----------------------------
# LEAKS
# -----------------------------
elif tab == "Leaks":
    st.subheader("📰 Leaks & Content")
    leaks_df = load_dummy_leaks()
    st.dataframe(leaks_df, use_container_width=True)

# -----------------------------
# SETTINGS
# -----------------------------
elif tab == "Settings":
    st.subheader("⚙️ Einstellungen")
    st.write("Hier kannst du Zielwerte, Farben und Benachrichtigungen anpassen.")
