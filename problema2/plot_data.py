import os
import pandas as pd
import matplotlib.pyplot as plt

# X = len("Cosmin") = 6 -> primele 6 valori
# Y = len("Grosu") = 5  -> ultimele 5 valori
X = 6
Y = 5

# X % 6 == 0 -> negru, rosu, cerc
CULOARE_DURATA = "black"
CULOARE_PULS = "red"
MARKER = "o"

FISIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.csv")

# daca fisierul are coloanele in engleza, le redenumim
NUME_COLOANE = {"Duration": "Durata", "Pulse": "Puls",
                "Maxpulse": "MaxPuls", "Calories": "Calorii"}


def citeste_date(fisier=FISIER):
    df = pd.read_csv(fisier)
    df = df.rename(columns=NUME_COLOANE)
    return df


def grafic_toate(df):
    fig, ax = plt.subplots()
    df[["Durata", "Puls", "MaxPuls", "Calorii"]].plot(ax=ax)
    ax.set_title("Toate valorile")
    ax.set_xlabel("Index")
    return fig


def grafic_primele(df):
    fig, ax = plt.subplots()
    df[["Durata", "Puls", "Calorii"]].head(X).plot(ax=ax, marker="o")
    ax.set_title(f"Primele {X} valori")
    ax.set_xlabel("Index")
    return fig


def grafic_ultimele(df):
    fig, ax = plt.subplots()
    ultimele = df.tail(Y)
    ax.plot(ultimele.index, ultimele["Durata"], color=CULOARE_DURATA,
            marker=MARKER, label="Durata")
    ax.plot(ultimele.index, ultimele["Puls"], color=CULOARE_PULS,
            marker=MARKER, label="Puls")
    ax.set_title(f"Ultimele {Y} valori")
    ax.set_xlabel("Index")
    ax.legend()
    return fig


if __name__ == "__main__":
    date = citeste_date()
    print(date)
    grafic_toate(date)
    grafic_primele(date)
    grafic_ultimele(date)
    plt.show()
