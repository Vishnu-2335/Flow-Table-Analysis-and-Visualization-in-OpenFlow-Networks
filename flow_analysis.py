import pandas as pd


class FlowAnalyzer:
    def __init__(self, file_path):
        """
        Load the flow table CSV file.
        """
        self.df = pd.read_csv(file_path)

    def get_data(self):
        """
        Return the complete flow table.
        """
        return self.df

    def total_flows(self):
        """
        Return the total number of flow entries.
        """
        return len(self.df)

    def total_packets(self):
        """
        Return the total packets transmitted.
        """
        return self.df["Packets"].sum()

    def total_bytes(self):
        """
        Return the total bytes transmitted.
        """
        return self.df["Bytes"].sum()

    def average_packets(self):
        """
        Return the average packets per flow.
        """
        return round(self.df["Packets"].mean(), 2)

    def average_bytes(self):
        """
        Return the average bytes per flow.
        """
        return round(self.df["Bytes"].mean(), 2)

    def protocol_distribution(self):
        """
        Return the number of flows for each protocol.
        """
        return self.df["Protocol"].value_counts()

    def action_distribution(self):
        """
        Return the number of flows for each action.
        """
        return self.df["Action"].value_counts()

    def top_flow(self):
        """
        Return the flow with the highest packet count.
        """
        return self.df.loc[self.df["Packets"].idxmax()]

    def highest_priority_rule(self):
        """
        Return the rule with the highest priority.
        """
        return self.df.loc[self.df["Priority"].idxmax()]