import streamlit as st

# 1. 网页标题与文案设定（体现你的 PR 降维翻译能力）
st.title("🚗 新能源车 V2G 睡后收入模拟器")
st.markdown("""
很多人以为新能源车只是个代步工具，但随着**车网互动 (V2G)** 政策的落地，
它正在变成一个带轮子的“超级充电宝”。

**动动手指，算算如果把半夜充的便宜电，在白天高价卖给电网，你能赚多少钱？**
""")

st.divider() # 画一条分割线

# 2. 交互输入区：设定滑块和数字输入框
st.subheader("⚙️ 设定你的充电参数")

# 假设一辆常见新能源车电池容量为 60 度，限制每天最多交易 50 度
trade_capacity = st.slider("每天愿意用于倒卖的电量 (度/kWh)", min_value=10, max_value=50, value=30, step=5)

col1, col2 = st.columns(2)
with col1:
    # 模拟长三角地区常见的谷电价格
    buy_price = st.number_input("半夜谷电买入价 (元/度)", value=0.30, step=0.05)
with col2:
    # 模拟夏季用电高峰期的卖出价格
    sell_price = st.number_input("白天峰电卖出价 (元/度)", value=0.80, step=0.05)

st.divider()

# 3. 核心商业逻辑计算
profit_per_kwh = sell_price - buy_price
daily_profit = trade_capacity * profit_per_kwh
monthly_profit = daily_profit * 30
yearly_profit = daily_profit * 365

# 4. 结果展示区：大字报风格的数据看板
st.subheader("💰 你的预计‘睡后收益’")
# 使用 Streamlit 自带的 metric 组件，展示效果极其干练高级
res_col1, res_col2, res_col3 = st.columns(3)
res_col1.metric(label="每日赚取", value=f"¥ {daily_profit:.2f}")
res_col2.metric(label="每月赚取", value=f"¥ {monthly_profit:.2f}")
res_col3.metric(label="全年躺赚", value=f"¥ {yearly_profit:.2f}")

# 5. 商业洞察总结（点睛之笔，展现营销思维）
st.success(f"💡 **商业洞察：** 按此策略，你每年可以额外赚取 **{yearly_profit:.0f} 元**。这笔钱不仅完全覆盖了你一年的家用充电费，甚至相当于国家直接帮你报销了全年的汽车商业险！这就是新型能源网络带给普通人的红利。")