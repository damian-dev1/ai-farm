import tkinter as tk
from tkinter import ttk, messagebox
class AIConfigForm(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AI API Studio Config")
        self.geometry("550x750")
        self.providers = []
        self.provider_tabs = {}
        self.model_tabs = {}
        self.model_frames = {}
        self._build_ui()
    def _build_ui(self):
        top_frame = ttk.Frame(self)
        top_frame.pack(fill="x", padx=10, pady=5)
        ttk.Label(top_frame, text="Default Provider:").pack(side="left")
        self.default_provider = tk.StringVar()
        self.default_provider_menu = ttk.Combobox(top_frame, textvariable=self.default_provider, values=self.providers)
        self.default_provider_menu.pack(side="left", padx=5)
        ttk.Button(top_frame, text="Add Provider", command=self._add_provider).pack(side="left", padx=10)
        self.provider_notebook = ttk.Notebook(self)
        self.provider_notebook.pack(fill="both", expand=True, padx=10, pady=10)
        ttk.Button(self, text="Save Config", command=self._save_config).pack(pady=10)
    def _add_provider(self):
        provider_name = f"provider_{len(self.providers)+1}"
        self.providers.append(provider_name)
        self.default_provider_menu["values"] = self.providers
        self.default_provider.set(provider_name)
        frame = ttk.Frame(self.provider_notebook)
        self.provider_notebook.add(frame, text=provider_name)
        self.provider_tabs[provider_name] = frame
        ttk.Label(frame, text="Base URL:").pack(anchor="w", padx=5)
        ttk.Entry(frame).pack(fill="x", padx=5)
        ttk.Label(frame, text="API Keys (comma-separated):").pack(anchor="w", padx=5)
        ttk.Entry(frame).pack(fill="x", padx=5)
        ttk.Label(frame, text="Methods:").pack(anchor="w", padx=5)
        ttk.Combobox(frame, values=["GET", "POST"]).pack(fill="x", padx=5)
        ttk.Label(frame, text="Models:").pack(anchor="w", padx=5, pady=(10, 0))
        control_frame = ttk.Frame(frame)
        control_frame.pack(fill="x", padx=5)
        ttk.Button(control_frame, text="Add Model", command=lambda p=provider_name: self._add_model(p)).pack(side="left")
        ttk.Button(control_frame, text="Remove Selected", command=lambda p=provider_name: self._remove_model(p)).pack(side="left", padx=5)
        model_tabs = ttk.Notebook(frame)
        model_tabs.pack(fill="both", expand=True, padx=5, pady=5)
        self.model_tabs[provider_name] = model_tabs
        self.model_frames[provider_name] = {}
    def _add_model(self, provider):
        model_name = f"model_{len(self.model_frames[provider]) + 1}"
        frame = ttk.Frame(self.model_tabs[provider])
        self.model_tabs[provider].add(frame, text=model_name)
        self.model_frames[provider][model_name] = frame
        canvas = tk.Canvas(frame)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scroll_frame = ttk.Frame(canvas)
        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        enabled = tk.BooleanVar(value=True)
        ttk.Checkbutton(scroll_frame, text="Enabled", variable=enabled).pack(anchor="w", padx=5)
        ttk.Label(scroll_frame, text="Description:").pack(anchor="w", padx=5)
        ttk.Entry(scroll_frame).pack(fill="x", padx=5)
        ttk.Label(scroll_frame, text="Preset:").pack(anchor="w", padx=5)
        preset_var = tk.StringVar()
        presets = {
            "Fast Response": {"temperature": 0.3, "max_tokens": 256},
            "High Accuracy": {"temperature": 0.7, "max_tokens": 512}
        }
        preset_menu = ttk.Combobox(scroll_frame, textvariable=preset_var, values=list(presets.keys()))
        preset_menu.pack(fill="x", padx=5)
        ttk.Label(scroll_frame, text="Temperature:").pack(anchor="w", padx=5)
        temp_entry = ttk.Entry(scroll_frame)
        temp_entry.pack(fill="x", padx=5)
        ttk.Label(scroll_frame, text="Max Tokens:").pack(anchor="w", padx=5)
        tokens_entry = ttk.Entry(scroll_frame)
        tokens_entry.pack(fill="x", padx=5)
        def apply_preset(*_):
            preset = presets.get(preset_var.get(), {})
            temp_entry.delete(0, tk.END)
            temp_entry.insert(0, str(preset.get("temperature", "")))
            tokens_entry.delete(0, tk.END)
            tokens_entry.insert(0, str(preset.get("max_tokens", "")))
        preset_menu.bind("<<ComboboxSelected>>", apply_preset)
        advanced_frame = ttk.LabelFrame(scroll_frame, text="Advanced Settings")
        advanced_frame.pack(fill="both", expand=True, padx=5, pady=10)
        for label in ["top_p", "freq_penalty", "pres_penalty", "stop_sequences", "seed", "response_format", "timeout_sec", "stream"]:
            ttk.Label(advanced_frame, text=f"{label}:").pack(anchor="w", padx=5)
            ttk.Entry(advanced_frame).pack(fill="x", padx=5)
    def _remove_model(self, provider):
        tab = self.model_tabs[provider]
        current = tab.index("current")
        if current >= 0:
            tab.forget(current)
            model_name = list(self.model_frames[provider].keys())[current]
            del self.model_frames[provider][model_name]
    def _save_config(self):
        messagebox.showinfo("Save", "Configuration saved!")
if __name__ == "__main__":
    AIConfigForm().mainloop()
