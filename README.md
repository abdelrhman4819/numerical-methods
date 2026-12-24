# Numerical Methods Solver

A desktop application for finding roots of mathematical functions using
four numerical methods:

-   **Bisection Method**
-   **False Position Method**
-   **Newton-Raphson Method**
-   **Secant Method**

The project uses **C** for the numerical calculations and **Python with
CustomTkinter** for the graphical user interface.

## Methods Overview

| Method         | Next approximation | Idea |
|----------------|--------------------|------|
| Bisection      | `p = (a + b) / 2` | Halve the interval and keep the half where the sign changes |
| False Position | `p = b - f(b)(b - a) / (f(b) - f(a))` | Use the line through the interval endpoints and keep the sign change |
| Newton-Raphson | `p_next = p - f(p) / f'(p)` | Follow the tangent line |
| Secant         | `x2 = x1 - f(x1)(x1 - x0) / (f(x1) - f(x0))` | Like Newton-Raphson, but with a line through the last two points |

Bisection and False Position keep the root inside an interval. Newton-Raphson
and Secant are usually faster, but they can fail to converge from a poor start.

## Project Structure

Keep the following files in the same project folder:

``` text
numerical-methods/
│
├── gui.py
├── main.c
│
├── Bisection-Method.c
├── Bisection-Method.h
│
├── False-Position-Method.c
├── False-Position-Method.h
│
├── Newton-Raphson-Method.c
├── Newton-Raphson-Method.h
│
├── Secant-Method.c
├── Secant-Method.h
│
├── tinyexpr.c
└── tinyexpr.h
```

> `tinyexpr.c` and `tinyexpr.h` are required. They must be copied into
> the project folder if they are stored elsewhere.

## Technologies Used

| Technology    | Purpose |
|---------------|---------|
| C             | Implements the numerical methods |
| Python        | Runs the graphical interface and communicates with the C program |
| CustomTkinter | Builds the desktop GUI |
| [TinyExpr](https://github.com/codeplea/tinyexpr) | Parses and evaluates user-entered mathematical functions |
| GCC           | Compiles the C source files |

## Features

-   Select one of the four numerical methods.
-   Enter a mathematical function using the variable `x`.
-   Enter the initial values required by the selected method.
-   Choose a stopping condition:
    -   Maximum number of iterations
    -   Error tolerance
-   Display the calculation result in the GUI.
-   Clear the input fields and output area.

## Requirements

Install the following software:

1.  **Python 3**
2.  **GCC compiler** (for example, MinGW-w64 on Windows)
3.  **CustomTkinter**
4.  **TinyExpr source files** (`tinyexpr.c` and `tinyexpr.h`)

Install CustomTkinter from the project terminal:

``` powershell
python -m pip install customtkinter
```

Check that Python and GCC are available:

``` powershell
python --version
gcc --version
```

If `gcc` is not recognized, install a GCC toolchain and add its `bin`
directory to the Windows `PATH`.

## How to Run

1.  Open the project folder in Visual Studio Code.

2.  Open **Terminal → New Terminal**.

3.  Make sure the terminal is inside the project folder. For example:

    ``` powershell
    cd "D:\programing using c\numerical-methods"
    ```

4.  Install CustomTkinter if it is not installed:

    ``` powershell
    python -m pip install customtkinter
    ```

5.  Run the GUI:

    ``` powershell
    python gui.py
    ```

The GUI compiles the C source files with GCC when the user presses
**Calculate**, then runs the compiled program and passes the entered
values to it.

## How the Python--C Connection Works

The current implementation uses Python's `subprocess` module as the
connection between the GUI and the C application:

1.  The user enters data in `gui.py`.
2.  Python compiles the C source files using GCC.
3.  Python starts the compiled C executable.
4.  Python sends the selected method and input values through standard
    input.
5.  The C program performs the calculation and prints its output.
6.  Python reads the output and displays the final result in the GUI.

**Important:** This is a process-based connection, not a separate
`ctypes`/DLL bridge. A dedicated C shared-library bridge can be added in
a later version if direct function calls from Python are required.

## Input Requirements

The function is entered using TinyExpr syntax and the independent
variable must be named `x`.

Examples:

``` text
x^3 - x - 2
x^2 - 4
sin(x) - 0.5
cos(x) - x
```

The fields depend on the selected method:

| Method         | Required initial values |
|----------------|-------------------------|
| Bisection      | `a`, `b`                |
| False Position | `a`, `b`                |
| Newton-Raphson | Initial guess `p`       |
| Secant         | `x0`, `x1`              |

For the stopping condition, select either:

-   **Maximum Iterations:** enter a positive integer.
-   **Error Tolerance:** enter a positive numerical tolerance.

> In TinyExpr, `log(x)` is base 10 by default. Use `ln(x)` for the natural
> logarithm.

### Sample Functions and Expected Roots

| Function      | Interval / start   | Root (approx.) |
|---------------|--------------------|----------------|
| `x^3 - x - 2` | `a = 1`, `b = 2`   | 1.52138        |
| `x^2 - 4`     | `a = 0`, `b = 3`   | 2              |
| `sin(x) - 0.5`| `a = 0`, `b = 1`   | 0.52360        |
| `cos(x) - x`  | `a = 0`, `b = 1`   | 0.73909        |

## Notes and Current Limitations

-   Bisection and False Position require an interval whose endpoint
    function values have opposite signs (unless an endpoint is itself a
    root; endpoint-root handling should be implemented in the C
    methods).
-   Newton-Raphson uses a numerical approximation of the derivative in
    the current implementation.
-   The GUI displays the final output line containing `The P =` when the
    calculation succeeds.
-   The current Bisection and False Position error-mode loops need their
    initialization logic corrected before relying on error-tolerance
    mode.
-   The current error-mode loops should also have a maximum-iteration
    safety limit to prevent an endless calculation.
-   The current GUI launches the C executable as a separate process. It
    does not yet call C functions directly through a DLL.

## Troubleshooting

### `ModuleNotFoundError: No module named 'customtkinter'`

Run:

``` powershell
python -m pip install customtkinter
```

### `gcc was not found`

Check:

``` powershell
gcc --version
```

Install GCC/MinGW-w64 and add the compiler's `bin` directory to `PATH`.

### Missing `tinyexpr.c` or `tinyexpr.h`

Copy both TinyExpr files into the same folder as `gui.py` and the other
C files.

### C compilation error

Read the compiler message shown in the GUI output. Confirm that all `.c`
and `.h` files are present and that the function declarations in the
header files match the definitions in the corresponding C files.

## Future Improvements

-   Add a dedicated C shared-library bridge using `ctypes`.
-   Improve input validation and error messages.
-   Add iteration tables showing each approximation.
-   Correct and test the error-tolerance stopping logic in all methods.
-   Add automated tests for the four numerical methods.

## Credits

- [TinyExpr](https://github.com/codeplea/tinyexpr) by Lewis Van Winkle
  (zlib license).

## Author

Abdelrhman Ahmed Mostafa - [GitHub](https://github.com/abdelrhman4819) |
[LinkedIn](https://www.linkedin.com/in/abdelrhman-ahmed-50425737a/)
