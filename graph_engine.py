def draw_graph(canvas, is_dark, curve_pts=None, scatter_pts=None, highlight_pt=None, title="Graph | الرسم البياني"):
    canvas.delete("all")
    canvas.update_idletasks()
    w = max(canvas.winfo_width(), 360)
    h = max(canvas.winfo_height(), 280)
    pad = 42

    bg = "#161b26" if is_dark else "#ffffff"
    grid_col = "#262f42" if is_dark else "#e2e8f0"
    axis_col = "#64748b" if is_dark else "#475569"
    text_col = "#cbd5e1" if is_dark else "#334155"
    curve_col = "#38bdf8" if is_dark else "#4f46e5"

    canvas.configure(bg=bg)

    all_x, all_y = [], []
    if curve_pts:
        all_x.extend([p[0] for p in curve_pts])
        all_y.extend([p[1] for p in curve_pts])
    if scatter_pts:
        all_x.extend([p[0] for p in scatter_pts])
        all_y.extend([p[1] for p in scatter_pts])
    if highlight_pt:
        all_x.append(highlight_pt[0])
        all_y.append(highlight_pt[1])

    if not all_x:
        return

    min_x, max_x = min(all_x), max(all_x)
    min_y, max_y = min(all_y), max(all_y)

    if max_x == min_x:
        min_x -= 1; max_x += 1
    if max_y == min_y:
        min_y -= 1; max_y += 1

    dx = (max_x - min_x) * 0.12
    dy = (max_y - min_y) * 0.15
    min_x -= dx; max_x += dx
    min_y -= dy; max_y += dy

    def to_px(x, y):
        px = pad + ((x - min_x) / (max_x - min_x)) * (w - 2 * pad)
        py = (h - pad) - ((y - min_y) / (max_y - min_y)) * (h - 2 * pad)
        return px, py

    for i in range(5):
        gx = pad + i * (w - 2 * pad) / 4
        gy = pad + i * (h - 2 * pad) / 4
        canvas.create_line(gx, pad, gx, h - pad, fill=grid_col, dash=(2, 3))
        canvas.create_line(pad, gy, w - pad, gy, fill=grid_col, dash=(2, 3))
        val_x = min_x + i * (max_x - min_x) / 4
        val_y = max_y - i * (max_y - min_y) / 4
        canvas.create_text(gx, h - pad + 14, text=f"{val_x:.2f}", fill=text_col, font=("Consolas", 8))
        canvas.create_text(pad - 20, gy, text=f"{val_y:.2f}", fill=text_col, font=("Consolas", 8))

    if min_y <= 0 <= max_y:
        _, y0 = to_px(0, 0)
        canvas.create_line(pad, y0, w - pad, y0, fill=axis_col, width=1.5)
    if min_x <= 0 <= max_x:
        x0, _ = to_px(0, 0)
        canvas.create_line(x0, pad, x0, h - pad, fill=axis_col, width=1.5)

    if curve_pts and len(curve_pts) > 1:
        coords = []
        for x, y in curve_pts:
            px, py = to_px(x, y)
            coords.extend([px, py])
        canvas.create_line(*coords, fill=curve_col, width=2.5, smooth=True)

    if scatter_pts:
        for x, y in scatter_pts:
            px, py = to_px(x, y)
            canvas.create_oval(px - 4.5, py - 4.5, px + 4.5, py + 4.5, fill="#10b981", outline="white", width=1.2)

    if highlight_pt:
        hx, hy = to_px(highlight_pt[0], highlight_pt[1])
        canvas.create_oval(hx - 7, hy - 7, hx + 7, hy + 7, fill="#ef4444", outline="#fef08a", width=2)
        canvas.create_text(hx, hy - 15, text=f"({highlight_pt[0]:.3f}, {highlight_pt[1]:.3f})", fill="#f87171" if is_dark else "#dc2626", font=("Consolas", 9, "bold"))

    canvas.create_text(w / 2, 16, text=title, fill=text_col, font=("Segoe UI", 10, "bold"))