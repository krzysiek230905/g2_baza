import random
import pandas as pd

def generuj_towary(seed=42) -> pd.DataFrame:
    """
    Generuje początkową tabelę towarów w magazynie.
    Używa stałego ziarna (seed), aby wyniki były powtarzalne.
    """
    rng = random.Random(seed)
    
    # Przykładowe towary dla magazynu spożywczego
    nazwy_towarow = [
        "Mąka pszenna",
        "Cukier biały",
        "Sól kamienna",
        "Ryż jaśminowy",
        "Makaron nitki",
        "Olej rzepakowy",
        "Kawa mielona",
        "Herbata czarna"
    ]
    
    dane = []
    for nazwa in nazwy_towarow:
        # Losowa liczba sztuk od 10 do 100
        liczba = rng.randint(10, 100)
        dane.append({"nazwa": nazwa, "liczba": int(liczba)})
        
    # Tworzymy DataFrame o kolumnach "nazwa" i "liczba"
    df = pd.DataFrame(dane, columns=["nazwa", "liczba"])
    return df

def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Zwiększa stan towaru o n. Jeśli towar nie istnieje, dopisuje go na koniec.
    Zwraca nowy DataFrame (pracuje na kopii).
    """
    # Kopia DataFrame zgodnie z wymaganiami
    df_nowy = df.copy()
    nazwa_strip = nazwa.strip()
    
    # Sprawdzamy, czy towar już jest w magazynie
    filtr = df_nowy["nazwa"].str.lower() == nazwa_strip.lower()
    
    if filtr.any():
        # Aktualizujemy liczbę bez stosowania przypisań łańcuchowych
        indeks = df_nowy[filtr].index[0]
        obecna_ilosc = df_nowy.loc[indeks, "liczba"]
        df_nowy.loc[indeks, "liczba"] = obecna_ilosc + n
    else:
        # Dopisujemy nowy towar na koniec za pomocą pd.concat
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_strip, "liczba": n}])
        df_nowy = pd.concat([df_nowy, nowy_wiersz], ignore_index=True)
        
    return df_nowy

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    """
    Zmniejsza stan towaru o n. Zgłasza ValueError, jeśli towaru nie ma
    lub jego liczba jest niewystarczająca.
    Zwraca nowy DataFrame (pracuje na kopii).
    """
    df_nowy = df.copy()
    nazwa_strip = nazwa.strip()
    
    filtr = df_nowy["nazwa"].str.lower() == nazwa_strip.lower()
    
    if not filtr.any():
        raise ValueError(f"Błąd: Towar '{nazwa_strip}' nie istnieje w magazynie!")
        
    indeks = df_nowy[filtr].index[0]
    obecna_ilosc = df_nowy.loc[indeks, "liczba"]
    
    if obecna_ilosc < n:
        raise ValueError(f"Błąd: Brak wystarczającej ilości towaru '{nazwa_strip}'! Dostępne: {obecna_ilosc}, żądane: {n}.")
        
    # Aktualizacja stanu (stan zero jest dozwolony i towar zostaje w tabeli)
    df_nowy.loc[indeks, "liczba"] = obecna_ilosc - n
    return df_nowy

def podsumowanie_magazynu(df: pd.DataFrame) -> dict:
    """
    Dodatkowa funkcja analityczna (wymóg 6):
    Zwraca podstawowe statystyki magazynu.
    """
    laczna_ilosc = int(df["liczba"].sum())
    liczba_pozycji = len(df)
    # Towary o stanie równym zero
    braki = df[df["liczba"] == 0]["nazwa"].tolist()
    
    return {
        "laczna_ilosc": laczna_ilosc,
        "liczba_pozycji": liczba_pozycji,
        "braki": braki
    }
