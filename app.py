import streamlit as st
from flow_analysis import FlowAnalyzer
from visualization import FlowVisualizer

# Page Configuration
st.set_page_config(
    page_title="Flow Table Analysis",
    page_icon="🌐",
    layout="wide"
)

# Title
st.title("🌐 Flow Table Analysis and Visualization in OpenFlow Networks")

st.markdown(
    "This dashboard analyzes a simulated OpenFlow flow table and displays network traffic statistics."
)

# Load Data
analyzer = FlowAnalyzer("flow_table.csv")
df = analyzer.get_data()

# Generate Graphs
visualizer = FlowVisualizer(df)
visualizer.packets_bar_chart()
visualizer.bytes_line_chart()
visualizer.protocol_pie_chart()

# Sidebar
st.sidebar.title("Project Information")
st.sidebar.write("**Course:** Software Defined Networks")
st.sidebar.write("**Language:** Python")
st.sidebar.write("**Framework:** Streamlit")
st.sidebar.write("**Visualization:** Matplotlib")

# ==========================
# Network Statistics
# ==========================

st.header("📊 Network Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Flows", analyzer.total_flows())

with col2:
    st.metric("Total Packets", analyzer.total_packets())

with col3:
    st.metric("Total Bytes", analyzer.total_bytes())

col4, col5 = st.columns(2)

with col4:
    st.metric("Average Packets", analyzer.average_packets())

with col5:
    st.metric("Average Bytes", analyzer.average_bytes())

# ==========================
# Flow Table
# ==========================

st.header("📄 OpenFlow Rule Table")

st.dataframe(df, use_container_width=True)

# ==========================
# Protocol Distribution
# ==========================

st.header("📡 Protocol Distribution")

st.dataframe(
    analyzer.protocol_distribution().rename("Count"),
    use_container_width=True
)

# ==========================
# Action Distribution
# ==========================

st.header("⚙️ Action Distribution")

st.dataframe(
    analyzer.action_distribution().rename("Count"),
    use_container_width=True
)

# ==========================
# Highest Packet Flow
# ==========================

st.header("🏆 Flow with Highest Packet Count")

st.dataframe(
    analyzer.top_flow().to_frame().T,
    use_container_width=True
)

# ==========================
# Highest Priority Rule
# ==========================

st.header("⭐ Highest Priority Rule")

st.dataframe(
    analyzer.highest_priority_rule().to_frame().T,
    use_container_width=True
)

# ==========================
# Charts
# ==========================

st.header("📈 Network Visualizations")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Packets per Flow")
    st.image("graphs/packets_bar_chart.png")

with col2:
    st.subheader("Bytes per Flow")
    st.image("graphs/bytes_line_chart.png")

st.subheader("Protocol Distribution")
st.image("graphs/protocol_pie_chart.png")

st.success("Dashboard Loaded Successfully!")