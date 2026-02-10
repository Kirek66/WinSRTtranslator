import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import json
import os
import threading
import sys
from PIL import Image, ImageTk

from translator import translate_files
from prompt_profiles import PROFILES, DEFAULT_PROFILE

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

SETTINGS_FILE = "settings_win.json"

class TranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("WinSRTtranslator v1.0.2")
        self.root.geometry("620x650")
        self.root.resizable(False, False)

        try:
            root.iconbitmap(resource_path("icon.ico"))
        except:
            pass

        self.settings = self.load_settings()
        self.setup_ui()

    def load_settings(self):
        if os.path.exists(SETTINGS_FILE):
            try:
                with open(SETTINGS_FILE, "r") as f:
                    return json.load(f)
            except:
                pass
        return {"api_key": "", "model": "GPT-4o-mini", "profile": DEFAULT_PROFILE, "clean_sdh": False}

    def save_settings(self):
        self.settings["api_key"] = self.api_entry.get().strip()
        self.settings["model"] = self.model_combo.get()
        self.settings["profile"] = self.profile_combo.get()
        self.settings["clean_sdh"] = self.clean_sdh_var.get()
        with open(SETTINGS_FILE, "w") as f:
            json.dump(self.settings, f, indent=2)

    def toggle_api_visibility(self):
        if self.api_entry.cget('show') == '':
            self.api_entry.config(show='*')
            self.show_btn.config(text="👁 Pokaż")
        else:
            self.api_entry.config(show='')
            self.show_btn.config(text="🙈 Ukryj")

    def show_info(self):
        info_text = (
            "Ten translator powstał dlatego, iż dostępne free (ale i płatne) modele AI "
            "w większości nie przetłumaczą dołączanych plików .SRT w całości, dzielą je na porcje "
            "albo wręcz twierdzą, że nie tłumaczą napisów lub liczba znaków jest za duża.\n\n"
            "W translatorze zastosowałem szereg promptów, które maksymalnie usprawniają "
            "tłumaczenie z języka angielskiego na polski - język jest w miarę potoczny, "
            "model językowy lepiej tłumaczy idiomy, mniej myli płcie itp. itd. Szybkość tłumaczenia "
            "nie oszałamia, ale chodziło o to, aby wysyłane, tłumaczone i odbierane było więcej "
            "linii z pliku, aby GPT korzystał z kontekstu dialogów i akcji.\n\n"
            "Program tłumaczy wszystkie napisy zgromadzone w wybranym katalogu, wznawia "
            "również przerwane tłumaczenia. Zapisuje je z dodatkiem PL w nazwie pliku.\n\n"
            "Program jest podłączony do GPT-4, który dobrze sprawdza się w roli tłumacza i jest tani. "
            "Wystarczy tylko wykupić sobie w OpenAI dostęp do API Key za kilka dolarów, "
            "wprowadzić go do programu i mamy za tę kwotę możliwość bardzo przyzwoitego "
            "przetłumaczenia co najmniej kilkuset plików z napisami.\n\n"
            "Jak zdobyć API Key? Wejdź na stronę: https://platform.openai.com. Zaloguj się "
            "na to samo konto, którego używasz w ChatGPT (lub załóż, gdy nie masz). Kliknij "
            "ikonę profilu (prawy górny róg). Wybierz View API keys/API keys. Kliknij Create "
            "new secret key. Skopiuj klucz od razu (zaczyna się zwykle od sk-...). "
            "Tego klucza później nie da się podejrzeć, tylko usunąć i wygenerować nowy. "
            "Więc lepiej sobie go zachować w pliku.\n\n"
            "Życzę dobrej zabawy."
        )
        messagebox.showinfo("Informacje o programie", info_text)

    def setup_ui(self):
        top_bar = tk.Frame(self.root)
        top_bar.pack(fill="x", padx=25, pady=(15, 5))
        
        try:
            logo_path = resource_path("icon.ico")
            img = Image.open(logo_path)
            img = img.resize((32, 32), Image.Resampling.LANCZOS)
            self.logo_img = ImageTk.PhotoImage(img)
            logo_label = tk.Label(top_bar, image=self.logo_img)
            logo_label.pack(side="left", padx=(0, 10))
        except:
            pass

        title_label = tk.Label(top_bar, text="WinSRTtranslator by Ireneusz Kutrzuba", 
                               font=("Arial", 11, "bold"))
        title_label.pack(side="left", pady=10)
        
        tk.Button(top_bar, text="ℹ Informacje", command=self.show_info, bg="#F2B705", 
                  fg="black", font=("Arial", 9, "bold"), relief="raised").pack(side="right", pady=10)

        api_frame = tk.Frame(self.root)
        api_frame.pack(fill="x", padx=25, pady=5)
        tk.Label(api_frame, text="Twój OpenAI API Key:", font=("Arial", 9)).pack(anchor="w")
        entry_inner_frame = tk.Frame(api_frame)
        entry_inner_frame.pack(fill="x", pady=2)
        self.api_entry = tk.Entry(entry_inner_frame, font=("Consolas", 10), show="*")
        self.api_entry.insert(0, self.settings.get("api_key", ""))
        self.api_entry.pack(side="left", fill="x", expand=True, ipady=3)
        self.show_btn = tk.Button(entry_inner_frame, text="👁 Pokaż", command=self.toggle_api_visibility, font=("Arial", 8), width=8)
        self.show_btn.pack(side="right", padx=(5, 0))

        selection_frame = tk.Frame(self.root)
        selection_frame.pack(fill="x", padx=25, pady=15)
        
        model_sub = tk.Frame(selection_frame)
        model_sub.pack(side="left", fill="x", expand=True)
        # --- ZMIANA ETYKIETY ---
        tk.Label(model_sub, text="Wybierz model OpenAI:").pack(anchor="w")
        # --- ZMIANA NAZW MODELI NA WIELKIE LITERY ---
        self.model_combo = ttk.Combobox(model_sub, values=["GPT-4o-mini", "GPT-4o"], state="readonly")
        
        saved_model = self.settings.get("model", "GPT-4o-mini")
        if saved_model == "gpt-4o-mini": saved_model = "GPT-4o-mini"
        if saved_model == "gpt-4o": saved_model = "GPT-4o"
        
        self.model_combo.set(saved_model)
        self.model_combo.pack(anchor="w", pady=2)

        style_sub = tk.Frame(selection_frame)
        style_sub.pack(side="right", fill="x", expand=True)
        tk.Label(style_sub, text="Wybierz styl tłumaczenia:").pack(anchor="w")
        self.profile_combo = ttk.Combobox(style_sub, values=list(PROFILES.keys()), state="readonly")
        self.profile_combo.set(self.settings.get("profile", DEFAULT_PROFILE))
        self.profile_combo.pack(anchor="w", pady=2)

        self.clean_sdh_var = tk.BooleanVar(value=self.settings.get("clean_sdh", False))
        self.sdh_check = tk.Checkbutton(self.root, text="Usuwaj piosenki i opisy dla niesłyszących [SDH]", 
                                       variable=self.clean_sdh_var, font=("Arial", 9))
        self.sdh_check.pack(anchor="w", padx=25, pady=5)

        tk.Frame(self.root, height=1, bg="#ddd").pack(fill="x", padx=25, pady=10)
        
        folder_frame = tk.Frame(self.root)
        folder_frame.pack(fill="x", padx=25, pady=10)
        self.folder_path = tk.StringVar(value="Wybierz folder z napisami...")
        tk.Label(folder_frame, textvariable=self.folder_path, fg="#757575", font=("Arial", 8, "italic")).pack(pady=2)
        tk.Button(folder_frame, text="📁 WYBIERZ FOLDER Z NAPISAMI SRT", command=self.browse_folder, bg="#0277BD", fg="white", height=2, font=("Arial", 10, "bold"), relief="flat").pack(fill="x")

        progress_frame = tk.Frame(self.root)
        progress_frame.pack(fill="x", padx=25, pady=10)
        self.progress_label = tk.Label(progress_frame, text="Oczekiwanie na start...", font=("Arial", 9))
        self.progress_label.pack()
        self.progress_bar = ttk.Progressbar(progress_frame, orient="horizontal", length=500, mode="determinate")
        self.progress_bar.pack(fill="x", pady=5)

        self.start_btn = tk.Button(self.root, text="🚀 ROZPOCZNIJ TŁUMACZENIE", command=self.start_thread, bg="#2E7D32", fg="white", font=("Arial", 12, "bold"), height=2, relief="flat")
        self.start_btn.pack(fill="x", padx=25, pady=20)

    def browse_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_path.set(folder)

    def start_thread(self):
        threading.Thread(target=self.run_translation, daemon=True).start()

    def run_translation(self):
        api_key = self.api_entry.get().strip()
        folder = self.folder_path.get()
        if not api_key or "Wybierz folder" in folder:
            messagebox.showwarning("Brak danych", "Podaj klucz API oraz wybierz folder!")
            return

        self.save_settings()
        
        # Konwersja wybranego modelu z GUI na format akceptowany przez API OpenAI
        model_mapping = {
            "GPT-4o-mini": "gpt-4o-mini",
            "GPT-4o": "gpt-4o"
        }
        api_model_name = model_mapping.get(self.model_combo.get(), "gpt-4o-mini")

        try:
            files = [f for f in os.listdir(folder) if f.lower().endswith(".srt") and not f.lower().endswith(".pl.srt")]
        except:
            messagebox.showerror("Błąd", "Nie można otworzyć folderu.")
            return

        if not files:
            messagebox.showinfo("Brak plików", "Nie znaleziono nowych napisów.")
            return

        self.start_btn.config(state="disabled", text="⏳ TŁUMACZENIE...")
        
        try:
            def update_progress(current_val, current_file):
                percent = int((current_val / len(files)) * 100)
                self.progress_bar["value"] = percent
                self.progress_label.config(text=f"Tłumaczę: {current_file}")
                self.root.update_idletasks()

            count = translate_files(api_key, folder, files, update_progress, 
                                    self.settings["profile"], api_model_name, 
                                    clean_sdh=self.clean_sdh_var.get())
            
            self.progress_bar["value"] = 100
            self.progress_label.config(text="Zakończono!")
            messagebox.showinfo("Sukces!", f"Zakończono tłumaczenie.\nPrzetłumaczono plików: {count}")
        except Exception as e:
            messagebox.showerror("Błąd", f"Wystąpił problem: {str(e)}")
        
        self.start_btn.config(state="normal", text="🚀 ROZPOCZNIJ TŁUMACZENIE")

if __name__ == "__main__":
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()