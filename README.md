# 🌐 Flow Table Analysis and Visualization in OpenFlow Networks

## Overview

Flow Table Analysis and Visualization in OpenFlow Networks is a Python-based Software Defined Networking (SDN) mini project that simulates an OpenFlow flow table using a CSV dataset. The application analyzes OpenFlow flow entries, including actions, priorities, packet counts, and byte counts, and presents the results through an interactive Streamlit dashboard.

The project demonstrates how OpenFlow flow rules can be analyzed and visualized to help understand network traffic patterns and switch behavior in an SDN environment.

---

## Features

* 📄 Read OpenFlow flow table entries from a CSV file
* 📊 Display network traffic statistics
* ⚙️ Analyze flow actions (Forward, Drop, Controller)
* ⭐ Display the highest priority rule
* 📈 Visualize packets per flow using a bar chart
* 📉 Visualize bytes per flow using a line chart
* 🥧 Display protocol distribution using a pie chart
* 🖥 Interactive Streamlit dashboard
* 📋 View complete OpenFlow flow table
* 🏆 Identify the flow with the highest packet count

---

## Technologies Used

* Python 3
* Pandas
* Matplotlib
* Streamlit

---

## Project Structure

```
FlowTableAnalysis/
│
├── app.py
├── flow_analysis.py
├── visualization.py
├── flow_table.csv
├── requirements.txt
├── README.md
│
└── graphs/
    ├── packets_bar_chart.png
    ├── bytes_line_chart.png
    └── protocol_pie_chart.png
```

---

## Installation

Clone or download the project.

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Streamlit dashboard:

```bash
streamlit run app.py
```

The dashboard will automatically open in your default web browser.

---

## Dataset

The project uses a simulated OpenFlow flow table stored in **flow_table.csv**.

Each flow entry contains the following fields:

* Flow ID
* Source IP Address
* Destination IP Address
* Protocol
* Action
* Priority
* Packet Count
* Byte Count

---

## Dashboard Modules

### 1. Network Statistics

Displays:

* Total Flows
* Total Packets
* Total Bytes
* Average Packets per Flow
* Average Bytes per Flow

### 2. OpenFlow Rule Table

Displays all simulated OpenFlow flow entries along with their associated actions and priorities.

### 3. Protocol Distribution

Displays the number of flow entries for each protocol (TCP, UDP, ICMP).

### 4. Action Distribution

Displays the number of flow entries for each OpenFlow action:

* Forward
* Drop
* Controller

### 5. Highest Packet Flow

Displays the flow entry with the highest packet count.

### 6. Highest Priority Rule

Displays the flow rule with the highest priority value.

### 7. Network Visualizations

The dashboard generates:

* Packets per Flow (Bar Chart)
* Bytes per Flow (Line Chart)
* Protocol Distribution (Pie Chart)

---

## Sample Output

The dashboard provides:

* OpenFlow flow table
* Network statistics
* Protocol distribution
* Action distribution
* Highest packet flow
* Highest priority rule
* Network traffic visualizations

---

## Learning Outcomes

This project demonstrates:

* Fundamentals of Software Defined Networking (SDN)
* OpenFlow flow rule concepts
* Flow table analysis
* Network traffic visualization
* Data analysis using Pandas
* Data visualization using Matplotlib
* Dashboard development using Streamlit
* Python programming for network analysis

---

## Future Enhancements

* Real-time OpenFlow controller integration
* Live network traffic monitoring
* Interactive Plotly visualizations
* Network topology visualization
* CSV and PDF report generation
* Machine Learning-based anomaly detection
* Integration with Ryu Controller

---

## Requirements

* Python 3.10 or above
* Pandas
* Matplotlib
* Streamlit

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## Conclusion

This project demonstrates how OpenFlow flow rules can be analyzed and visualized using Python. It provides a simple and interactive way to understand network traffic, rule priorities, protocol usage, and flow statistics through an easy-to-use dashboard.

---

## Author

Developed as a **Software Defined Networks (SDN) Mini Project** using **Python**, **Pandas**, **Matplotlib**, and **Streamlit**.
