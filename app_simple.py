"""
最简单的测试应用 - 验证Streamlit Cloud部署
"""
import streamlit as st
import pandas as pd
from datetime import datetime

# 设置页面配置
st.set_page_config(
    page_title="测试天气应用",
    page_icon="🌤️",
    layout="wide"
)

# 应用标题
st.title("🌤️ 贵州天气健康测试应用")
st.markdown("这是一个用于验证部署的简单测试应用")

# 侧边栏
st.sidebar.title("设置")

# 城市选择
cities = ["贵阳市", "毕节市", "遵义市", "六盘水市", "安顺市"]
selected_city = st.sidebar.selectbox("选择城市", cities)

# 模拟天气数据
def get_mock_weather(city):
    """生成模拟天气数据"""
    now = datetime.now()
    
    # 模拟不同城市的温度
    base_temp = {
        "贵阳市": 18,
        "毕节市": 16,
        "遵义市": 19,
        "六盘水市": 15,
        "安顺市": 17
    }
    
    temp = base_temp.get(city, 18) + (now.hour % 5)  # 模拟温度变化
    
    return {
        "city": city,
        "temperature": temp,
        "humidity": 65 + (now.minute % 20),
        "wind_speed": 3 + (now.second % 10) / 5,
        "weather": "晴" if now.hour < 18 else "多云",
        "update_time": now.strftime("%Y-%m-%d %H:%M:%S")
    }

# 显示天气信息
st.header(f"{selected_city} 天气信息")

# 获取数据
weather_data = get_mock_weather(selected_city)

# 显示指标
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="🌡️ 温度",
        value=f"{weather_data['temperature']:.1f}°C",
        delta="+1.2°C" if weather_data['temperature'] > 20 else "-0.5°C"
    )

with col2:
    st.metric(
        label="💧 湿度",
        value=f"{weather_data['humidity']:.0f}%",
        delta="-2%" if weather_data['humidity'] > 70 else "+5%"
    )

with col3:
    st.metric(
        label="💨 风速",
        value=f"{weather_data['wind_speed']:.1f} m/s",
        delta="+0.3 m/s"
    )

# 天气状态
st.subheader("天气状况")
st.info(f"当前天气：{weather_data['weather']}")

# 健康建议
st.subheader("健康建议")

# 根据温度显示不同建议
temp = weather_data['temperature']
if temp < 10:
    st.warning("❄️ 天气寒冷，请注意保暖，关节痛患者减少外出")
elif temp < 20:
    st.success("🌤️ 天气凉爽，适合户外活动")
elif temp < 30:
    st.info("🌞 天气温暖，注意防晒")
else:
    st.error("🔥 天气炎热，注意防暑降温，心血管疾病患者注意")

# 简单的图表
st.subheader("温度趋势")
hours = list(range(24))
temps = [weather_data['temperature'] + (h % 6) - 3 for h in hours]

# 使用简单的折线图
chart_data = pd.DataFrame({
    '时间': [f"{h:02d}:00" for h in hours],
    '温度': temps
})

st.line_chart(chart_data.set_index('时间')['温度'])

# 底部信息
st.markdown("---")
st.caption(f"最后更新: {weather_data['update_time']}")
st.caption("这是一个测试应用，数据为模拟数据")

# 部署状态
if st.sidebar.checkbox("显示部署信息"):
    st.sidebar.info("""
    **部署状态：** ✅ 运行正常
    **应用类型：** Streamlit Web应用
    **数据源：** 模拟数据
    **PWA支持：** 已启用
    """)

# 测试按钮
if st.button("🎯 测试按钮"):
    st.balloons()
    st.success("🎉 测试成功！应用运行正常！")
    st.info("这说明Streamlit应用可以正常运行。")
    
# 在侧边栏添加部署指引
st.sidebar.markdown("---")
st.sidebar.subheader("部署指引")
st.sidebar.info("""
1. 推送到GitHub仓库
2. 访问 streamlit.io/cloud
3. 连接GitHub账号
4. 选择此应用部署
""")