#1
#import streamlit as st — importa la librería Streamlit para crear la interfaz web; la usamos con el alias st.

#import pandas as pd — importa pandas, la librería para manipulación tabular de datos; alias pd.

#import numpy as np — importa NumPy para operaciones numéricas (vectores, polinomios, números aleatorios); alias np.

#import matplotlib.pyplot as plt — importa la parte de matplotlib para graficar; alias plt.
import streamlit as st 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#2
#t.set_page_config(...) — configura la página Streamlit:

#page_title="Dashboard de Ventas": título que aparece en la pestaña del navegador.

#layout="wide": usa un layout ancho (más espacio horizontal) en lugar del layout estrecho por defecto.

st.set_page_config(
    page_title="Dashboard de Ventas",
    layout="wide"
)

#3

#def mostrar_info_usuario(): — definición de la función que muestra información del usuario cuando no hay datos cargados.

#st.markdown("# Sube un archivo CSV para empezar") — renderiza un encabezado (Markdown) grande que invita a subir un CSV. El # es sintaxis Markdown para un H1.

#with st.container(border=True): — crea un contenedor visual (una caja) donde agrupar los siguientes elementos. border=True intenta mostrar un borde alrededor (según versión de Streamlit y estilo).

#st.markdown("**Legajo:** 58736") — imprime en negrita la etiqueta Legajo y el número 58736.

#st.markdown("**Nombre:** Juarez Hindi, Lucas David") — imprime nombre en negrita.

#st.markdown("**Comisión:** C5") — imprime comisión en negrita.
def mostrar_info_usuario():
    st.markdown("# Sube un archivo CSV para empezar")
    with st.container(border=True):
        st.markdown("**Legajo:** 58736")
        st.markdown("**Nombre:** Juarez Hindi, Lucas David") 
        st.markdown("**Comisión:** C5")

#4

#def cargar_datos(): — función que muestra el uploader en la barra lateral y lee el CSV si se sube.

#archivo_subido = st.sidebar.file_uploader("Cargar archivo CSV", type="csv") — widget en la sidebar (barra lateral) para subir archivos. Solo acepta tipo csv. Devuelve un objeto tipo UploadedFile (o None si no subieron nada).

#if archivo_subido: — comprueba si el usuario subió algo; si no, archivo_subido es None.

#df = pd.read_csv(archivo_subido) — lee el CSV subido y lo convierte en DataFrame.

#df.columns = ['sucursal', 'producto', 'año', 'mes', 'unidades', 'ingreso', 'costo'] — renombra las columnas del DataFrame exactamente a esa lista (importante: el CSV debe tener exactamente 7 columnas o fallará).

#df['orden'] = df.index — crea una columna orden que guarda el índice original (para recordar el orden de aparición de filas).

#return df, True — devuelve el DataFrame y True indicando que hubo carga exitosa.

#else: return None, False — si no hay archivo, devuelve None y False.
def cargar_datos():
    archivo_subido = st.sidebar.file_uploader("Cargar archivo CSV", type="csv")
    if archivo_subido:
        df = pd.read_csv(archivo_subido)
        df.columns = ['sucursal', 'producto', 'año', 'mes', 'unidades', 'ingreso', 'costo']
        df['orden'] = df.index  
        return df, True
    else:
        return None, False

#5
#def obtener_metricas(df): — recibe el DataFrame con ventas y calcula métricas por producto.

#df['precio_promedio'] = df['ingreso'] / df['unidades'] — crea columna precio_promedio dividiendo ingreso total entre unidades vendidas (asume unidades > 0).

#df['margen'] = (df['ingreso'] - df['costo']) / df['ingreso'] — crea margen como (ingreso - costo) / ingreso, resultado entre 0 y 1 (o negativo si pérdida).

#resumen = df.groupby('producto', sort=False).agg({...}).reset_index() — agrupa por producto y aplica agregaciones:

#'precio_promedio': 'mean' — promedio del precio por producto (promedia los precio_promedio por filas).

#'margen': 'mean' — margen promedio por producto.

#'unidades': 'sum' — suma total de unidades por producto.

#'orden': 'min' — toma el mínimo de orden para cada producto (sirve para mantener el orden de aparición original).

#sort=False en groupby evita reordenar el índice de agrupación y mantiene el orden de aparición si es posible.

#.reset_index() convierte el índice producto en columna para tener un DataFrame normal.

#resumen = resumen.sort_values('orden') — ordena el resumen por la columna orden para respetar el orden original.

#return resumen — devuelve el DataFrame resumen con métricas por producto.

def obtener_metricas(df):
    df['precio_promedio'] = df['ingreso'] / df['unidades']
    df['margen'] = (df['ingreso'] - df['costo']) / df['ingreso']
    resumen = df.groupby('producto', sort=False).agg({
        'precio_promedio': 'mean',
        'margen': 'mean',
        'unidades': 'sum',
        'orden': 'min'
    }).reset_index()
    resumen = resumen.sort_values('orden')
    return resumen

#6

#def crear_grafico(df, producto): — crea y devuelve un matplotlib.figure que muestra la evolución mensual de ventas para producto.

#agrupado = df.groupby(['año', 'mes']).agg({'unidades': 'sum'}).reset_index() — agrupa las filas por combinación (año, mes) y suma unidades. Esto da totales mensuales.

#agrupado['mes'] = agrupado['mes'].astype(str).str.zfill(2) — convierte mes a string y lo rellena con ceros a la izquierda (por ejemplo 1 -> 01) para construir una fecha válida.

#agrupado['fecha'] = pd.to_datetime(agrupado['año'].astype(str) + '-' + agrupado['mes'] + '-01') — concatena año y mes con -01 para crear una fecha del primer día del mes y la convierte a datetime.

#agrupado = agrupado.sort_values('fecha') — ordena por fecha ascendente.

#fig, ax = plt.subplots(figsize=(9, 6)) — crea figura y ejes de matplotlib con tamaño 9x6 pulgadas.

#ax.plot(agrupado['fecha'], agrupado['unidades'], label=f"{producto}", color='#1E88E5', linewidth=2) — grafica la serie de unidades en función de fecha. label pone el nombre, color y linewidth dan estilo.

#z = np.polyfit(np.arange(len(agrupado)), agrupado['unidades'], 1) — ajusta una recta (polinomio de grado 1) usando polyfit. El eje x utilizado es np.arange(len(agrupado)) (0,1,2,...), es decir índices temporales consecutivos — esto es común cuando los timestamps no son uniformes o es más simple usar índices.

#p = np.poly1d(z) — crea una función polinómica p(x) a partir de los coeficientes z.

#ax.plot(agrupado['fecha'], p(np.arange(len(agrupado))), linestyle='--', color='crimson', label="Tendencia", linewidth=1.5) — grafica la línea de tendencia usando la misma escala x (índices) pero muestra las fechas en el eje x. Estilo con linestyle='--' y color rojo.

#ax.set_title(...) — título del gráfico.

#ax.set_ylabel("Unidades Vendidas") — etiqueta del eje y.

#ax.legend() — muestra la leyenda (producto y tendencia).

#return fig — devuelve la figura para que Streamlit la muestre con st.pyplot(fig).

def crear_grafico(df, producto):
    agrupado = df.groupby(['año', 'mes']).agg({
        'unidades': 'sum'
    }).reset_index()
    agrupado['mes'] = agrupado['mes'].astype(str).str.zfill(2)
    agrupado['fecha'] = pd.to_datetime(agrupado['año'].astype(str) + '-' + agrupado['mes'] + '-01')
    agrupado = agrupado.sort_values('fecha')
    fig, ax = plt.subplots(figsize=(9, 6))  
    ax.plot(agrupado['fecha'], agrupado['unidades'], label=f"{producto}", color='#1E88E5', linewidth=2)
    z = np.polyfit(np.arange(len(agrupado)), agrupado['unidades'], 1)#calcula la linea de tendencia
    p = np.poly1d(z)#calcula la linea de tendencia
    ax.plot(agrupado['fecha'], p(np.arange(len(agrupado))), linestyle='--', color='crimson', label="Tendencia", linewidth=1.5)
    ax.set_title(f"Evolución de Ventas Mensual - {producto}", fontsize=12)
    ax.set_ylabel("Unidades Vendidas")
    ax.legend()
    return fig

#7

#formatear_numero: recibe un número y lo devuelve formateado con separadores de miles y sin decimales; por ejemplo 1234567 → "1,234,567". 
#El formato :,.0f es formato de Python para número flotante u entero.
def formatear_numero(numero):
    return f"{numero:,.0f}"

#8
#mostrar_metricas(...) — muestra tres métricas en Streamlit usando st.metric:

#st.metric(label, value, delta, delta_color="normal") crea una tarjeta con label, value y delta (cambio).

#"Precio Promedio": valor formateado como $ + número sin decimales; delta es cambio_precio con 2 decimales y %.

#"Margen Promedio": f"{margen:.0%}" muestra el margen en formato porcentaje sin decimales (ej. 0.2345 → 23%). Nota: esto redondea al entero más cercano.

#"Unidades Vendidas": muestra las unidades formateadas con miles; delta usa cambio_unidades.

#Observación: cambio_precio y cambio_unidades se generan con números aleatorios en el main, por eso los deltas cambian cada recarga.
def mostrar_metricas(producto, precio_promedio, margen, unidades, cambio_precio, cambio_unidades):
    st.metric("Precio Promedio", f"${formatear_numero(precio_promedio)}", f"{cambio_precio:.2f}%", delta_color="normal")
    st.metric("Margen Promedio", f"{margen:.0%}", f"{cambio_unidades:.2f}%", delta_color="normal")
    st.metric("Unidades Vendidas", formatear_numero(unidades), f"{cambio_unidades:.2f}%", delta_color="normal")

#9

#df, datos_cargados = cargar_datos() — llama a la función para obtener el DataFrame y un booleano que indica si se cargaron datos.

#if not datos_cargados: — si no hay CSV subido:

#mostrar_info_usuario() — muestra el mensaje e info del usuario.

#return — sale de main() para no ejecutar el resto (esto evita errores por falta de df).

#st.title("Dashboard de Ventas") — título principal de la página (aparecerá grande).

#sucursales = ["Todas"] + df['sucursal'].unique().tolist() — crea una lista de sucursales con la opción "Todas" en primer lugar y luego todas las sucursales únicas del DataFrame.

#sucursal_seleccionada = st.sidebar.selectbox("Elige una Sucursal", sucursales) — widget en la sidebar para elegir sucursal; devuelve la selección.

#if sucursal_seleccionada != "Todas": df = df[df['sucursal'] == sucursal_seleccionada] — si el usuario elige una sucursal concreta, filtra el DataFrame a solo esa sucursal.

#metricas = obtener_metricas(df) — llama a la función que calcula métricas por producto y devuelve el resumen.

#for _, fila in metricas.iterrows(): — itera por cada fila del DataFrame metricas (cada fila corresponde a un producto).

#st.divider() — dibuja una línea separadora (según versión de Streamlit).

#with st.container(border=True): — crea un contenedor por producto.

#st.subheader(fila['producto']) — muestra el nombre del producto como subheader.

#col1, col2 = st.columns([2, 3], gap="large") — crea dos columnas dentro del contenedor: col1 ocupa proporción 2 y col2 proporción 3; gap="large" controla el espacio entre columnas.

#with col1: — en la columna 1 se muestran las métricas numéricas:

#cambio_precio = np.random.uniform(-20, 20) — genera un número aleatorio entre -20 y 20 (porcentaje simulado).

#cambio_unidades = np.random.uniform(-10, 10) — similar para unidades.

#mostrar_metricas(...) — llama la función para renderizar las 3 métricas con esos valores.

#with col2: — en la columna 2 se muestra el gráfico:

#datos_producto = df[df['producto'] == fila['producto']] — filtra filas del DataFrame original para el producto actual.

#grafico = crear_grafico(datos_producto, fila['producto']) — crea la figura con la evolución de unidades por mes.

#st.pyplot(grafico) — renderiza la figura matplotlib en Streamlit.

def main():
    
    df, datos_cargados = cargar_datos()

    if not datos_cargados:
        mostrar_info_usuario()
        return

    st.title("Dashboard de Ventas")
    
    sucursales = ["Todas"] + df['sucursal'].unique().tolist()
    sucursal_seleccionada = st.sidebar.selectbox("Elige una Sucursal", sucursales)
    if sucursal_seleccionada != "Todas":
        df = df[df['sucursal'] == sucursal_seleccionada]
    
    metricas = obtener_metricas(df)
    for _, fila in metricas.iterrows():
        st.divider()  
        with st.container(border=True):
            st.subheader(fila['producto'])
            
            col1, col2 = st.columns([2, 3], gap="large")  
            with col1:
                cambio_precio = np.random.uniform(-20, 20)  
                cambio_unidades = np.random.uniform(-10, 10)  
                mostrar_metricas(
                    producto=fila['producto'],
                    precio_promedio=fila['precio_promedio'],
                    margen=fila['margen'],  
                    unidades=fila['unidades'],
                    cambio_precio=cambio_precio,
                    cambio_unidades=cambio_unidades
                )
            with col2:
                datos_producto = df[df['producto'] == fila['producto']]
                grafico = crear_grafico(datos_producto, fila['producto'])
                st.pyplot(grafico)

#10
#Común en scripts Python: si el archivo se ejecuta directamente (python app.py) entonces __name__ == "__main__" y se llama a main().

#En Streamlit, Streamlit ejecuta el script y esto fuerza la llamada a main(). 
#También habría funcionado llamar a main() sin este if, pero la guardia es buena práctica.
if __name__ == "__main__":
    main()