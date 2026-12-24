
import customtkinter as ctk
from tkinter import messagebox
import subprocess
import os
from pathlib import Path


# Project folder
BASE_DIR = Path(__file__).resolve().parent


# C files
SOURCES = [
    "main.c",
    "Bisection-Method.c",
    "False-Position-Method.c",
    "Newton-Raphson-Method.c",
    "Secant-Method.c",
    "tinyexpr.c"
]


# Numerical methods
METHODS = {
    "Bisection Method": "1",
    "False Position Method": "2",
    "Newton-Raphson Method": "3",
    "Secant Method": "4"
}


# Appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class NumericalMethodsApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Numerical Methods Solver")
        self.geometry("850x750")
        self.minsize(700, 650)

        self.method = ctk.StringVar(
            value="Bisection Method"
        )

        self.stop_mode = ctk.StringVar(
            value="i"
        )

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(6, weight=1)

        # Title
        title = ctk.CTkLabel(
            self,
            text="NUMERICAL METHODS SOLVER",
            font=ctk.CTkFont(size=27, weight="bold")
        )

        title.grid(
            row=0, column=0,
            padx=20, pady=(20, 5)
        )

        subtitle = ctk.CTkLabel(
            self,
            text="Root Finding Calculator",
            text_color="gray"
        )

        subtitle.grid(
            row=1, column=0,
            pady=(0, 15)
        )

        # Method selection
        method_frame = ctk.CTkFrame(self)

        method_frame.grid(
            row=2, column=0,
            padx=25, pady=10,
            sticky="ew"
        )

        method_frame.grid_columnconfigure(
            (0, 1), weight=1
        )

        ctk.CTkLabel(
            method_frame,
            text="Select Numerical Method",
            font=ctk.CTkFont(size=17, weight="bold")
        ).grid(
            row=0, column=0,
            columnspan=2,
            padx=15, pady=12,
            sticky="w"
        )

        for index, name in enumerate(METHODS):

            ctk.CTkRadioButton(
                method_frame,
                text=name,
                variable=self.method,
                value=name,
                command=self.update_fields
            ).grid(
                row=1 + index // 2,
                column=index % 2,
                padx=20, pady=10,
                sticky="w"
            )

        # Input frame
        input_frame = ctk.CTkFrame(self)

        input_frame.grid(
            row=3, column=0,
            padx=25, pady=10,
            sticky="ew"
        )

        input_frame.grid_columnconfigure(
            (0, 1), weight=1
        )

        ctk.CTkLabel(
            input_frame,
            text="Input Data",
            font=ctk.CTkFont(size=17, weight="bold")
        ).grid(
            row=0, column=0,
            columnspan=2,
            padx=15, pady=10,
            sticky="w"
        )

        self.function_entry = ctk.CTkEntry(
            input_frame,
            placeholder_text="Enter function (Example: x^3-x-2)",
            height=38
        )

        self.function_entry.grid(
            row=1, column=0,
            columnspan=2,
            padx=15, pady=8,
            sticky="ew"
        )

        self.first_entry = ctk.CTkEntry(
            input_frame,
            placeholder_text="First value (a / x0)",
            height=38
        )

        self.first_entry.grid(
            row=2, column=0,
            padx=15, pady=8,
            sticky="ew"
        )

        self.second_entry = ctk.CTkEntry(
            input_frame,
            placeholder_text="Second value (b / x1)",
            height=38
        )

        self.second_entry.grid(
            row=2, column=1,
            padx=15, pady=8,
            sticky="ew"
        )

        # Stopping condition
        stop_frame = ctk.CTkFrame(self)

        stop_frame.grid(
            row=4, column=0,
            padx=25, pady=10,
            sticky="ew"
        )

        stop_frame.grid_columnconfigure(
            (0, 1), weight=1
        )

        ctk.CTkLabel(
            stop_frame,
            text="Stopping Condition",
            font=ctk.CTkFont(size=17, weight="bold")
        ).grid(
            row=0, column=0,
            columnspan=2,
            padx=15, pady=10,
            sticky="w"
        )

        ctk.CTkRadioButton(
            stop_frame,
            text="Maximum Iterations",
            variable=self.stop_mode,
            value="i",
            command=self.update_fields
        ).grid(
            row=1, column=0,
            padx=20, pady=8,
            sticky="w"
        )

        ctk.CTkRadioButton(
            stop_frame,
            text="Error Tolerance",
            variable=self.stop_mode,
            value="e",
            command=self.update_fields
        ).grid(
            row=1, column=1,
            padx=20, pady=8,
            sticky="w"
        )

        self.stop_entry = ctk.CTkEntry(
            stop_frame,
            placeholder_text="Maximum iterations",
            height=38
        )

        self.stop_entry.grid(
            row=2, column=0,
            columnspan=2,
            padx=15, pady=10,
            sticky="ew"
        )

        # Buttons
        button_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        button_frame.grid(
            row=5, column=0,
            padx=25, pady=10,
            sticky="ew"
        )

        button_frame.grid_columnconfigure(
            0, weight=1
        )

        self.calculate_button = ctk.CTkButton(
            button_frame,
            text="CALCULATE",
            height=42,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.calculate
        )

        self.calculate_button.grid(
            row=0, column=0,
            padx=(0, 10),
            sticky="ew"
        )

        ctk.CTkButton(
            button_frame,
            text="CLEAR",
            height=42,
            width=120,
            fg_color="gray",
            hover_color="#555555",
            command=self.clear
        ).grid(
            row=0, column=1
        )

        # Result frame
        result_frame = ctk.CTkFrame(self)

        result_frame.grid(
            row=6, column=0,
            padx=25, pady=(5, 20),
            sticky="nsew"
        )

        result_frame.grid_columnconfigure(
            0, weight=1
        )

        result_frame.grid_rowconfigure(
            1, weight=1
        )

        ctk.CTkLabel(
            result_frame,
            text="Calculation Result",
            font=ctk.CTkFont(size=17, weight="bold")
        ).grid(
            row=0, column=0,
            padx=15, pady=10,
            sticky="w"
        )

        self.output = ctk.CTkTextbox(
            result_frame,
            height=130,
            wrap="word"
        )

        self.output.grid(
            row=1, column=0,
            padx=15, pady=(0, 15),
            sticky="nsew"
        )

        self.output.insert(
            "end",
            "Your result will appear here..."
        )

        self.update_fields()

    # Change input fields
    def update_fields(self):

        method = self.method.get()

        if method == "Newton-Raphson Method":

            self.second_entry.configure(
                state="disabled",
                placeholder_text="Not required"
            )

            self.first_entry.configure(
                placeholder_text="Initial guess (p)"
            )

        else:

            self.second_entry.configure(
                state="normal",
                placeholder_text="Second value (b / x1)"
            )

            self.first_entry.configure(
                placeholder_text="First value (a / x0)"
            )

        if self.stop_mode.get() == "i":

            self.stop_entry.configure(
                placeholder_text="Maximum iterations"
            )

        else:

            self.stop_entry.configure(
                placeholder_text="Error tolerance"
            )

    # Clear fields
    def clear(self):

        self.function_entry.delete(0, "end")
        self.first_entry.delete(0, "end")
        self.second_entry.delete(0, "end")
        self.stop_entry.delete(0, "end")

        self.output.delete("1.0", "end")

        self.output.insert(
            "end",
            "Your result will appear here..."
        )

    # Calculate
    def calculate(self):

        function = self.function_entry.get().strip()
        first = self.first_entry.get().strip()
        second = self.second_entry.get().strip()
        stop_value = self.stop_entry.get().strip()

        method_name = self.method.get()
        mode = self.stop_mode.get()

        # Check required inputs
        if not function or not first or not stop_value:

            messagebox.showerror(
                "Input Error",
                "Please fill in all required fields."
            )
            return

        if method_name != "Newton-Raphson Method" and not second:

            messagebox.showerror(
                "Input Error",
                "Please enter the second value."
            )
            return

        if "\n" in function or "\r" in function:

            messagebox.showerror(
                "Input Error",
                "Enter the function on one line."
            )
            return

        # Validate numerical values
        try:

            float(first)

            if method_name != "Newton-Raphson Method":
                float(second)

            if mode == "i":

                if int(stop_value) <= 0:
                    raise ValueError

            else:

                if float(stop_value) <= 0:
                    raise ValueError

        except ValueError:

            messagebox.showerror(
                "Input Error",
                "Please enter valid numerical values."
            )
            return

        # Check C files
        missing = []

        for file in SOURCES:

            if not (BASE_DIR / file).exists():
                missing.append(file)

        if not (BASE_DIR / "tinyexpr.h").exists():
            missing.append("tinyexpr.h")

        if missing:

            messagebox.showerror(
                "Missing Files",
                "Missing project files:\n\n"
                + "\n".join(missing)
            )
            return

        # Compile C program
        exe_name = (
            "numerical_methods.exe"
            if os.name == "nt"
            else "numerical_methods"
        )

        exe_path = BASE_DIR / exe_name

        compile_command = [
            "gcc",
            "-o",
            str(exe_path),
            *[
                str(BASE_DIR / file)
                for file in SOURCES
            ],
            "-lm"
        ]

        self.calculate_button.configure(
            state="disabled",
            text="RUNNING..."
        )

        self.output.delete("1.0", "end")
        self.output.insert(
            "end",
            "Compiling C files...\n"
        )

        try:

            # Compile C files
            compiled = subprocess.run(
                compile_command,
                cwd=BASE_DIR,
                capture_output=True,
                text=True,
                timeout=60
            )

            if compiled.returncode != 0:

                self.output.delete("1.0", "end")

                self.output.insert(
                    "end",
                    "Compilation Error:\n\n"
                    + compiled.stderr
                )

                return

            # Prepare inputs in the same order as main.c
            values = [
                METHODS[method_name],
                function,
                first
            ]

            if method_name != "Newton-Raphson Method":
                values.append(second)

            values.extend([
                mode,
                stop_value
            ])

            input_text = "\n".join(values) + "\n"

            # Run C program
            result = subprocess.run(
                [str(exe_path)],
                input=input_text,
                capture_output=True,
                text=True,
                cwd=BASE_DIR,
                timeout=30
            )

            output_text = result.stdout

            # Extract final result
            result_lines = [
                line.strip()
                for line in output_text.splitlines()
                if "The P =" in line
            ]

            self.output.delete("1.0", "end")

            if result.returncode != 0:

                self.output.insert(
                    "end",
                    "Program Error:\n\n"
                    + output_text
                )

                if result.stderr:

                    self.output.insert(
                        "end",
                        "\n\nError Details:\n"
                        + result.stderr
                    )

                return

            if result_lines:

                self.output.insert(
                    "end",
                    "Method: " + method_name + "\n\n"
                )

                self.output.insert(
                    "end",
                    result_lines[-1] + "\n\n"
                )

                self.output.insert(
                    "end",
                    "Calculation Completed Successfully!"
                )

            else:

                self.output.insert(
                    "end",
                    "Calculation could not be completed.\n\n"
                )

                self.output.insert(
                    "end",
                    "C Program Output:\n"
                    + output_text
                    + "\n\nReturn Code: "
                    + str(result.returncode)
                )

                if result.stderr:

                    self.output.insert(
                        "end",
                        "\n\nError Details:\n"
                        + result.stderr
                    )

        except FileNotFoundError:

            self.output.delete("1.0", "end")

            self.output.insert(
                "end",
                "GCC was not found.\n"
                "Install GCC and add it to PATH."
            )

        except subprocess.TimeoutExpired:

            self.output.delete("1.0", "end")

            self.output.insert(
                "end",
                "Calculation took too long.\n"
                "Check the C method's stopping condition."
            )

        finally:

            self.calculate_button.configure(
                state="normal",
                text="CALCULATE"
            )


# Run application
if __name__ == "__main__":

    app = NumericalMethodsApp()
    app.mainloop()
