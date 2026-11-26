📐 PolySolver

PolySolver es una aplicación de escritorio desarrollada en Python con Tkinter que permite calcular las raíces de ecuaciones polinómicas de segundo, tercer y cuarto grado mediante una interfaz gráfica intuitiva.

La aplicación utiliza las capacidades numéricas de NumPy para encontrar raíces reales y complejas, incorporando además información educativa sobre los métodos matemáticos clásicos asociados a cada tipo de ecuación:

✅ Bháskara (ecuaciones cuadráticas)
✅ Cardano (ecuaciones cúbicas)
✅ Ferrari (ecuaciones cuárticas)

✨ Características
Interfaz gráfica desarrollada con Tkinter.
Soporte para ecuaciones de:
Segundo grado
Tercer grado
Cuarto grado
Cálculo automático de raíces reales y complejas.
Validación de datos de entrada.
Generación dinámica de campos según el grado seleccionado.
Menú de ayuda integrado con descripción de métodos matemáticos clásicos.
Formateo amigable de resultados.
Implementación sencilla y ligera, sin dependencias complejas.

📚 Métodos Matemáticos

Aunque el cálculo numérico es realizado mediante la función numpy.roots(), la aplicación incluye información sobre los métodos algebraicos clásicos utilizados históricamente para resolver estos tipos de ecuaciones.

Grado 2 - Fórmula de Bháskara

Para ecuaciones de la forma:

ax2+bx+c=0ax^2 + bx + c = 0ax2+bx+c=0

se utiliza la fórmula general:

x=−b±b2−4ac2ax=\frac{-b\pm\sqrt{b^2-4ac}}{2a}x=2a−b±b2−4ac​​
Grado 3 - Método de Cardano

Permite resolver ecuaciones cúbicas:

ax3+bx2+cx+d=0ax^3+bx^2+cx+d=0ax3+bx2+cx+d=0

mediante transformaciones algebraicas que reducen la ecuación a una forma simplificada.

Grado 4 - Método de Ferrari

Desarrollado por Lodovico Ferrari, permite resolver:

ax4+bx3+cx2+dx+e=0ax^4+bx^3+cx^2+dx+e=0ax4+bx3+cx2+dx+e=0

mediante una ecuación cúbica auxiliar denominada resolvente cúbica.

🛠️ Tecnologías Utilizadas
Tecnología	Uso
Python 3.x	Lenguaje principal
Tkinter	Interfaz gráfica
NumPy	Cálculo numérico y obtención de raíces

📦 Instalación
1. Clonar el repositorio
Shell
git clone https://github.com/usuario/polysolver.git
cd polysolver
2. Crear entorno virtual (opcional)

Windows:

Shell
python -m venv venv
venv\Scripts\activate

Linux / macOS:

Shell
python3 -m venv venv
source venv/bin/activate
 
3. Instalar dependencias

Shell
pip install numpy

▶️ Ejecución
Ejecuta la aplicación con:

Shell
python polysolver.py

🚀 Uso

Paso 1
Selecciona el grado de la ecuación:
2
3
4

Paso 2
Introduce los coeficientes desde el término de mayor grado hasta el término independiente.

Ejemplo:

Para:
x2−1=0x^2 - 1 = 0x2−1=0

introducir:
a2 = 1
a1 = 0
a0 = -1

Paso 3
Pulsa:
RESOLVER ECUACIÓN

Paso 4
Visualiza las raíces calculadas.

Ejemplo:

Plain Text
Ecuación: x² - 1 = 0
 
Raíces encontradas (2 en total):
 
x1 = 1.000000
x2 = -1.000000

📁 Estructura del Proyecto
Plain Text
polysolver/
│
├── polysolver.py
├── README.md
├── requirements.txt
└── images/
└── polysolver.png
📋 Dependencias

Archivo requirements.txt

Plain Text
numpy>=1.24.0
🔍 Funcionalidades Principales
Formateo de raíces
Python
format_complex_root()

Convierte raíces complejas en formato legible:

Plain Text
a + bi
Construcción de polinomios
Python
format_polinomio()

Genera una representación textual de la ecuación introducida.

Resolución de ecuaciones
Python
solve_equation()

Valida los coeficientes ingresados y obtiene las raíces mediante:

Python
numpy.roots()
💡 Ejemplos
Ecuación Cuadrática
Plain Text
x² - 5x + 6 = 0

Resultado:

Plain Text
x1 = 3
x2 = 2
Ecuación Cúbica
Plain Text
x³ - 6x² + 11x - 6 = 0

Resultado:

Plain Text
x1 = 1
x2 = 2
x3 = 3
Ecuación Cuártica
Plain Text
x⁴ - 5x² + 4 = 0

Resultado:

Plain Text
x1 = 2
x2 = -2
x3 = 1
x4 = -1
🎓 Objetivo Educativo

PolySolver no solo permite obtener soluciones numéricas, sino que también introduce a estudiantes y entusiastas de las matemáticas a los principales métodos algebraicos desarrollados en la historia para resolver ecuaciones polinómicas.

🤝 Contribuciones

Las contribuciones son bienvenidas.

Si deseas mejorar la aplicación:

Haz un Fork del proyecto.
Crea una rama para tu funcionalidad.
Realiza tus cambios.
Envía un Pull Request.

📄 Licencia

Este proyecto se distribuye bajo la licencia Apache 2.0.

Plain Text
Apache 2.0 License
Copyright (c) 2026

👨‍💻 Autores

Mauricio Chávez Pichardo, 
Carlos Alberto Sotero Zamora, 
Humberto Dorantes Benavídez, 
Miguel Ángel Martínez Cruz, 
Felipe de Jesús Dorantes Benavídez,
Tanya Arenas Resendiz

México 🇲🇽

⭐ Si este proyecto te resulta útil, no olvides dejar una estrella en GitHub.
