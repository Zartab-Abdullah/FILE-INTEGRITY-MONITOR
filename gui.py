
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os

from scanner import scan_directory
from integrity import (
    save_baseline,
    load_baseline,
    compare_files,
    save_report
)
from logger import log_changes


class FileIntegrityMonitor:

    def __init__(self, root):
        self.root = root
        self.root.title("File Integrity Monitor")
        self.root.geometry("1050x650")
        self.root.minsize(850, 550)
        self.root.configure(bg="#0f172a")

        self.selected_folder = None

        self.setup_style()
        self.create_interface()

    # ---------------- STYLING ----------------

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#1e293b",
            foreground="white",
            fieldbackground="#1e293b",
            rowheight=30,
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#334155",
            foreground="white",
            font=("Arial", 10, "bold"),
            relief="flat"
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563eb")],
            foreground=[("selected", "white")]
        )

    # ---------------- MAIN INTERFACE ----------------

    def create_interface(self):

        header = tk.Frame(self.root, bg="#0f172a")
        header.pack(fill="x", padx=30, pady=(25, 10))

        tk.Label(
            header,
            text="FILE INTEGRITY MONITOR",
            font=("Arial", 22, "bold"),
            fg="white",
            bg="#0f172a"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Monitor files. Detect changes. Protect integrity.",
            font=("Arial", 11),
            fg="#94a3b8",
            bg="#0f172a"
        ).pack(anchor="w", pady=(5, 0))

        # Folder selection

        folder_frame = tk.Frame(self.root, bg="#1e293b")
        folder_frame.pack(fill="x", padx=30, pady=15)

        self.folder_label = tk.Label(
            folder_frame,
            text="No folder selected",
            font=("Arial", 10),
            fg="#cbd5e1",
            bg="#1e293b",
            anchor="w"
        )
        self.folder_label.pack(
            side="left",
            fill="x",
            expand=True,
            padx=15,
            pady=15
        )

        self.create_button(
            folder_frame,
            "Browse Folder",
            self.select_folder,
            "#2563eb"
        ).pack(side="right", padx=10, pady=10)

        # Action buttons

        button_frame = tk.Frame(self.root, bg="#0f172a")
        button_frame.pack(fill="x", padx=30, pady=10)

        self.create_button(
            button_frame,
            "Create Baseline",
            self.create_baseline,
            "#08916b"
        ).pack(side="left", padx=(0, 10))

        self.create_button(
            button_frame,
            "Scan & Compare",
            self.check_integrity,
            "#7c3aed"
        ).pack(side="left", padx=10)

        self.create_button(
            button_frame,
            "View Logs",
            self.view_logs,
            "#475569"
        ).pack(side="left", padx=10)

        self.create_button(
            button_frame,
            "Open Reports",
            self.open_reports,
            "#475569"
        ).pack(side="left", padx=10)

        # Statistics cards

        stats_frame = tk.Frame(self.root, bg="#0f172a")
        stats_frame.pack(fill="x", padx=30, pady=20)

        self.stats = {}

        stat_items = [
            ("NEW", "#2563eb"),
            ("MODIFIED", "#d97706"),
            ("DELETED", "#dc2626"),
            ("UNCHANGED", "#08916b")
        ]

        for name, color in stat_items:

            card = tk.Frame(
                stats_frame,
                bg="#1e293b",
                highlightbackground=color,
                highlightthickness=1
            )

            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=6
            )

            tk.Label(
                card,
                text=name,
                font=("Arial", 10, "bold"),
                fg="#94a3b8",
                bg="#1e293b"
            ).pack(pady=(12, 5))

            value = tk.Label(
                card,
                text="0",
                font=("Arial", 24, "bold"),
                fg=color,
                bg="#1e293b"
            )

            value.pack(pady=(0, 12))
            self.stats[name] = value

        # Results section

        results_frame = tk.Frame(self.root, bg="#0f172a")
        results_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(5, 20)
        )

        tk.Label(
            results_frame,
            text="SCAN RESULTS",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#0f172a"
        ).pack(anchor="w", pady=(0, 10))

        columns = ("status", "file")

        self.tree = ttk.Treeview(
            results_frame,
            columns=columns,
            show="headings"
        )

        self.tree.heading("status", text="STATUS")
        self.tree.heading("file", text="FILE PATH")

        self.tree.column("status", width=130, anchor="center")
        self.tree.column("file", width=750, anchor="w")

        scrollbar = ttk.Scrollbar(
            results_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.tag_configure("NEW", foreground="#60a5fa")
        self.tree.tag_configure("MODIFIED", foreground="#fbbf24")
        self.tree.tag_configure("DELETED", foreground="#f87171")
        self.tree.tag_configure("UNCHANGED", foreground="#34d399")

        # Status bar

        self.status_label = tk.Label(
            self.root,
            text="Ready",
            font=("Arial", 9),
            fg="#94a3b8",
            bg="#0f172a",
            anchor="w"
        )

        self.status_label.pack(fill="x", padx=30, pady=(0, 12))

    # ---------------- BUTTON CREATION ----------------

    def create_button(self, parent, text, command, color):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief="flat",
            padx=15,
            pady=10,
            cursor="hand2",
            font=("Arial", 9, "bold")
        )

    # ---------------- SELECT FOLDER ----------------

    def select_folder(self):

        folder = filedialog.askdirectory(
            title="Select Folder to Monitor"
        )

        if folder:
            self.selected_folder = os.path.abspath(folder)

            self.folder_label.config(
                text=self.selected_folder,
                fg="white"
            )

            self.status_label.config(
                text="Folder selected successfully."
            )

    # ---------------- CREATE BASELINE ----------------

    def create_baseline(self):

        if not self.selected_folder:
            messagebox.showwarning(
                "No Folder",
                "Please select a folder first."
            )
            return

        try:
            file_data = scan_directory(self.selected_folder)

            save_baseline(self.selected_folder, file_data)

            self.clear_results()
            self.reset_stats()

            self.status_label.config(
                text=f"Baseline created. {len(file_data)} files recorded."
            )

            messagebox.showinfo(
                "Baseline Created",
                f"Successfully created baseline!\n\n"
                f"Files recorded: {len(file_data)}"
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Could not create baseline:\n{error}"
            )

    # ---------------- CHECK INTEGRITY ----------------

    def check_integrity(self):

        if not self.selected_folder:
            messagebox.showwarning(
                "No Folder",
                "Please select a folder first."
            )
            return

        try:
            baseline = load_baseline()

            if not baseline:
                messagebox.showwarning(
                    "No Baseline",
                    "Create a baseline before scanning."
                )
                return

            baseline_root = os.path.normcase(
                os.path.abspath(baseline["root"])
            )

            selected_root = os.path.normcase(
                os.path.abspath(self.selected_folder)
            )

            if baseline_root != selected_root:
                messagebox.showwarning(
                    "Folder Mismatch",
                    "The selected folder is different from "
                    "the folder used to create the baseline."
                )
                return

            old_data = baseline["files"]
            new_data = scan_directory(self.selected_folder)

            changes = compare_files(old_data, new_data)

            log_changes(changes)

            report_path = save_report(changes)

            self.display_changes(changes)

            total_changes = (
                len(changes["NEW"])
                + len(changes["MODIFIED"])
                + len(changes["DELETED"])
            )

            self.status_label.config(
                text=f"Scan completed. {total_changes} change(s) detected."
            )

            messagebox.showinfo(
                "Scan Complete",
                f"Integrity scan completed!\n\n"
                f"New: {len(changes['NEW'])}\n"
                f"Modified: {len(changes['MODIFIED'])}\n"
                f"Deleted: {len(changes['DELETED'])}\n"
                f"Unchanged: {len(changes['UNCHANGED'])}\n\n"
                f"Report saved:\n{report_path}"
            )

        except Exception as error:
            messagebox.showerror(
                "Scan Error",
                f"An error occurred:\n{error}"
            )

    # ---------------- DISPLAY RESULTS ----------------

    def display_changes(self, changes):

        self.clear_results()

        for change_type, files in changes.items():

            self.stats[change_type].config(
                text=str(len(files))
            )

            for file_path in files:

                self.tree.insert(
                    "",
                    "end",
                    values=(change_type, file_path),
                    tags=(change_type,)
                )

    # ---------------- CLEAR RESULTS ----------------

    def clear_results(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

    # ---------------- RESET STATISTICS ----------------

    def reset_stats(self):

        for value in self.stats.values():
            value.config(text="0")

    # ---------------- VIEW LOGS ----------------

    def view_logs(self):

        log_path = os.path.abspath(
            os.path.join("logs", "security_events.log")
        )

        if not os.path.exists(log_path):
            messagebox.showinfo(
                "No Logs",
                "No security logs found yet."
            )
            return

        os.startfile(log_path)

    # ---------------- OPEN REPORTS ----------------

    def open_reports(self):

        reports_path = os.path.abspath("reports")

        os.makedirs(reports_path, exist_ok=True)

        os.startfile(reports_path)
