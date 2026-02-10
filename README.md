# WinSRTtranslator v1.0.2

**WinSRTtranslator** to zaawansowane narzędzie do automatycznego tłumaczenia napisów filmowych (format .SRT) z języka angielskiego na polski, wykorzystujące potężne modele językowe **OpenAI GPT**.

Program powstał z myślą o miłośnikach kina, którzy szukają tłumaczeń wysokiej jakości, zachowujących kontekst dialogów, naturalność języka oraz poprawność gramatyczną (m.in. rozpoznawanie płci na podstawie kontekstu).

## 🚀 Główne funkcje
- **Inteligentne tłumaczenie**: Wykorzystanie GPT-4o oraz GPT-4o-mini dla zapewnienia płynnych i naturalnych dialogów.
- **Funkcja Wznawiania (Resume)**: Program zapisuje postęp tłumaczenia. W przypadku przerwania pracy, wznawia ją od ostatniej linii, oszczędzając czas i środki na API.
- **Czyszczenie napisów (SDH)**: Możliwość automatycznego usuwania tekstów piosenek (nutek) oraz opisów dla niesłyszących (np. `[śmiech]`, `[krzyk]`, `MAN:`).
- **Przetwarzanie seryjne**: Wskaż folder, a program przetłumaczy wszystkie znajdujące się w nim pliki SRT jeden po drugim.
- **Bezpieczeństwo**: Program tworzy nowe pliki z dopiskiem `.PL.srt`, nie nadpisując oryginałów.

## 🛠️ Jak zacząć?
1. **Pobierz gotowy instalator**: Znajdziesz go w sekcji [Releases](https://github.com/TWÓJ_LOGIN/WinSRTtranslator/releases).
2. **Zainstaluj program**: Zalecane jest uruchamianie jako Administrator, aby aplikacja mogła bez przeszkód zapisywać ustawienia i postępy w swoim folderze.
3. **Zasil konto OpenAI**: Wejdź na [platform.openai.com](https://platform.openai.com), przejdź do sekcji *Settings -> Billing* i doładuj konto kwotą minimum 5 USD. Bez tego wygenerowanie działającego klucza API nie będzie możliwe.
4. **Uzyskaj klucz API**: Po doładowaniu konta przejdź do zakładki *API Keys*, stwórz nowy klucz i skopiuj go (zaczyna się od `sk-...`).
5. **Konfiguracja**: Wklej klucz w oknie programu, wybierz folder z napisami i naciśnij przycisk tłumaczenia.
## 💰 Koszty korzystania
Program wymaga własnego klucza API OpenAI. Dzięki zastosowaniu modelu `gpt-4o-mini`, koszt tłumaczenia jest bardzo niski – doładowanie konta kwotą 5$ pozwala na przetłumaczenie setek plików z napisami.

## 👨‍💻 Autor
Program stworzony przez **Ireneusza Kutrzubę**.

---
*Życzę udanych seansów z najlepszymi napisami!*

