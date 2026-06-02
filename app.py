import streamlit as st
import pandas as pd # pandasを追加でインポート

# データをキャッシュ（記憶）して高速化するおまじない
@st.cache_data
def load_csv_data():
    # CSVファイルを読み込む
    df = pd.read_csv("players.csv")
    # 以前のコードと同じ「辞書のリスト」の形に変換する
    return df.to_dict('records')

# プロ選手のデータベースをCSVから取得！
pro_players = load_csv_data()

# --- ここから下は以前のコードと同じ ---
TOLERANCE = 20.0
st.title("感度からデバイスを導き出すツール")
# ... (省略)

# 1. プロ選手のデータベース
pro_players = [
    {"name": "TenZ", "edpi": 240.0, "mouse": "Endgame Gear OP1 8k", "mousepad": "Artisan Zero Soft"},
    {"name": "Demon1", "edpi": 160.0, "mouse": "G PRO X SUPERLIGHT 2", "mousepad": "Zowie G-SR-SE"},
    {"name": "Laz", "edpi": 160.0, "mouse": "G PRO X SUPERLIGHT 2", "mousepad": "BenQ ZOWIE G-SR-SE"},
    {"name": "f0rsakeN", "edpi": 568.0, "mouse": "Razer DeathAdder V3 Pro", "mousepad": "Artisan Hayate Otsu"},
    {"name": "Something", "edpi": 560.0, "mouse": "G PRO X SUPERLIGHT", "mousepad": "Artisan Zero Mid"}
]

# 2. 許容する誤差の範囲
TOLERANCE = 20.0

# 3. WebアプリのUI構築
st.title("感度からデバイスを導き出すツール")

st.write("あなたのDPIとゲーム内感度を入力すると、近い感度のプロ選手とその使用デバイスを提案します。")

# ユーザー入力UI
col1, col2 = st.columns(2)
with col1:
    dpi = st.number_input("マウスのDPI", value=800, step=100)
with col2:
    sens = st.number_input("ゲーム内感度", value=0.30, step=0.01)

# ボタンが押されたときの処理
if st.button("マッチするプロを探す"):
    user_edpi = dpi * sens
    
    st.markdown("---")
    st.subheader(f"あなたのeDPI: {user_edpi:.2f}")

    # マッチする選手を検索
    matched_pros = [pro for pro in pro_players if abs(pro["edpi"] - user_edpi) <= TOLERANCE]

    if not matched_pros:
        st.warning("近い感度のプロ選手が見つかりませんでした。別の数値を試してみてください。")
    else:
        st.success("以下のプロ選手と感度が近いです！")
        
        # 結果をカード風に表示
        for pro in matched_pros:
            with st.container(border=True):
                st.write(f"#### {pro['name']} 選手 (eDPI: {pro['edpi']})")
                st.write(f"🖱️ **マウス:** {pro['mouse']}")
                st.write(f"⬛ **マウスパッド:** {pro['mousepad']}")