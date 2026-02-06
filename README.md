# Wiki Text Cleaner 🧹

Proste narzędzie w Pythonie stworzone do automatyzacji edycji tekstów (np. haseł na Wikipedii).

## 🎯 Cel projektu
Jako aktywny redaktor Wikipedii często spotykam się z tekstami, które wymagają formatowania ("sprzątania"). Ten skrypt automatyzuje powtarzalne czynności.

## ⚙️ Funkcjonalności
1. **Korekta interpunkcji:** Zamienia cudzysłowy proste (`"tekst"`) na poprawne polskie cudzysłowy typograficzne (`„tekst”`).
2. **Usuwanie zbędnych spacji:** Redukuje wielokrotne spacje do jednej.
3. **Statystyki:** Zlicza słowa i znaki w przetworzonym tekście.

## 🚀 Jak używać
1. Stwórz plik `brudnopis.txt` i wklej tam surowy tekst.
2. Uruchom skrypt:
   ```bash
   python cleaner.py