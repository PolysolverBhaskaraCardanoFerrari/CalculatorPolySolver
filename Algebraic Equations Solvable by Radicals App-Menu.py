import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np

# --- 1. Lógica matemática (Función de resolución) ---

def format_complex_root(root):
    """Formatea la raíz para mostrarla como a + bi o simplemente a si es real."""
    if np.isreal(root):
        return f"{root.real:.6f}"
    else:
        return f"({root.real:.6f} + {root.imag:.6f}i)"

def format_polinomio(coefs):
    """Genera la cadena de la ecuación polinómica para la visualización."""
    grado = len(coefs) - 1
    ecuacion = ""
    
    for i, coef in enumerate(coefs):
        if np.isclose(coef, 0):
            continue

        potencia = grado - i
        abs_coef = abs(coef)
        signo = "+" if coef > 0 and i != 0 else ""
        
        if potencia >= 1 and np.isclose(abs_coef, 1):
            term_coef = signo + ("" if coef == 1 else "-")
        else:
            term_coef = signo + f"{coef:.0f}" if i != 0 else f"{coef:.0f}"

        if potencia == 0:
            termino = f"{term_coef}"
        elif potencia == 1:
            termino = f"{term_coef}x"
        else:
            termino = f"{term_coef}x^{potencia}"
        
        ecuacion += termino

    return ecuacion.replace("+-", "-").lstrip('+').lstrip('-').lstrip('0') + " = 0"

# --- 2. Lógica de la Interfaz (Tkinter) ---

class EquationSolverApp:
    def __init__(self, master):
        self.master = master
        master.title("Polysolver (Bhaskara-Cardano-Ferrari) - Calculadora de Raíces Polinómicas")
        master.geometry("600x600")
        master.resizable(False, False)
        
        self.degree = tk.StringVar(value="2")
        self.entries = {}
        self.result_text = tk.StringVar(value="")
        
        self.setup_menu() # Añadir el menú
        self.setup_widgets()
        self.update_coef_inputs()

    # --- Configuración del Menú de Ayuda ---
    def setup_menu(self):
        menubar = tk.Menu(self.master)
        self.master.config(menu=menubar)

        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ayuda", menu=help_menu)
        help_menu.add_command(label="Métodos de Solución", command=self.show_help_window)
        help_menu.add_separator()
        help_menu.add_command(label="Acerca de", command=lambda: messagebox.showinfo("Acerca de PolySolver", "PolySolver v1.0\nCalculadora de raíces polinómicas usando NumPy."))
        
    def show_help_window(self):
        """Crea y muestra la ventana de ayuda con la descripción de los métodos."""
        
        help_window = tk.Toplevel(self.master)
        help_window.title("Métodos de Solución (Grado 2, 3 y 4)")
        help_window.geometry("500x450")
        help_window.transient(self.master) # Hace que la ventana de ayuda esté sobre la principal
        help_window.grab_set() # Bloquea la interacción con la ventana principal
        
        content_frame = ttk.Frame(help_window, padding="15")
        content_frame.pack(fill=tk.BOTH, expand=True)

        # Título
        ttk.Label(content_frame, text="Métodos Clásicos de Solución", font=('Helvetica', 14, 'bold')).pack(pady=5)
        
        separator = ttk.Separator(content_frame, orient='horizontal')
        separator.pack(fill='x', pady=5)
        
        # 1. Ecuación Cuadrática (Grado 2)
        ttk.Label(content_frame, text="✅ Grado 2: Fórmula Cuadrática (Bháscara)", font=('Helvetica', 12, 'bold')).pack(anchor='w', pady=(10, 0))
        text_g2 = "Se utiliza la conocida fórmula general para resolver $ax^2 + bx + c = 0$. Este es un método directo."
        ttk.Label(content_frame, text=text_g2, justify=tk.LEFT, wraplength=450).pack(anchor='w', pady=2)
        
        # 2. Ecuación Cúbica (Grado 3)
        ttk.Label(content_frame, text="✅ Grado 3: Método de Cardano", font=('Helvetica', 12, 'bold')).pack(anchor='w', pady=(10, 0))
        text_g3 = "Este método, perfeccionado por **Cardano**, transforma la ecuación $ax^3 + bx^2 + cx + d = 0$ en una forma reducida y usa sustituciones para expresar las raíces en función de los coeficientes."
        ttk.Label(content_frame, text=text_g3, justify=tk.LEFT, wraplength=450).pack(anchor='w', pady=2)
        
        # 3. Ecuación Cuártica (Grado 4)
        ttk.Label(content_frame, text="✅ Grado 4: Método de Ferrari", font=('Helvetica', 12, 'bold')).pack(anchor='w', pady=(10, 0))
        text_g4 = "Desarrollado por **Ferrari** (discípulo de Cardano), este método reduce la ecuación $ax^4 + bx^3 + cx^2 + dx + e = 0$ a la solución de una ecuación auxiliar cúbica (llamada resolvente cúbica), lo que permite encontrar las cuatro raíces."
        ttk.Label(content_frame, text=text_g4, justify=tk.LEFT, wraplength=450).pack(anchor='w', pady=2)
        
        ttk.Button(content_frame, text="Cerrar", command=help_window.destroy).pack(pady=20)
        
        self.master.wait_window(help_window) # Esperar hasta que se cierre la ventana

    def setup_widgets(self):
        """Crea y posiciona todos los widgets de la interfaz."""
        
        main_frame = ttk.Frame(self.master, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 1. Selección de Grado
        degree_frame = ttk.LabelFrame(main_frame, text="Seleccionar Grado de la Ecuación", padding="10")
        degree_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(degree_frame, text="Grado (n):").pack(side=tk.LEFT, padx=5)
        
        self.degree_combobox = ttk.Combobox(degree_frame, textvariable=self.degree, 
                                            values=["2", "3", "4"], state="readonly", width=5)
        self.degree_combobox.pack(side=tk.LEFT, padx=5)
        self.degree_combobox.bind("<<ComboboxSelected>>", lambda event: self.update_coef_inputs())

        # 2. Entrada de Coeficientes
        self.input_frame = ttk.LabelFrame(main_frame, text="Ingresar Coeficientes (a_n, a_{n-1}, ... a_0)", padding="10")
        self.input_frame.pack(fill=tk.X, pady=10)

        # 3. Botón de Resolver
        ttk.Button(main_frame, text="RESOLVER ECUACIÓN", command=self.solve_equation).pack(pady=10)

        # 4. Área de Resultados
        result_frame = ttk.LabelFrame(main_frame, text="Resultados", padding="10")
        result_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.result_label = ttk.Label(result_frame, textvariable=self.result_text, 
                                      justify=tk.LEFT, anchor='nw', wraplength=550, font=('Consolas', 10))
        self.result_label.pack(fill=tk.BOTH, expand=True)

    def update_coef_inputs(self):
        """Actualiza dinámicamente los campos de entrada según el grado seleccionado."""
        
        for widget in self.input_frame.winfo_children():
            widget.destroy()
        self.entries.clear()

        try:
            n = int(self.degree.get())
        except ValueError:
            return

        for i in range(n, -1, -1):
            if i == n:
                label_text = f"a{i} (x^{i}):"
            elif i == 1:
                label_text = f"a{i} (x):"
            elif i == 0:
                label_text = f"a{i} (Independiente):"
            else:
                label_text = f"a{i} (x^{i}):"
            
            row_frame = ttk.Frame(self.input_frame)
            row_frame.pack(fill=tk.X, pady=3)
            
            ttk.Label(row_frame, text=label_text, width=15).pack(side=tk.LEFT, padx=5)
            entry = ttk.Entry(row_frame, width=30)
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            # Valores iniciales para la prueba x^2=1
            if n == 2 and i in [2, 1, 0]:
                 initial_values = [1, 0, -1] # x^2 - 1 = 0
                 entry.insert(0, str(initial_values[n - i]))
            
            self.entries[i] = entry

    def solve_equation(self):
        """Recoge los datos, valida y resuelve la ecuación."""
        
        try:
            n = int(self.degree.get())
            coefs = []
            
            for i in range(n, -1, -1):
                try:
                    coef = float(self.entries[i].get())
                    coefs.append(coef)
                except ValueError:
                    messagebox.showerror("Error de Entrada", "Por favor, introduce solo números válidos para los coeficientes.")
                    return
            
            if np.isclose(coefs[0], 0):
                messagebox.showerror("Error de Coeficiente", f"El coeficiente principal (a{n}) no puede ser cero para una ecuación de grado {n}.")
                return

            # Cálculo de Raíces con NumPy (Usa los métodos clásicos internamente)
            roots = np.roots(coefs)
            
            # Generación de Salida
            ecuacion_str = format_polinomio(coefs)
            
            output = [f"Ecuación: {ecuacion_str}\n"]
            output.append(f"Raíces encontradas ({n} en total):")
            for i, r in enumerate(roots):
                output.append(f"  x{i+1} = {format_complex_root(r)}")
                
            self.result_text.set("\n".join(output))
            
        except Exception as e:
            messagebox.showerror("Error Inesperado", f"Ocurrió un error al resolver la ecuación: {e}")

# --- 3. Ejecución de la Aplicación ---

if __name__ == "__main__":
    root = tk.Tk()
    app = EquationSolverApp(root)
    root.mainloop()