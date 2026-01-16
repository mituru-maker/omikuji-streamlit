import streamlit as st
import random
import time

# ページ設定
st.set_page_config(
    page_title="おみくじ",
    page_icon="🎋",
    initial_sidebar_state="collapsed"
)

# CSSで和風デザインを適用
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #fff5e6 0%, #ffe8cc 100%);
        font-family: 'Yu Mincho', 'Hiragino Mincho ProN', serif;
    }
    .stButton > button {
        background: linear-gradient(45deg, #dc143c, #ff6b6b);
        color: white;
        border: none;
        padding: 15px 30px;
        font-size: 18px;
        font-weight: bold;
        border-radius: 25px;
        box-shadow: 0 4px 15px rgba(220, 20, 60, 0.3);
        transition: all 0.3s ease;
        margin: 20px 0;
    }
    .stButton > button:hover {
        background: linear-gradient(45deg, #b91c3c, #ff5252);
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(220, 20, 60, 0.4);
    }
    .fortune-result {
        background: white;
        border: 3px solid #dc143c;
        border-radius: 15px;
        padding: 30px;
        text-align: center;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
        margin: 20px 0;
    }
    .fortune-title {
        color: #dc143c;
        font-size: 24px;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .fortune-text {
        font-size: 18px;
        line-height: 1.6;
        color: #333;
    }
    .lucky-item {
        background: #fff8f0;
        border-left: 4px solid #dc143c;
        padding: 10px 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# おみくじのデータ
fortunes = {
    "大吉": {
        "description": "素晴らしい運勢です！何をしてもうまくいくでしょう。",
        "lucky_direction": "南南東",
        "lucky_number": "7",
        "lucky_color": "赤",
        "advice": "新しいことに挑戦するのに最適な日です。思い切って行動しましょう！"
    },
    "中吉": {
        "description": "良い運勢です。努力が実を結ぶでしょう。",
        "lucky_direction": "東",
        "lucky_number": "5",
        "lucky_color": "青",
        "advice": "コツコツと努力を続ければ、良い結果が待っています。"
    },
    "小吉": {
        "description": "まずまずの運勢です。焦らずに進みましょう。",
        "lucky_direction": "北東",
        "lucky_number": "3",
        "lucky_color": "緑",
        "advice": "落ち着いて行動することが大切です。周りの人との協調も運を上げます。"
    },
    "吉": {
        "description": "安定した運勢です。平凡ですが安心できます。",
        "lucky_direction": "西",
        "lucky_number": "2",
        "lucky_color": "黄色",
        "advice": "普段通りの生活を心がければ、問題なく過ごせるでしょう。"
    },
    "末吉": {
        "description": "運勢は上向きです。少しずつ良くなっていきます。",
        "lucky_direction": "北西",
        "lucky_number": "8",
        "lucky_color": "紫",
        "advice": "忍耐強く待つことが重要です。良い時が必ずやってきます。"
    },
    "凶": {
        "description": "運勢は良くありません。慎重に行動しましょう。",
        "lucky_direction": "北",
        "lucky_number": "4",
        "lucky_color": "黒",
        "advice": "無理をせず、控えめに行動することが大切です。"
    },
    "大凶": {
        "description": "最悪の運勢です。今日は大事なことを避けましょう。",
        "lucky_direction": "南西",
        "lucky_number": "9",
        "lucky_color": "灰色",
        "advice": "今日は静かに過ごすのが一番です。明日に期待しましょう。"
    }
}

# メインコンテンツ
st.title("🎋 おみくじ 🎋")
st.markdown("---")

# 説明
st.markdown("""
### 📜 おみくじを引いてみましょう
日本の伝統的なおみくじで、今日の運勢を占ってみましょう！
""")

# おみくじを引くボタン
if st.button("🎯 おみくじを引く", key="draw_fortune"):
    # おみくじを引くアニメーション効果
    with st.spinner("おみくじを引いています..."):
        time.sleep(2)
    
    # ランダムにおみくじを選択
    fortune_type = random.choice(list(fortunes.keys()))
    fortune_data = fortunes[fortune_type]
    
    # 結果を表示
    st.markdown(f"""
    <div class="fortune-result">
        <div class="fortune-title">🎌 {fortune_type} 🎌</div>
        <div class="fortune-text">
            <p><strong>運勢：</strong>{fortune_data['description']}</p>
            <p><strong>アドバイス：</strong>{fortune_data['advice']}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # ラッキーアイテム
    st.markdown("### ✨ ラッキーアイテム")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="lucky-item">
            <strong>🧭 方角</strong><br>
            {fortune_data['lucky_direction']}
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="lucky-item">
            <strong>🔢 数字</strong><br>
            {fortune_data['lucky_number']}
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="lucky-item">
            <strong>🎨 色</strong><br>
            {fortune_data['lucky_color']}
        </div>
        """, unsafe_allow_html=True)
    
    # 風船のアニメーション
    if fortune_type in ["大吉", "中吉", "小吉"]:
        st.balloons()
    elif fortune_type == "凶":
        st.snow()
    elif fortune_type == "大凶":
        st.error("💀 今日はおとなしく過ごしましょう...")
    
    # 再挑戦ボタン
    st.markdown("---")
    if st.button("🔄 もう一度引く", key="redraw"):
        st.rerun()

# フッター
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 14px;'>
    🎋 日本の伝統文化をお楽しみください 🎋
</div>
""", unsafe_allow_html=True)