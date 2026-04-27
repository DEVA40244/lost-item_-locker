import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from models import ItemReport


class LostItemLoggerSystem:
    def __init__(self, filename="data.csv"):
        self.records = []
        self.filename = filename
        self.load_data()

    # LOAD DATA
    def load_data(self):
        try:
            with open(self.filename, 'r') as file:
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    report = ItemReport(*row)
                    self.records.append(report)
        except FileNotFoundError:
            pass
        except Exception as e:
            print("Error loading file:", e)

    # SAVE DATA
    def save_data(self):
        try:
            with open(self.filename, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Item", "Date", "Time", "Location",
                                 "Name", "ID", "Contact", "Status"])
                for r in self.records:
                    writer.writerow(r.to_list())
        except Exception as e:
            print("Error saving file:", e)

    # ADD ITEM
    def log_item(self, report):
        try:
            self.records.append(report)
            self.save_data()
            print(f"✔ Item '{report.item_name}' saved successfully!")
        except Exception as e:
            print("Error:", e)

    # SEARCH
    def search_items(self, keyword):
        return [r for r in self.records if keyword.lower() in r.item_name.lower()]

    # NUMPY REPORT
    def generate_report(self):
        statuses = [r.status for r in self.records]
        lost = np.sum(np.array(statuses) == "lost")
        found = np.sum(np.array(statuses) == "found")

        print("\nReport:")
        print("Lost:", lost)
        print("Found:", found)

    # PANDAS ANALYSIS
    def pandas_analysis(self):
        try:
            df = pd.read_csv(self.filename)
            print("\nData Preview:\n", df.head())
            print("\nCounts:\n", df['Status'].value_counts())
        except Exception as e:
            print("Error:", e)

    # MATPLOTLIB GRAPH
    def plot_graph(self):
        try:
            df = pd.read_csv(self.filename)
            df['Status'].value_counts().plot(kind='bar')
            plt.title("Lost vs Found Items")
            plt.xlabel("Status")
            plt.ylabel("Count")
            plt.show()
        except Exception as e:
            print("Error:", e)