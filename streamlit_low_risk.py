import streamlit as st
import pandas as pd

# --- Takım istatistikleri örnek veri tabanı ---
teams_data = {
    "Real Oviedo": {"xG": 0.95, "xGA": 2.08, "last5_win_ratio": 0.5, "last5_avg_goals": 1.2},
    "Espanyol": {"xG": 1.37, "xGA": 1.67, "last5_win_ratio": 0.3, "last5_avg_goals": 1.0},
    "Barcelona": {"xG": 2.5, "xGA": 0.8, "last5_win_ratio": 0.9, "last5_avg_goals": 2.2},
    "Real Madrid": {"xG": 2.3, "xGA": 0.9, "last5_win_ratio": 0.8, "last5_avg_goals": 2.0},
    "Atletico Madrid": {"xG": 1.8, "xGA": 1.1, "last5_win_ratio": 0.7, "last5_avg_goals": 1.5},
    "Sevilla": {"xG": 1.6, "xGA": 1.2, "last5_win_ratio": 0.6, "last5_avg_goals": 1.3}
}

# --- Tahmin Fonksiyonu ---
def predict_match(home, away):
    home_stats = teams_data.get(home, {"xG":1.0, "xGA":1.0, "last5_win_ratio":0.5, "last5_avg_goals":1.0})
    away_stats = teams_data.get(away, {"xG":1.0, "xGA":1.0, "last5_win_ratio":0.5, "last5_avg_goals":1.0})
    
    # xG farkı
    xG_diff = home_stats["xG"] - away_stats["xG"]
    
    # Üst/Alt 2.5 gol tahmini
    total_goals = home_stats["last5_avg_goals"] + away_stats["last5_avg_goals"]
    over_under = "Üst 2.5" if total_goals > 2.5 else "Alt 2.5"
    
    # BTTS tahmini
    btts = "Evet" if home_stats["last5_avg_goals"] > 1 and away_stats["last5_avg_goals"] > 1 else "Hayır"
    
    # Beklenen skor
    home_score = round((home_stats["xG"] + away_stats["xGA"])/2, 1)
    away_score = round((away_stats["xG"] + home_stats["xGA"])/2, 1)
    
    # Risk analizi
    if xG_diff > 0.5:
        winner = home
    elif xG_diff < -0.5:
        winner = away
    else:
        winner = "Beraberlik olasılığı yüksek"
    
    comment = f"Tahmin: {winner}, Üst/Alt 2.5: {over_under}, Karşılıklı Gol: {btts}"
    
    return {
        "Ev Takımı": home,
        "Dep Takımı": away,
        "Ev xG": home_stats["xG"],
        "Dep xG": away_stats["xG"],
        "Üst/Alt 2.5": over_under,
        "BTTS": btts,
        "Beklenen Skor": f"{home_score}-{away_score}",
        "Yorum": comment
    }

# --- Streamlit Arayüzü ---
st.title("⚽ Maç Bazlı Düşük Riskli Futbol Tahmin Uygulaması")

home = st.text_input("Ev sahibi takım adı")
away = st.text_input("Deplasman takım adı")

if st.button("Tahmin Al"):
    if home and away:
        result = predict_match(home, away)
        df = pd.DataFrame([result])
        st.dataframe(df)
        
        # CSV indirme
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("CSV İndir", csv, "match_prediction_low_risk.csv", "text/csv")
    else:
        st.error("Lütfen her iki takım adını da girin.")
