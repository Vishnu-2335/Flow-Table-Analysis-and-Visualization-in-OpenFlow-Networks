import os
import matplotlib.pyplot as plt


class FlowVisualizer:

    def __init__(self, dataframe):
        self.df = dataframe

        if not os.path.exists("graphs"):
            os.makedirs("graphs")

    def packets_bar_chart(self):
        plt.figure(figsize=(8,5))
        plt.bar(self.df["FlowID"], self.df["Packets"])
        plt.title("Packets per Flow")
        plt.xlabel("Flow ID")
        plt.ylabel("Packets")
        plt.grid(axis="y")

        plt.savefig("graphs/packets_bar_chart.png")
        plt.close()

    def bytes_line_chart(self):
        plt.figure(figsize=(8,5))
        plt.plot(self.df["FlowID"], self.df["Bytes"], marker="o")
        plt.title("Bytes per Flow")
        plt.xlabel("Flow ID")
        plt.ylabel("Bytes")

        plt.savefig("graphs/bytes_line_chart.png")
        plt.close()

    def protocol_pie_chart(self):
        protocol_counts = self.df["Protocol"].value_counts()

        plt.figure(figsize=(6,6))
        plt.pie(
            protocol_counts,
            labels=protocol_counts.index,
            autopct="%1.1f%%"
        )
        plt.title("Protocol Distribution")

        plt.savefig("graphs/protocol_pie_chart.png")
        plt.close()