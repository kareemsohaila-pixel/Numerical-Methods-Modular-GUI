import tkinter as tk
from tkinter import ttk
from gui_tabs import TabsManager
from graph_engine import draw_graph

class NumericalApp(tk.Tk, TabsManager):
    def __init__(self):
        super().__init__()
        self.title("Numerical Methods Suite | Sohaila Kareem Zayton")
        self.geometry("1200x760")
        self.is_dark = True
        self.last_plots = {}

        self.style = ttk.Style(self)
        self.style.theme_use("clam")

        self.build_header()
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=14, pady=8)

        self.build_root_tab()
        self.build_jacobi_tab()
        self.build_interp_tab()
        self.build_reg_tab()

        self.apply_theme()

    def build_header(self):
        self.header = tk.Frame(self, pady=12, padx=16)
        self.header.pack(fill="x")
        self.title_lbl = tk.Label(self.header, text="🧮 Numerical Methods Solver & Visualizer | حاسبة الطرق العددية", font=("Segoe UI", 15, "bold"))
        self.title_lbl.pack(side="left")

        self.theme_btn = tk.Button(self.header, text="☀️ Light Mode | نهاري", command=self.toggle_theme, font=("Segoe UI", 10, "bold"), padx=12, pady=4, relief="flat", cursor="hand2")
        self.theme_btn.pack(side="right")

        self.sub_lbl = tk.Label(self.header, text="Developed by Sohaila Kareem Zayton", font=("Segoe UI", 10))
        self.sub_lbl.pack(side="right", padx=15)

    def toggle_theme(self):
        self.is_dark = not self.is_dark
        self.theme_btn.config(text="☀️ Light Mode | نهاري" if self.is_dark else "🌙 Dark Mode | ليلي")
        self.apply_theme()
        for key, (canvas, kwargs) in self.last_plots.items():
            draw_graph(canvas, self.is_dark, **kwargs)

    def apply_theme(self):
        bg = "#0f121a" if self.is_dark else "#f1f5f9"
        card = "#181d29" if self.is_dark else "#ffffff"
        fg = "#f8fafc" if self.is_dark else "#0f172a"
        accent = "#6366f1"

        self.configure(bg=bg)
        self.header.configure(bg=card)
        self.title_lbl.configure(bg=card, fg=fg)
        self.sub_lbl.configure(bg=card, fg="#94a3b8" if self.is_dark else "#64748b")
        self.theme_btn.configure(bg=accent, fg="white")

        self.style.configure("TFrame", background=bg)
        self.style.configure("TLabel", background=bg, foreground=fg, font=("Segoe UI", 10))
        self.style.configure("TNotebook", background=bg, borderwidth=0)
        self.style.configure("TNotebook.Tab", background=card, foreground=fg, padding=[12, 7], font=("Segoe UI", 10, "bold"))
        self.style.map("TNotebook.Tab", background=[("selected", accent)], foreground=[("selected", "white")])
        self.style.configure("Treeview", background=card, foreground=fg, fieldbackground=card, rowheight=25, font=("Consolas", 9))
        self.style.configure("Treeview.Heading", background=accent, foreground="white", font=("Segoe UI", 9, "bold"))

        for txt_widget in [self.mat_a_txt, self.vec_b_txt, self.interp_res]:
            txt_widget.configure(bg=card, fg=fg, insertbackground=fg, relief="solid", borderwidth=1)

        for c in [self.root_canvas, self.interp_canvas, self.reg_canvas]:
            c.configure(bg="#161b26" if self.is_dark else "#ffffff")

if __name__ == "__main__":
    app = NumericalApp()
    app.mainloop()