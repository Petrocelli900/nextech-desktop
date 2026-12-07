"""NexTech Desktop: read-only local system dashboard."""
import platform
import shutil
import socket
import sys
from pathlib import Path


def snapshot(root=None):
    total, used, free = shutil.disk_usage(root or Path.home())
    return {"Computer": socket.gethostname(), "System": platform.platform(),
            "Architecture": platform.machine(), "Python": platform.python_version(),
            "Disk total (GiB)": f"{total / 2**30:.1f}",
            "Disk free (GiB)": f"{free / 2**30:.1f}",
            "Disk usage": f"{used / total:.1%}"}


def main():
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox
    window = tk.Tk()
    window.title("NexTech Desktop | System Dashboard")
    window.geometry("760x520")
    window.configure(bg="#0d1117")
    style = ttk.Style(window)
    style.theme_use("clam")
    style.configure("Treeview", background="#161b22", foreground="#e6edf3", fieldbackground="#161b22", rowheight=32)
    style.configure("Treeview.Heading", background="#263449", foreground="white")
    tk.Label(window, text="NEXTECH / SYSTEM DASHBOARD", bg="#0d1117", fg="#00d9ff", font=("Segoe UI", 20, "bold")).pack(pady=20)
    tree = ttk.Treeview(window, columns=("value",), show="tree headings")
    tree.heading("#0", text="Metric"); tree.heading("value", text="Value")
    tree.column("#0", width=220); tree.column("value", width=450)
    tree.pack(fill="both", expand=True, padx=20)
    def refresh():
        tree.delete(*tree.get_children())
        for key, value in snapshot().items(): tree.insert("", "end", text=key, values=(value,))
    def export():
        import json
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
        if path:
            try: Path(path).write_text(json.dumps(snapshot(), indent=2), encoding="utf-8")
            except OSError as exc: messagebox.showerror("Export failed", str(exc))
    bar = tk.Frame(window, bg="#0d1117"); bar.pack(pady=18)
    ttk.Button(bar, text="Refresh", command=refresh).pack(side="left", padx=10)
    ttk.Button(bar, text="Export JSON", command=export).pack(side="left", padx=10)
    refresh(); window.mainloop()

if __name__ == "__main__":
    if "--self-test" in sys.argv:
        assert snapshot()["Disk total (GiB)"]
    else: main()