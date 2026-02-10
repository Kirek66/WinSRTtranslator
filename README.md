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
1. Pobierz gotowy instalator z sekcji [Releases](https://github.com/TWÓJ_LOGIN/WinSRTtranslator/releases).
2. Zainstaluj program (zalecane uruchamianie jako Administrator, aby program mógł zapisywać ustawienia).
3. Uzyskaj własny klucz **API OpenAI** na stronie [platform.openai.com](https://platform.openai.com).
4. Wklej klucz w programie, wybierz folder z napisami i zacznij tłumaczenie!

## 💰 Koszty korzystania
Program wymaga własnego klucza API OpenAI. Dzięki zastosowaniu modelu `gpt-4o-mini`, koszt tłumaczenia jest bardzo niski – doładowanie konta kwotą 5$ pozwala na przetłumaczenie setek plików z napisami.

## 👨‍💻 Autor
Program stworzony przez **Ireneusza Kutrzubę**.

---
*Życzę udanych seansów z najlepszymi napisami!*
