import tkinter as tk
from tkinter import ttk, messagebox
from cpu import CPU


class SimulatorGUI:

    BG = "#0f172a"
    PANEL = "#1e293b"
    CARD = "#263449"
    TEXT = "#f1f5f9"
    MUTED = "#94a3b8"
    ACCENT = "#22d3ee"
    GREEN = "#22c55e"
    BORDER = "#475569"

    def __init__(self, root):

        self.root = root
        self.cpu = CPU()

        self.root.title(
            "Register Organisation & RTL Simulator"
        )

        self.root.geometry("1150x760")
        self.root.minsize(900, 600)
        self.root.state("zoomed")
        self.root.configure(bg=self.BG)

        self.operation = tk.StringVar(value="ADD")
        self.source_a = tk.StringVar(value="R0")
        self.source_b = tk.StringVar(value="R1")
        self.destination = tk.StringVar(value="R2")

        self.load_register = tk.StringVar(value="R0")
        self.load_value = tk.StringVar(value="10")

        self.rtl_text = tk.StringVar()
        self.status = tk.StringVar(value="System Ready")

        self.setup_style()
        self.build_interface()
        self.update_rtl()
        self.refresh()

    # Configure dropdown appearance
    def setup_style(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TCombobox",
            fieldbackground=self.CARD,
            background=self.CARD,
            foreground=self.TEXT,
            arrowcolor=self.ACCENT,
            padding=3
        )

        style.map(
            "TCombobox",
            fieldbackground=[("readonly", self.CARD)],
            foreground=[("readonly", self.TEXT)]
        )

    # Reusable label
    def label(self, parent, text, size=11,
              color=None, bg=None, bold=False):

        return tk.Label(
            parent,
            text=text,
            font=("Segoe UI", size,
                  "bold" if bold else "normal"),
            fg=color or self.TEXT,
            bg=bg or self.PANEL
        )

    # Reusable button
    def button(self, parent, text, command,
               color="#0891b2"):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground="#475569",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=4
        )

    # Reusable dropdown
    def dropdown(self, parent, variable, values):

        combo = ttk.Combobox(
            parent,
            textvariable=variable,
            values=values,
            state="readonly",
            width=12
        )

        combo.bind(
            "<<ComboboxSelected>>",
            lambda event: self.update_rtl()
        )

        return combo

    # Build complete graphical interface
    def build_interface(self):

        # Header
        header = tk.Frame(self.root, bg=self.BG)
        header.pack(fill="x", padx=16, pady=(8, 5))

        self.label(
            header,
            "CPU REGISTER & RTL SIMULATOR",
            21, self.ACCENT, self.BG, True
        ).pack(anchor="w")

        self.label(
            header,
            "Computer Architecture | 8-bit CPU Datapath",
            10, self.MUTED, self.BG
        ).pack(anchor="w")

        # Status bar
        tk.Label(
            self.root,
            textvariable=self.status,
            bg="#164e63",
            fg="white",
            font=("Segoe UI", 10),
            anchor="w",
            padx=16,
            pady=4
        ).pack(fill="x", side="bottom")

        # Execution history
        history_frame = tk.Frame(
            self.root, bg=self.PANEL
        )

        history_frame.pack(
            side="bottom",
            fill="x",
            padx=16,
            pady=6
        )

        self.label(
            history_frame,
            "EXECUTION HISTORY / TIMING DISPLAY",
            11, self.ACCENT, bold=True
        ).pack(anchor="w", padx=10, pady=4)

        log_frame = tk.Frame(
            history_frame, bg=self.PANEL
        )

        log_frame.pack(
            fill="both",
            padx=10,
            pady=(0, 6)
        )

        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(side="right", fill="y")

        self.history_box = tk.Text(
            log_frame,
            height=3,
            bg=self.BG,
            fg="#86efac",
            font=("Consolas", 10),
            relief="flat",
            yscrollcommand=scrollbar.set,
            state="disabled"
        )

        self.history_box.pack(
            side="left", fill="both", expand=True
        )

        scrollbar.config(
            command=self.history_box.yview
        )

        # Main content
        content = tk.Frame(self.root, bg=self.BG)

        content.pack(
            fill="both",
            expand=True,
            padx=16,
            pady=5
        )

        # Right control panel container
        right_container = tk.Frame(
            content,
            bg=self.PANEL,
            width=320
        )

        right_container.pack(
            side="right", fill="y"
        )

        right_container.pack_propagate(False)

        # Scrollable control panel
        control_canvas = tk.Canvas(
            right_container,
            bg=self.PANEL,
            highlightthickness=0
        )

        control_scrollbar = ttk.Scrollbar(
            right_container,
            orient="vertical",
            command=control_canvas.yview
        )

        control_scrollbar.pack(
            side="right", fill="y"
        )

        control_canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        control_canvas.configure(
            yscrollcommand=control_scrollbar.set
        )

        right = tk.Frame(
            control_canvas,
            bg=self.PANEL
        )

        control_window = control_canvas.create_window(
            (0, 0),
            window=right,
            anchor="nw"
        )

        right.bind(
            "<Configure>",
            lambda event: control_canvas.configure(
                scrollregion=control_canvas.bbox("all")
            )
        )

        control_canvas.bind(
            "<Configure>",
            lambda event: control_canvas.itemconfigure(
                control_window,
                width=event.width
            )
        )

        # Left architecture panel
        left = tk.Frame(content, bg=self.PANEL)

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        self.label(
            left,
            "CPU ARCHITECTURE",
            13,
            self.ACCENT,
            bold=True
        ).pack(pady=6)

        # Architecture canvas
        self.canvas = tk.Canvas(
            left,
            bg=self.PANEL,
            highlightthickness=0
        )

        self.canvas.pack(
            fill="both",
            expand=True,
            padx=8
        )

        self.canvas.bind(
            "<Configure>",
            lambda event: self.draw_architecture()
        )

        # CPU information
        info = tk.Frame(left, bg=self.PANEL)

        info.pack(
            fill="x",
            padx=12,
            pady=6
        )

        self.clock_label = self.label(
            info,
            "Clock Cycles: 0",
            11,
            self.GREEN,
            bold=True
        )

        self.clock_label.pack(side="left")

        self.alu_label = self.label(
            info,
            "ALU: IDLE",
            11,
            self.ACCENT,
            bold=True
        )

        self.alu_label.pack(side="right")

        # Control panel heading
        self.label(
            right,
            "CONTROL PANEL",
            13,
            self.ACCENT,
            bold=True
        ).pack(pady=6)

        # Load register section
        self.label(
            right,
            "Load Register Value",
            11,
            bold=True
        ).pack(anchor="w", padx=12)

        load_frame = tk.Frame(
            right, bg=self.PANEL
        )

        load_frame.pack(
            fill="x",
            padx=12,
            pady=5
        )

        self.dropdown(
            load_frame,
            self.load_register,
            list(self.cpu.registers)
        ).pack(side="left")

        tk.Entry(
            load_frame,
            textvariable=self.load_value,
            width=8,
            bg=self.CARD,
            fg=self.TEXT,
            insertbackground="white",
            font=("Segoe UI", 11),
            relief="flat"
        ).pack(side="right", ipady=3)

        self.button(
            right,
            "LOAD VALUE",
            self.load_data
        ).pack(fill="x", padx=12, pady=3)

        ttk.Separator(right).pack(
            fill="x", padx=12, pady=7
        )

        # Operation selection
        self.label(
            right,
            "Select RTL Operation",
            11,
            bold=True
        ).pack(anchor="w", padx=12)

        self.operation_combo = self.dropdown(
            right,
            self.operation,
            self.cpu.OPERATIONS
        )

        self.operation_combo.pack(
            fill="x", padx=12, pady=5
        )

        # Register selection
        for title, variable in [
            ("Source A", self.source_a),
            ("Source B", self.source_b),
            ("Destination", self.destination)
        ]:

            frame = tk.Frame(
                right, bg=self.PANEL
            )

            frame.pack(
                fill="x", padx=12, pady=3
            )

            self.label(
                frame, title, 10
            ).pack(side="left")

            combo = self.dropdown(
                frame,
                variable,
                list(self.cpu.registers)
            )

            combo.pack(side="right")

            if title == "Source A":
                self.source_a_combo = combo

            elif title == "Source B":
                self.source_b_combo = combo

            else:
                self.destination_combo = combo

        # RTL instruction preview
        self.label(
            right,
            "RTL INSTRUCTION",
            10,
            self.MUTED,
            bold=True
        ).pack(pady=(7, 3))

        tk.Label(
            right,
            textvariable=self.rtl_text,
            bg=self.CARD,
            fg=self.ACCENT,
            font=("Consolas", 12, "bold"),
            pady=6
        ).pack(fill="x", padx=12)

        # Execution buttons
        self.button(
            right,
            "EXECUTE INSTRUCTION",
            self.execute_instruction,
            "#059669"
        ).pack(fill="x", padx=12, pady=(8, 3))

        self.button(
            right,
            "NEXT CLOCK STEP",
            self.next_step,
            "#2563eb"
        ).pack(fill="x", padx=12, pady=3)

        self.button(
            right,
            "RESET SIMULATOR",
            self.reset,
            "#dc2626"
        ).pack(fill="x", padx=12, pady=3)

        self.label(
            right,
            "8-bit Register Range: 0 - 255",
            9,
            self.MUTED
        ).pack(pady=5)

    # Draw CPU architecture
    def draw_architecture(self):

        c = self.canvas
        c.delete("all")

        width = max(c.winfo_width(), 1)
        height = max(c.winfo_height(), 1)

        if width < 10 or height < 10:
            return

        # Scale diagram to available screen space
        base_width = 650
        base_height = 365

        scale = min(
            width / base_width,
            height / base_height
        )

        offset_x = (width - base_width * scale) / 2
        offset_y = (height - base_height * scale) / 2

        def points(*coordinates):

            result = []

            for i, value in enumerate(coordinates):

                if i % 2 == 0:
                    result.append(
                        value * scale + offset_x
                    )
                else:
                    result.append(
                        value * scale + offset_y
                    )

            return result

        def rectangle(*coords, **kwargs):

            return c.create_rectangle(
                *points(*coords), **kwargs
            )

        def line(*coords, **kwargs):

            return c.create_line(
                *points(*coords), **kwargs
            )

        def polygon(*coords, **kwargs):

            return c.create_polygon(
                *points(*coords), **kwargs
            )

        def text(x, y, value, color,
                 size=11, bold=False,
                 family="Segoe UI"):

            c.create_text(
                *points(x, y),
                text=value,
                fill=color,
                font=(
                    family,
                    max(8, int(size * scale)),
                    "bold" if bold else "normal"
                )
            )

        # Register cards
        card_width = 145

        for i, (name, value) in enumerate(
            self.cpu.registers.items()
        ):

            x = 14 + i * 159
            y = 10

            active = name in (
                self.cpu.active_source,
                self.cpu.active_destination
            )

            border = (
                self.ACCENT if active
                else self.BORDER
            )

            rectangle(
                x, y,
                x + card_width, y + 100,
                fill=self.CARD,
                outline=border,
                width=3 if active else 1
            )

            center = x + card_width / 2

            text(
                center, y + 20,
                name, self.ACCENT,
                14, True
            )

            text(
                center, y + 49,
                str(value), self.TEXT,
                23, True
            )

            text(
                center, y + 80,
                self.cpu.binary(value),
                self.MUTED,
                11, family="Consolas"
            )

            arrow = "both"

            if (
                name == self.cpu.active_source
                and name != self.cpu.active_destination
            ):
                arrow = "last"

            elif (
                name == self.cpu.active_destination
                and name != self.cpu.active_source
            ):
                arrow = "first"

            line(
                center, 110, center, 150,
                fill=self.ACCENT if active
                else self.BORDER,
                width=3 if active else 2,
                arrow=arrow
            )

        # Common bus
        rectangle(
            14, 150, 636, 190,
            fill="#164e63",
            outline=self.ACCENT,
            width=2
        )

        bus_value = (
            "IDLE" if self.cpu.bus is None
            else self.cpu.binary(self.cpu.bus)
        )

        text(
            325, 170,
            f"8-BIT COMMON BUS  |  {bus_value}",
            self.TEXT,
            12, True, "Consolas"
        )

        # Temporary registers
        for name, value, center in [
            ("A", self.cpu.temp_a, 165),
            ("B", self.cpu.temp_b, 355)
        ]:

            active = (
                self.cpu.active_destination == name
            )

            color = (
                self.ACCENT if active
                else self.BORDER
            )

            line(
                center, 190, center, 215,
                fill=color,
                width=2,
                arrow="last"
            )

            rectangle(
                center - 65, 215,
                center + 65, 260,
                fill=self.CARD,
                outline=color,
                width=2
            )

            text(
                center, 237,
                f"TEMP {name}: {value}",
                self.TEXT,
                11, True, "Consolas"
            )

            line(
                center, 260, center, 285,
                fill=self.MUTED,
                width=2,
                arrow="last"
            )

        # ALU
        alu_active = (
            self.cpu.active_source == "ALU"
        )

        alu_color = (
            self.GREEN if alu_active
            else "#a78bfa"
        )

        polygon(
            65, 285,
            455, 285,
            390, 340,
            130, 340,
            fill="#312e81",
            outline=alu_color,
            width=2
        )

        text(
            260, 305,
            "ARITHMETIC LOGIC UNIT",
            self.TEXT,
            11, True
        )

        text(
            260, 325,
            self.cpu.last_operation,
            alu_color,
            11, True, "Consolas"
        )

        # ALU result path
        line(
            390, 340,
            570, 340,
            570, 190,
            fill=alu_color if alu_active
            else self.BORDER,
            width=3 if alu_active else 2,
            arrow="last"
        )

        text(
            600, 265,
            "Result",
            self.MUTED,
            10
        )

    # Update RTL instruction
    def update_rtl(self):

        op = self.operation.get()
        a = self.source_a.get()
        b = self.source_b.get()
        d = self.destination.get()

        symbols = {
            "ADD": "+",
            "SUB": "-",
            "AND": "AND",
            "OR": "OR",
            "XOR": "XOR"
        }

        if op in symbols:
            instruction = f"{d} ← {a} {symbols[op]} {b}"

        elif op == "MOV":
            instruction = f"{d} ← {a}"

        elif op == "CLR":
            instruction = f"{d} ← 0"

        elif op == "INC":
            instruction = f"{d} ← {a} + 1"

        elif op == "DEC":
            instruction = f"{d} ← {a} - 1"

        else:
            instruction = f"{d} ← {op}({a})"

        self.rtl_text.set(instruction)

        self.update_controls()

    # Lock instruction controls while executing
    def update_controls(self):

        running = bool(self.cpu.pending)
        op = self.operation.get()

        self.operation_combo.config(
            state="disabled" if running
            else "readonly"
        )

        self.destination_combo.config(
            state="disabled" if running
            else "readonly"
        )

        self.source_a_combo.config(
            state="disabled"
            if running or op == "CLR"
            else "readonly"
        )

        self.source_b_combo.config(
            state="disabled"
            if running or op not in self.cpu.BINARY_OPS
            else "readonly"
        )

    # Load register value
    def load_data(self):

        try:

            self.cpu.load(
                self.load_register.get(),
                int(self.load_value.get())
            )

            self.status.set(
                "Register value loaded successfully"
            )

            self.refresh()

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input", str(error)
            )

    # Prepare instruction
    def prepare_instruction(self):

        self.cpu.prepare(
            self.operation.get(),
            self.destination.get(),
            self.source_a.get(),
            self.source_b.get()
        )

    # Execute complete instruction
    def execute_instruction(self):

        try:

            if not self.cpu.pending:
                self.prepare_instruction()

            while self.cpu.pending:
                self.cpu.step()

            self.status.set(
                "Instruction executed successfully"
            )

            self.refresh()

        except ValueError as error:

            messagebox.showerror(
                "Execution Error", str(error)
            )

    # Execute one clock cycle
    def next_step(self):

        try:

            if not self.cpu.pending:
                self.prepare_instruction()

            log = self.cpu.step()

            if self.cpu.pending:

                self.status.set(
                    f"{log} | Remaining steps: "
                    f"{len(self.cpu.pending)}"
                )

            else:

                self.status.set(
                    "Instruction completed | " + log
                )

            self.refresh()

        except ValueError as error:

            messagebox.showerror(
                "Execution Error", str(error)
            )

    # Reset simulator
    def reset(self):

        self.cpu.reset()

        self.status.set(
            "Simulator reset successfully"
        )

        self.refresh()

    # Refresh graphical components
    def refresh(self):

        self.draw_architecture()

        self.clock_label.config(
            text=f"Clock Cycles: {self.cpu.clock}"
        )

        self.alu_label.config(
            text=f"ALU: {self.cpu.last_operation}"
        )

        self.history_box.config(state="normal")
        self.history_box.delete("1.0", tk.END)

        if not self.cpu.history:

            self.history_box.insert(
                tk.END,
                "System initialized successfully.\n"
                "Waiting for instruction..."
            )

        else:

            for log in self.cpu.history:

                self.history_box.insert(
                    tk.END, log + "\n"
                )

        self.history_box.see(tk.END)
        self.history_box.config(state="disabled")

        self.update_controls()


# Launch GUI
if __name__ == "__main__":

    root = tk.Tk()
    app = SimulatorGUI(root)
    root.mainloop()