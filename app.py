import streamlit as st
import pandas as pd
import magazyn as mag

st.set_page_config(page_title="Magazyn Spożywczy", page_icon="📦")

st.title("📦 System Zarządzania Magazynem")
st.write("Prosta aplikacja do kontroli stanów magazynowych w czasie rzeczywistym.")

# KROK 5: Inicjalizacja sesji - generujemy dane tylko raz na sesję
if "towary" not in st.session_state:
    st.session_state["towary"] = mag.generuj_towary(seed=42)

# Panel formularza operacji
st.subheader("Wprowadź operację")
with st.form(key="operacja_form"):
    # Pole tekstowe na nazwę towaru
    towar_input = st.text_input("Nazwa towaru:", value="").strip()
    
    # Pole numeryczne na ilość (minimum 1, domyślnie 1)
    ilosc_input = st.number_input("Ilość:", min_value=1, value=1, step=1)
    
    # Wybór rodzaju operacji
    typ_operacji = st.radio("Typ operacji:", ["Przyjęcie towaru", "Wydanie towaru"])
    
    # Przycisk zatwierdzający formularz
    submit_button = st.form_submit_button(label="Wykonaj")

# Obsługa wysłania formularza
if submit_button:
    if not towar_input:
        st.error("Błąd: Nazwa towaru nie może być pusta!")
    else:
        try:
            if typ_operacji == "Przyjęcie towaru":
                nowy_stan = mag.przyjecie(st.session_state["towary"], towar_input, ilosc_input)
                st.session_state["towary"] = nowy_stan
                st.success(f"Pomyślnie przyjęto {ilosc_input} szt. towaru '{towar_input}'.")
            else:
                nowy_stan = mag.wydanie(st.session_state["towary"], towar_input, ilosc_input)
                st.session_state["towary"] = nowy_stan
                st.success(f"Pomyślnie wydano {ilosc_input} szt. towaru '{towar_input}'.")
        except ValueError as e:
            # Wyświetlanie błędów biznesowych z funkcji zgodnie z wymogiem
            st.error(str(e))

# Wyświetlanie aktualnego stanu magazynu pod formularzem
st.subheader("Aktualny stan magazynu")
st.dataframe(st.session_state["towary"], use_container_width=True)

# Wykorzystanie dodatkowej funkcji (Statystyki)
stats = mag.podsumowanie_magazynu(st.session_state["towary"])
st.subheader("📊 Statystyki magazynu")
col1, col2 = st.columns(2)
with col1:
    st.metric("Łączna liczba sztuk towarów", stats["laczna_ilosc"])
with col2:
    st.metric("Liczba unikalnych pozycji", stats["liczba_pozycji"])

if stats["braki"]:
    st.warning(f"⚠️ Towary o stanie zero: {', '.join(stats['braki'])}")
else:
    st.info("✅ Wszystkie pozycje magazynowe są obecnie dostępne (stan > 0).")
