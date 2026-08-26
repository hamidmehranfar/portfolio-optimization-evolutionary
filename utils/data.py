import csv


class StockModel:
    def __init__(self, name, value):
        self.name = name
        self.value = value


class MarketModel:
    def __init__(self, week_name, Rf):
        self.week_name = week_name
        self.Rf = Rf
        self.stocks = []
        self.stock_names = []


class Data:
    def __init__(self):
        self.file_name = "Dataset.csv"
        self.markets = []

    def read_data(self):
        with open(self.file_name, mode="r") as f:
            file = csv.reader(f.readlines())

            names = []
            first_row = next(file)
            self.stock_names = first_row[1:51]
            for i in range(1, len(first_row) - 1):
                names.append(first_row[i])

            for values in file:
                market = MarketModel(
                    week_name=values[0], Rf=float(values[len(values) - 1])
                )

                for j in range(1, len(values) - 1):
                    market.stocks.append(float(values[j]))

                self.markets.append(market)
