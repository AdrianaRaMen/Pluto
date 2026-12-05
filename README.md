# Pluto
Finanzas personales

Proyecto de Fundamentos de Programación (TC1038).
Hecho por Adriana Mendoza Ramírez - A01716899

## Contexto
Tema del proyecto: Finanzas personales.

El proyecto consiste en desarrollar Pluto, un programa de finanzas personales que permitirá a los usuarios registrar sus gastos y administrar sus ingresos para distribuir su dinero de una manera más organizada y consciente. El proyecto surge de la necesidad de contar con herramientas que faciliten el control de las finanzas personales, ya que una parte importante de la población enfrenta dificultades para administrar sus recursos. De acuerdo con la Comisión Nacional para la Protección y Defensa de los Usuarios de Servicios Financieros (CONDUSEF), el 45.9 % de la población señaló que casi nunca o nunca le sobra dinero al final del mes, mientras que el 34.6 % manifestó tener poca o ninguna capacidad para hacer frente a gastos inesperados. Asimismo, el 56.1 % indicó que poco o nada asegura su futuro financiero y el 52.7 % expresó tener poca o ninguna tranquilidad respecto a la suficiencia de sus ahorros (CONDUSEF, s. f.).

En este contexto, Pluto busca ser una herramienta que facilite el registro y la organización de los movimientos financieros del usuario, desde sus ingresos hasta sus gastos en categorías como alimentación, vivienda, transporte, salud, educación y entretenimiento. A partir de esta información, el programa podrá mostrar los gastos realizados y generar reportes que permitan identificar las categorías en las que se destina una mayor cantidad de dinero. De esta manera, el usuario podrá reconocer sus principales patrones de gasto y tomar decisiones más informadas sobre la administración de sus recursos.

Como mejora futura, Pluto podría incluir metas de ahorro que permitan al usuario establecer objetivos financieros, conocer su avance y calcular cuánto dinero necesita para alcanzarlos. Esto resulta relevante considerando que el bienestar financiero en México obtuvo una puntuación de 52.8 puntos sobre 100, de acuerdo con el índice utilizado por la CONDUSEF (CONDUSEF, s. f.).

Este proyecto es interesante porque utiliza Python para abordar una situación de la vida cotidiana y convertir la administración de las finanzas personales en un proceso más sencillo y comprensible. Finalmente, el desarrollo de Pluto permitirá aplicar de manera práctica los conocimientos adquiridos durante el curso.

Referencia
Comisión Nacional para la Protección y Defensa de los Usuarios de Servicios Financieros. (s. f.). Bienestar o salud financiera. Gobierno de México. https://www.condusef.gob.mx/?p=contenido&idc=2448&idcat=1

## Algoritmo
Viene dentro del archivo "Algoritmo del proyecto_corregido_Adriana Mendoza Ramírez_A01716899.pdf" adjunto.

## Qué hace el programa
- Registra ingresos y de dónde vino el dinero.
- Registra gastos con su categoría.
- Muestra el historial y cuánto dinero le queda al usuario.
- Busca gastos por categoría.
- Guarda todo al salir para que los datos sigan ahí la próxima vez que se abra.

## Qué se necesita
- Tener Python 3 instalado.
- La librería pandas. Se instala escribiendo esto en la terminal:
```
python -m pip install pandas
```

## Cómo se usa
1. Se descarga el repositorio (botón verde "Code" y luego "Download ZIP") y se descomprime.
2. Se abre la carpeta del proyecto en Visual Studio Code o en la terminal.
3. Se ejecuta el archivo pluto.py. En la terminal se escribe:
```
python pluto.py
```
Importante: el programa debe ejecutarse desde dentro de la carpeta del proyecto, porque ahí están los archivos de datos.

4. Aparece el menú. El usuario escribe el número de la opción y presiona Enter:
   - 1: Registrar ingreso. Pide la cantidad (por ejemplo 500) y de dónde salió el dinero.
   - 2: Registrar gasto. Pide la cantidad y la categoría (comida, transporte, escuela, salud, entretenimiento, vivienda o gustos). Si se escribe otra, se guarda como "otros".
   - 3: Ver historial. Muestra los ingresos, los gastos y el dinero disponible.
   - 4: Buscar gastos. El usuario escribe una categoría y el programa muestra cuánto se gastó en ella.
   - 5: Salir. Guarda los datos y el resumen.

5. Siempre se debe salir con la opción 5; si no, no se guarda lo que se registró.

Si el usuario escribe letras o un número negativo en la cantidad, el programa la vuelve a pedir.

## Archivos
- pluto.py: el programa principal.
- funciones_archivos.py: funciones para revisar si un archivo existe y abrirlo.
- historialIngresos.csv y historialGastos.csv: aquí se guardan los ingresos y los gastos.
- datos/movimientos.txt: todos los movimientos registrados.
- datos/resumen.txt: el resumen que se genera al salir.

Los archivos ya traen algunos datos de ejemplo para probar el programa.

## Librerías y funciones utilizadas
- pandas, para guardar y cargar los datos en archivos CSV:
  - pandas.DataFrame: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html
  - DataFrame.to_csv: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_csv.html
  - pandas.read_csv: https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html
  - Series.to_list: https://pandas.pydata.org/docs/reference/api/pandas.Series.to_list.html
- pathlib, para revisar si un archivo existe: https://docs.python.org/3/library/pathlib.html
- open con encoding="utf-8", para leer y escribir los archivos de texto: https://docs.python.org/3/builtins/functions.html#open
- Métodos de cadenas (isdigit, strip, replace, count), para validar lo que escribe el usuario: https://docs.python.org/3/builtins/stdtypes.html
