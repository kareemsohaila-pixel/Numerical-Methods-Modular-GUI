import tkinter as tk
from tkinter import ttk, messagebox
import math

from root_finding import make_func, solve_bisection, solve_newton, solve_secant
from linear_and_curves import solve_jacobi, solve_lagrange, solve_newton_interp, solve_linear_regression
from graph_engine import draw_graph

class TabsManager:
    def build_root_tab(self):
        tab = ttk.Frame(self.notebook, padding=12)
        self.notebook.add(tab, text="1. Root-Finding | إيجاد الجذور")

        top = ttk.Frame(tab)
        top.pack(fill="x", pady=4)

        ttk.Label(top, text="Function f(x) | الدالة:").grid(row=0, column=0, padx=5, sticky="w")
        self.func_entry = ttk.Entry(top, width=25, font=("Consolas", 11))
        self.func_entry.insert(0, "x^3 - x - 2")
        self.func_entry.grid(row=0, column=1, padx=5)

        ttk.Label(top, text="Method | الطريقة:").grid(row=0, column=2, padx=5)
        self.method_var = tk.StringVar(value="Compare All 3 | مقارنة الكل")
        method_cb = ttk.Combobox(
            top,
            textvariable=self.method_var,
            values=["Bisection | التنصيف", "Newton-Raphson | نيوتن رافسون", "Secant | القاطع", "Compare All 3 | مقارنة الكل"],
            state="readonly",
            width=26
        )
        method_cb.grid(row=0, column=3, padx=5)

        ttk.Label(top, text="a / x0 (البداية):").grid(row=1, column=0, padx=5, pady=8, sticky="w")
        self.a_entry = ttk.Entry(top, width=12)
        self.a_entry.insert(0, "1")
        self.a_entry.grid(row=1, column=1, sticky="w", padx=5)

        ttk.Label(top, text="b / x1 (النهاية):").grid(row=1, column=2, padx=5)
        self.b_entry = ttk.Entry(top, width=12)
        self.b_entry.insert(0, "2")
        self.b_entry.grid(row=1, column=3, sticky="w", padx=5)

        ttk.Label(top, text="Tolerance % | الخطأ:").grid(row=1, column=4, padx=5)
        self.tol_entry = ttk.Entry(top, width=10)
        self.tol_entry.insert(0, "0.01")
        self.tol_entry.grid(row=1, column=5, padx=5)

        solve_btn = tk.Button(top, text="▶ Calculate & Plot | احسب وارسم", command=self.run_root_gui, bg="#10b981", fg="white", font=("Segoe UI", 10, "bold"), padx=14, pady=5, relief="flat", cursor="hand2")
        solve_btn.grid(row=0, column=4, columnspan=2, padx=10)

        self.root_res_lbl = ttk.Label(tab, text="Enter equation and click Calculate & Plot | أدخل المعادلة واضغط احسب وارسم", font=("Segoe UI", 11, "bold"))
        self.root_res_lbl.pack(fill="x", pady=6)

        split = ttk.Frame(tab)
        split.pack(fill="both", expand=True)

        cols = ("Col1", "Col2", "Col3", "Col4", "Col5", "Col6")
        self.root_tree = ttk.Treeview(split, columns=cols, show="headings", height=15)
        for c in cols:
            self.root_tree.heading(c, text=c)
            self.root_tree.column(c, width=105, anchor="center")
        self.root_tree.pack(side="left", fill="both", expand=True, padx=(0, 8))

        self.root_canvas = tk.Canvas(split, width=420, height=340, highlightthickness=1, highlightbackground="#334155")
        self.root_canvas.pack(side="right", fill="both", expand=True)

    def run_root_gui(self):
        try:
            expr_str = self.func_entry.get()
            f = make_func(expr_str)
            a = float(self.a_entry.get())
            b = float(self.b_entry.get())
            tol = float(self.tol_entry.get())
            m = self.method_var.get()

            self.root_tree.delete(*self.root_tree.get_children())
            plot_root = None

            if m.startswith("Bisection"):
                headers = ("Iter", "a", "b", "xr", "f(xr)", "Error %")
                rows, root = solve_bisection(f, a, b, tol, 50)
                plot_root = root
                self.root_res_lbl.config(text=f"✅ Bisection Root (الجذر) = {root:.6f}  |  Iterations (الخطوات) = {len(rows)}")
            elif m.startswith("Newton-Raphson"):
                headers = ("Iter", "x_i", "f(x_i)", "f'(x_i)", "x_new", "Error %")
                rows, root = solve_newton(f, a, tol, 50)
                plot_root = root
                self.root_res_lbl.config(text=f"✅ Newton-Raphson Root (from x0={a}) = {root:.6f}  |  Iterations = {len(rows)}")
            elif m.startswith("Secant"):
                headers = ("Iter", "x_{i-1}", "x_i", "x_{i+1}", "f(x_{i+1})", "Error %")
                rows, root = solve_secant(f, a, b, tol, 50)
                plot_root = root
                self.root_res_lbl.config(text=f"✅ Secant Root (الجذر) = {root:.6f}  |  Iterations (الخطوات) = {len(rows)}")
            else:
                headers = ("Method", "Input", "Root", "Iters", "Error", "Status")
                rows = []
                for name, fn in [
                    ("Bisection", lambda: solve_bisection(f, a, b, tol, 50)),
                    ("Newton-Raphson", lambda: solve_newton(f, a, tol, 50)),
                    ("Secant", lambda: solve_secant(f, a, b, tol, 50))
                ]:
                    try:
                        r_list, rt = fn()
                        if plot_root is None:
                            plot_root = rt
                        rows.append((name, f"[{a},{b}]" if name != "Newton-Raphson" else f"x0={a}", f"{rt:.5f}", len(r_list), r_list[-1][-1], "OK ✅"))
                    except Exception:
                        rows.append((name, "-", "-", "-", "-", "Failed ❌"))
                self.root_res_lbl.config(text="📊 Comparison of All 3 Methods | مقارنة شاملة بين الطرق الثلاثة:")

            for idx, h in enumerate(headers):
                self.root_tree.heading(f"Col{idx+1}", text=h)
            for r in rows:
                self.root_tree.insert("", "end", values=r)

            center = plot_root if plot_root is not None else (a + b) / 2.0
            span = max(abs(b - a), 2.5)
            curve = []
            for i in range(121):
                xv = (center - span) + (2 * span * i / 120)
                try:
                    yv = f(xv)
                    if math.isfinite(yv) and abs(yv) < 1e5:
                        curve.append((xv, yv))
                except Exception:
                    pass

            kwargs = {
                "curve_pts": curve,
                "highlight_pt": (plot_root, 0.0) if plot_root is not None else None,
                "title": f"f(x) = {expr_str}  (Root Marker 🔴)"
            }
            self.last_plots["root"] = (self.root_canvas, kwargs)
            draw_graph(self.root_canvas, self.is_dark, **kwargs)

        except Exception as e:
            messagebox.showerror("Error | خطأ", str(e))

    def build_jacobi_tab(self):
        tab = ttk.Frame(self.notebook, padding=15)
        self.notebook.add(tab, text="2. Jacobi Method | طريقة جاكوبي")

        ttk.Label(tab, text="Enter Matrix A (space-separated rows) & Vector b | أدخل المصفوفة A ومتجه النواتج b:").pack(anchor="w")
        frame = ttk.Frame(tab)
        frame.pack(fill="x", pady=8)

        self.mat_a_txt = tk.Text(frame, width=35, height=4, font=("Consolas", 11))
        self.mat_a_txt.insert("1.0", "10 -1 2\n-1 11 -1\n2 -1 10")
        self.mat_a_txt.pack(side="left", padx=5)

        self.vec_b_txt = tk.Text(frame, width=15, height=4, font=("Consolas", 11))
        self.vec_b_txt.insert("1.0", "6\n25\n-11")
        self.vec_b_txt.pack(side="left", padx=5)

        btn = tk.Button(frame, text="▶ Solve Jacobi | حل النظام", command=self.run_jacobi_gui, bg="#10b981", fg="white", font=("Segoe UI", 10, "bold"), padx=15, pady=10, relief="flat", cursor="hand2")
        btn.pack(side="left", padx=15)

        self.jacobi_lbl = ttk.Label(tab, text="", font=("Segoe UI", 11, "bold"))
        self.jacobi_lbl.pack(anchor="w", pady=5)

        self.jacobi_tree = ttk.Treeview(tab, show="headings", height=12)
        self.jacobi_tree.pack(fill="both", expand=True)

    def run_jacobi_gui(self):
        try:
            A = [[float(num) for num in line.split()] for line in self.mat_a_txt.get("1.0", "end").strip().splitlines() if line.strip()]
            b = [float(line.strip()) for line in self.vec_b_txt.get("1.0", "end").strip().splitlines() if line.strip()]
            rows, sol = solve_jacobi(A, b, 0.01, 50)

            cols = ["Iter | التكرار"] + [f"x{i+1}" for i in range(len(b))] + ["Max Error % | الخطأ"]
            self.jacobi_tree.delete(*self.jacobi_tree.get_children())
            self.jacobi_tree["columns"] = cols
            for c in cols:
                self.jacobi_tree.heading(c, text=c)
                self.jacobi_tree.column(c, width=120, anchor="center")
            for r in rows:
                self.jacobi_tree.insert("", "end", values=r)

            sol_str = "  |  ".join([f"x{i+1} = {val:.5f}" for i, val in enumerate(sol)])
            self.jacobi_lbl.config(text=f"✅ Final Solution (الحل النهائي): {sol_str}")
        except Exception as e:
            messagebox.showerror("Error | خطأ", str(e))

    def build_interp_tab(self):
        tab = ttk.Frame(self.notebook, padding=12)
        self.notebook.add(tab, text="3. Interpolation | الاستكمال")

        top = ttk.Frame(tab)
        top.pack(fill="x", pady=4)

        ttk.Label(top, text="X Values | قيم X:").grid(row=0, column=0, sticky="w", padx=5)
        self.ix_entry = ttk.Entry(top, width=30, font=("Consolas", 11))
        self.ix_entry.insert(0, "1 2 3 4")
        self.ix_entry.grid(row=0, column=1, padx=5)

        ttk.Label(top, text="Y Values | قيم Y:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.iy_entry = ttk.Entry(top, width=30, font=("Consolas", 11))
        self.iy_entry.insert(0, "1 4 9 16")
        self.iy_entry.grid(row=1, column=1, padx=5)

        ttk.Label(top, text="Target x | قيمة x:").grid(row=0, column=2, padx=8)
        self.itarget_entry = ttk.Entry(top, width=12, font=("Consolas", 11))
        self.itarget_entry.insert(0, "2.5")
        self.itarget_entry.grid(row=0, column=3, padx=5)

        tk.Button(top, text="▶ Interpolate & Plot | احسب وارسم", command=self.run_interp_gui, bg="#10b981", fg="white", font=("Segoe UI", 10, "bold"), padx=15, pady=6, relief="flat", cursor="hand2").grid(row=0, column=4, rowspan=2, padx=12)

        split = ttk.Frame(tab)
        split.pack(fill="both", expand=True, pady=6)

        self.interp_res = tk.Text(split, width=52, height=15, font=("Consolas", 10))
        self.interp_res.pack(side="left", fill="both", expand=True, padx=(0, 8))

        self.interp_canvas = tk.Canvas(split, width=420, height=340, highlightthickness=1, highlightbackground="#334155")
        self.interp_canvas.pack(side="right", fill="both", expand=True)

    def run_interp_gui(self):
        try:
            xs = [float(v) for v in self.ix_entry.get().split()]
            ys = [float(v) for v in self.iy_entry.get().split()]
            xt = float(self.itarget_entry.get())
            lag_val = solve_lagrange(xs, ys, xt)
            newt_val, table = solve_newton_interp(xs, ys, xt)

            out = f"✅ Lagrange Result:        f({xt}) = {lag_val:.6f}\n"
            out += f"✅ Newton Divided Diff:    f({xt}) = {newt_val:.6f}\n\n"
            out += "📊 Divided Difference Table | جدول الفروق:\n" + "-" * 48 + "\n"
            for r in table:
                out += " ".join([f"{val:9.3f}" for val in r]) + "\n"

            self.interp_res.delete("1.0", "end")
            self.interp_res.insert("1.0", out)

            xmin, xmax = min(min(xs), xt), max(max(xs), xt)
            curve = [(xmin + (xmax - xmin) * i / 80, solve_lagrange(xs, ys, xmin + (xmax - xmin) * i / 80)) for i in range(81)]
            kwargs = {
                "curve_pts": curve,
                "scatter_pts": list(zip(xs, ys)),
                "highlight_pt": (xt, lag_val),
                "title": f"Interpolating Polynomial & Target f({xt}) 🔴"
            }
            self.last_plots["interp"] = (self.interp_canvas, kwargs)
            draw_graph(self.interp_canvas, self.is_dark, **kwargs)

        except Exception as e:
            messagebox.showerror("Error | خطأ", str(e))

    def build_reg_tab(self):
        tab = ttk.Frame(self.notebook, padding=12)
        self.notebook.add(tab, text="4. Regression | الانحدار الخطي")

        top = ttk.Frame(tab)
        top.pack(fill="x", pady=4)

        ttk.Label(top, text="X Values | قيم X:").grid(row=0, column=0, sticky="w", padx=5)
        self.rx_entry = ttk.Entry(top, width=30, font=("Consolas", 11))
        self.rx_entry.insert(0, "1 2 3 4 5")
        self.rx_entry.grid(row=0, column=1, padx=5)

        ttk.Label(top, text="Y Values | قيم Y:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.ry_entry = ttk.Entry(top, width=30, font=("Consolas", 11))
        self.ry_entry.insert(0, "2.1 3.9 6.2 7.8 10.1")
        self.ry_entry.grid(row=1, column=1, padx=5)

        ttk.Label(top, text="Predict y at x = | توقع عند:").grid(row=0, column=2, padx=8)
        self.rpred_entry = ttk.Entry(top, width=12, font=("Consolas", 11))
        self.rpred_entry.insert(0, "6")
        self.rpred_entry.grid(row=0, column=3, padx=5)

        tk.Button(top, text="▶ Fit & Plot | احسب وارسم", command=self.run_reg_gui, bg="#10b981", fg="white", font=("Segoe UI", 10, "bold"), padx=15, pady=6, relief="flat", cursor="hand2").grid(row=0, column=4, rowspan=2, padx=12)

        split = ttk.Frame(tab)
        split.pack(fill="both", expand=True, pady=6)

        self.reg_res = ttk.Label(split, text="Enter data and click Fit & Plot | أدخل البيانات واضغط احسب وارسم", font=("Segoe UI", 11, "bold"), justify="left")
        self.reg_res.pack(side="left", anchor="n", padx=10, pady=20)

        self.reg_canvas = tk.Canvas(split, width=480, height=340, highlightthickness=1, highlightbackground="#334155")
        self.reg_canvas.pack(side="right", fill="both", expand=True)

    def run_reg_gui(self):
        try:
            xs = [float(v) for v in self.rx_entry.get().split()]
            ys = [float(v) for v in self.ry_entry.get().split()]
            xp = float(self.rpred_entry.get())
            a0, a1, r2 = solve_linear_regression(xs, ys)
            yp = a0 + a1 * xp

            self.reg_res.config(
                text=f"✅ Best-Fit Equation (معادلة الانحدار):\n"
                     f"    y = {a0:.4f} + {a1:.4f}x\n\n"
                     f"📊 Determination Coefficient (R²):\n"
                     f"    R² = {r2:.5f}\n\n"
                     f"🎯 Predicted Value at x = {xp}:\n"
                     f"    y = {yp:.5f}"
            )

            xmin, xmax = min(min(xs), xp), max(max(xs), xp)
            line_pts = [(xmin, a0 + a1 * xmin), (xmax, a0 + a1 * xmax)]
            kwargs = {
                "curve_pts": line_pts,
                "scatter_pts": list(zip(xs, ys)),
                "highlight_pt": (xp, yp),
                "title": f"Linear Regression Fit & Prediction ({xp}, {yp:.2f}) 🔴"
            }
            self.last_plots["reg"] = (self.reg_canvas, kwargs)
            draw_graph(self.reg_canvas, self.is_dark, **kwargs)

        except Exception as e:
            messagebox.showerror("Error | خطأ", str(e))