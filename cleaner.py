import re
import sys

def clean_text(text):
    """
    Funkcja czyszcząca tekst zgodnie ze standardami edytorskimi (np. Wikipedia).
    1. Usuwa podwójne spacje.
    2. Zamienia cudzysłowy proste " " na polskie typograficzne „ ”.
    """
    
    # Krok 1: Usuwanie wielokrotnych spacji (zostawia tylko pojedyncze)
    # Używamy wyrażeń regularnych (Regex), bo są szybkie i skuteczne.
    text = re.sub(r'\s+', ' ', text)
    
    # Krok 2: Inteligentna zamiana cudzysłowów
    # Dzielimy tekst po znaku cudzysłowu
    parts = text.split('"')
    new_text = ""
    
    # Pętla sprawdza: parzysty element to otwarcie „, nieparzysty to zamknięcie ”
    for i, part in enumerate(parts):
        if i == len(parts) - 1:
            new_text += part
        elif i % 2 == 0:
            new_text += part + "„"
        else:
            new_text += part + "”"
            
    return new_text.strip()

def count_stats(text):
    """Zwraca liczbę słów i znaków w tekście."""
    words = len(text.split())
    chars = len(text)
    return words, chars

# Główna część programu (uruchamia się tylko, gdy plik jest włączony bezpośrednio)
if __name__ == "__main__":
    input_file = "brudnopis.txt"
    output_file = "artykul_gotowy.txt"

    try:
        # Otwieranie pliku z kodowaniem UTF-8 (ważne dla polskich znaków)
        with open(input_file, 'r', encoding='utf-8') as f:
            raw_text = f.read()
            
        print(f"--- Wczytano plik: {input_file} ---")
        
        # Przetwarzanie
        cleaned_text = clean_text(raw_text)
        words, chars = count_stats(cleaned_text)
        
        # Zapisywanie wyniku
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(cleaned_text)
            
        print(f"--- Sukces! Zapisano do: {output_file} ---")
        print(f"Statystyki: {words} słów, {chars} znaków.")
        
    except FileNotFoundError:
        print(f"Błąd: Nie znaleziono pliku '{input_file}'. Stwórz go i wklej tam tekst do poprawy.")