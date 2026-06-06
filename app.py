print("¡Hola! Streamlit está leyendo este archivo...")
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pulp

# ==========================================
# 1. Configuración de la página y estilo visual
# ==========================================
st.set_page_config(page_title="Infografía Interactiva: Optimización CDMX", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');
    .retro-title {
        font-family: 'Press Start 2P', monospace;
        color: #E52521;
        text-shadow: 2px 2px 0px #000000;
        font-size: 22px;
        margin-bottom: 20px;
    }
    .retro-text {
        font-family: 'Press Start 2P', monospace;
        font-size: 11px;
        color: #43B047;
    }
    .section-header {
        color: #E52521;
        border-bottom: 2px solid #43B047;
        padding-bottom: 5px;
        margin-top: 30px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="retro-title"> Redes de Optimización CDMX</div>', unsafe_allow_html=True)
st.markdown('<div class="retro-text">Desarrollado por: Christian Gabriel Villafuerte Aguilar y Esteban Gonzalez</div><br>', unsafe_allow_html=True)

# ==========================================
# 2. Definición de la Red Base
# ==========================================
@st.cache_resource
def crear_red_metro():
    G = nx.Graph()
    pos = {
        'Politécnico': (8, 12), 'Indios Verdes': (12, 11), 'Inst. del Petróleo': (6, 11),
        '18 de Marzo': (10, 10), 'Rosario': (2, 11), '4 Caminos': (-1, 10),
        'Martín Carrera': (12, 8.5), 'La Raza': (7, 9), 'Tacuba': (2, 9),
        'Buenavista': (3.5, 8.5), 'Guerrero': (5, 8), 'Consulado': (9, 7.5),
        'Hidalgo': (3.5, 7), 'Garibaldi': (6.5, 6.5), 'Oceanía': (11, 6),
        'Ciudad Azteca': (14, 5.5), 'Bellas Artes': (5, 5.5), 'Morelos': (8, 5),
        'Tacubaya': (0, 6.5), 'Observatorio': (-2, 6.5), 'Balderas': (2, 5.5),
        'Salto del Agua': (3.5, 4.5), 'San Lázaro': (10, 4.5), 'Pino Suárez': (5, 3.5),
        'Candelaria': (7.5, 3.5), 'Pantitlán': (12, 3), 'La Paz': (14, 1),
        'Centro Médico': (1.5, 3), 'Chabacano': (4.5, 2), 'Jamaica': (7, 2),
        'Mixcoac': (-1, 2.5), 'Barranca del Muerto': (-3, 1.5), 'Zapata': (1, 1),
        'Universidad': (-1, -0.5), 'Ermita': (3, -0.5), 'Santa Anita': (6.5, 0.5),
        'Tasqueña': (1, -2), 'Atlalilco': (5, -1.5), 'Const. de 1917': (7, -3),
        'Tláhuac': (3, -3)
    }
    
    edges = [
        ('Politécnico', 'Inst. del Petróleo', 2), ('Rosario', 'Inst. del Petróleo', 8),
        ('Inst. del Petróleo', '18 de Marzo', 4), ('Inst. del Petróleo', 'La Raza', 4),
        ('18 de Marzo', 'Indios Verdes', 2), ('18 de Marzo', 'La Raza', 4),
        ('18 de Marzo', 'Martín Carrera', 4), ('Rosario', 'Tacuba', 12),
        ('4 Caminos', 'Tacuba', 4), ('Tacuba', 'Hidalgo', 8), ('Tacuba', 'Tacubaya', 6),
        ('La Raza', 'Guerrero', 4), ('La Raza', 'Consulado', 4), ('Buenavista', 'Guerrero', 2),
        ('Martín Carrera', 'Consulado', 6), ('Consulado', 'Oceanía', 6),
        ('Consulado', 'Morelos', 4), ('Guerrero', 'Hidalgo', 2), ('Guerrero', 'Garibaldi', 2),
        ('Hidalgo', 'Bellas Artes', 2), ('Hidalgo', 'Balderas', 4), ('Garibaldi', 'Bellas Artes', 2),
        ('Garibaldi', 'Morelos', 6), ('Oceanía', 'Ciudad Azteca', 24), ('Oceanía', 'San Lázaro', 6),
        ('Oceanía', 'Pantitlán', 6), ('Bellas Artes', 'Salto del Agua', 4),
        ('Bellas Artes', 'Pino Suárez', 4), ('Morelos', 'San Lázaro', 2),
        ('Morelos', 'Candelaria', 2), ('San Lázaro', 'Candelaria', 2),
        ('San Lázaro', 'Pantitlán', 8), ('Pantitlán', 'La Paz', 18),
        ('Observatorio', 'Tacubaya', 3), ('Tacubaya', 'Balderas', 8),
        ('Tacubaya', 'Centro Médico', 4), ('Tacubaya', 'Mixcoac', 4),
        ('Balderas', 'Salto del Agua', 2), ('Balderas', 'Centro Médico', 4),
        ('Salto del Agua', 'Pino Suárez', 2), ('Pino Suárez', 'Candelaria', 2),
        ('Pino Suárez', 'Chabacano', 4), ('Candelaria', 'Jamaica', 4),
        ('Mixcoac', 'Barranca del Muerto', 2), ('Mixcoac', 'Zapata', 4),
        ('Centro Médico', 'Zapata', 4), ('Centro Médico', 'Chabacano', 4),
        ('Zapata', 'Universidad', 6), ('Zapata', 'Ermita', 5),
        ('Chabacano', 'Ermita', 8), ('Chabacano', 'Jamaica', 2),
        ('Jamaica', 'Pantitlán', 8), ('Jamaica', 'Santa Anita', 2),
        ('Ermita', 'Tasqueña', 4), ('Ermita', 'Atlalilco', 5),
        ('Santa Anita', 'Atlalilco', 8), ('Atlalilco', 'Const. de 1917', 6),
        ('Atlalilco', 'Tláhuac', 18)
    ]
    G.add_weighted_edges_from(edges)
    return G, pos

G_base, pos = crear_red_metro()

# ==========================================
# 3. Textos Teóricos de la Rúbrica
# ==========================================
with st.expander("1. Introducción y Planteamiento del Problema", expanded=False):
    st.markdown("""
    ### Introducción
    En esta infografía interactiva abordamos la mejora del flujo y la infraestructura del sistema de transporte público (Metro) de la CDMX. Para lograrlo, aplicamos tres técnicas de investigación de operaciones:
    * **Algoritmo de Dijkstra:** Técnica de grafos que encuentra el camino más corto evaluando iterativamente los nodos adyacentes con menor peso acumulado. Se utilizará para minimizar el tiempo de traslado entre estaciones.
    * **Algoritmo de Kruskal:** Método voraz (greedy) que ordena las aristas por peso de menor a mayor y las une evitando ciclos, garantizando un Árbol de Expansión Mínima (MST). Útil para redes de cableado o mantenimiento.
    * **Programación Entera Binaria (Cobertura de Conjuntos):** Modelo matemático donde las variables de decisión solo toman valores de 0 (no instalar) o 1 (instalar). Busca minimizar el costo asegurando que un servicio cubra una demanda específica.

    ### Planteamiento del Problema
    La movilidad y logística en la CDMX enfrentan retos de saturación y fallas operativas. Se requiere un análisis matemático para dar respuesta a tres necesidades clave de la red:
    1. Orientar a los usuarios de manera óptima para reducir sus tiempos de traslado, minimizando la carga en el sistema.
    2. Planificar la modernización de la red de fibra óptica interconectando todas las estaciones con la menor cantidad de cableado posible.
    3. Asignar presupuesto de manera eficiente para instalar módulos de atención médica, asegurando que cualquier estación que no tenga un módulo propio, cuente con uno a máximo una estación de distancia.
    """)

# ==========================================
# 4. Solución y Simulador (Interfaz de Usuario)
# ==========================================
st.markdown('<h2 class="section-header">2. Solución: Simulador Interactivo</h2>', unsafe_allow_html=True)

opciones = [
    "Técnica 1: Ruta más corta (Dijkstra)", 
    "Técnica 2: Árbol de peso mínimo (Kruskal)",
    "Técnica 3: Módulos de Seguridad (Programación Entera)",
    "What-If 1: Cierre de Balderas (Dijkstra)",
    "What-If 2: Modernización de Vías (Kruskal)"
]
algoritmo = st.sidebar.radio("Selecciona el modelo a simular:", opciones)

col1, col2 = st.columns([1.2, 2.5])

with col1:
    st.markdown("### Parámetros y Resultados")
    
    # --------------------------------------------------------
    # TÉCNICA 1: DIJKSTRA NORMAL
    # --------------------------------------------------------
    if algoritmo == "Técnica 1: Ruta más corta (Dijkstra)":
        st.write("**Modelo:** Algoritmo de Dijkstra.")
        st.write("Instrucciones: Selecciona la estación de partida y la estación de llegada. Presiona el botón para calcular la ruta que acumule el menor tiempo de viaje.")
        origen = st.selectbox("Origen:", list(G_base.nodes()), index=5)
        destino = st.selectbox("Destino:", list(G_base.nodes()), index=33)
        
        if st.button("Calcular Ruta"):
            try:
                ruta = nx.dijkstra_path(G_base, origen, destino, weight='weight')
                costo = nx.dijkstra_path_length(G_base, origen, destino, weight='weight')
                st.success(f"**Tiempo Total:** {costo} minutos")
                st.info(f"**Ruta:** {' ➔ '.join(ruta)}")
                
                G_draw = G_base
                ruta_edges = list(zip(ruta, ruta[1:]))
                edge_colors = ['red' if (u, v) in ruta_edges or (v, u) in ruta_edges else 'lightgray' for u, v in G_draw.edges()]
                edge_widths = [3.0 if (u, v) in ruta_edges or (v, u) in ruta_edges else 1.0 for u, v in G_draw.edges()]
                node_colors = ['#ffcccc' if n in ruta else 'white' for n in G_draw.nodes()]
            except nx.NetworkXNoPath:
                st.error("No hay ruta disponible.")
    
    # --------------------------------------------------------
    # TÉCNICA 2: KRUSKAL NORMAL
    # --------------------------------------------------------
    elif algoritmo == "Técnica 2: Árbol de peso mínimo (Kruskal)":
        st.write("**Modelo:** Algoritmo de Kruskal.")
        st.write("Instrucciones: Presiona el botón para generar el árbol que conecta todas las estaciones de la red sin formar ciclos cerrados, garantizando el mínimo costo en infraestructura.")
        if st.button("Calcular Árbol Eléctrico"):
            mst = nx.minimum_spanning_tree(G_base, weight='weight', algorithm='kruskal')
            costo = sum(d['weight'] for u, v, d in mst.edges(data=True))
            st.success(f"**Costo Total del Cableado:** {costo} unidades")
            st.info(f"**Total de conexiones necesarias:** {mst.number_of_edges()} tramos")
            
            G_draw = G_base
            mst_edges = list(mst.edges())
            edge_colors = ['#43B047' if (u, v) in mst_edges or (v, u) in mst_edges else 'lightgray' for u, v in G_draw.edges()]
            edge_widths = [3.0 if (u, v) in mst_edges or (v, u) in mst_edges else 1.0 for u, v in G_draw.edges()]
            node_colors = ['white' for n in G_draw.nodes()]

    # --------------------------------------------------------
    # TÉCNICA 3: PROGRAMACIÓN ENTERA BINARIA (COBERTURA)
    # --------------------------------------------------------
    elif algoritmo == "Técnica 3: Módulos de Seguridad (Programación Entera)":
        st.write("**Modelo:** Problema de Cobertura de Conjuntos (Set Covering) resuelto mediante programación entera.")
        st.write("Instrucciones: El sistema evaluará las adyacencias de la red para encontrar la ubicación óptima de los módulos de atención. Presiona el botón para resolver el modelo matemático.")
        
        st.latex(r"\min Z = \sum_{i \in V} x_i")
        st.latex(r"s.a: x_i + \sum_{j \in N(i)} x_j \ge 1 \quad \forall i")
        st.latex(r"x_i \in \{0,1\}")
        
        if st.button("Optimizar Ubicación de Módulos"):
            # Modelo PuLP
            prob = pulp.LpProblem("Cobertura_Seguridad", pulp.LpMinimize)
            nodos = list(G_base.nodes())
            
            # Variables binarias
            x = pulp.LpVariable.dicts("hub", nodos, cat=pulp.LpBinary)
            
            # Función Objetivo: Minimizar módulos
            prob += pulp.lpSum([x[i] for i in nodos])
            
            # Restricciones de cobertura
            for i in nodos:
                vecinos = list(G_base.neighbors(i))
                prob += x[i] + pulp.lpSum([x[j] for j in vecinos]) >= 1
                
            prob.solve()
            
            centros_instalados = [i for i in nodos if x[i].varValue == 1.0]
            
            st.success(f"**Módulos óptimos requeridos:** {len(centros_instalados)}")
            st.info(f"**Ubicaciones:** {', '.join(centros_instalados)}")
            
            G_draw = G_base
            edge_colors = ['lightgray' for u, v in G_draw.edges()]
            edge_widths = [1.0 for u, v in G_draw.edges()]
            node_colors = ['cyan' if n in centros_instalados else 'white' for n in G_draw.nodes()]

    # --------------------------------------------------------
    # WHAT-IF 1: CIERRE BALDERAS
    # --------------------------------------------------------
    elif algoritmo == "What-If 1: Cierre de Balderas (Dijkstra)":
        st.write("**Análisis de Sensibilidad (What-If 1)**")
        st.write("Explicación: Se penaliza la estación 'Balderas' asignándole un valor $M$ (costo artificialmente alto) a todos sus arcos conectados. Esto obliga al algoritmo a encontrar la siguiente ruta óptima.")
        st.warning("Simulación: Estación Balderas inhabilitada (Penalización M = 9999).")
        origen = st.selectbox("Origen:", list(G_base.nodes()), index=5)
        destino = st.selectbox("Destino:", list(G_base.nodes()), index=33)
        
        if st.button("Recalcular Ruta Alterna"):
            G_whatif = G_base.copy()
            for neighbor in list(G_whatif.neighbors('Balderas')):
                G_whatif['Balderas'][neighbor]['weight'] = 9999
                
            try:
                ruta = nx.dijkstra_path(G_whatif, origen, destino, weight='weight')
                costo = nx.dijkstra_path_length(G_whatif, origen, destino, weight='weight')
                st.success(f"**Nuevo Costo Total:** {costo} minutos")
                st.info(f"**Ruta Alterna:** {' ➔ '.join(ruta)}")
                
                G_draw = G_whatif
                ruta_edges = list(zip(ruta, ruta[1:]))
                
                edge_colors, edge_widths, edge_styles = [], [], []
                for u, v in G_draw.edges():
                    if (u, v) in ruta_edges or (v, u) in ruta_edges:
                        edge_colors.append('darkorange')
                        edge_widths.append(3.5)
                        edge_styles.append('solid')
                    elif u == 'Balderas' or v == 'Balderas':
                        edge_colors.append('red')
                        edge_widths.append(2.0)
                        edge_styles.append('dashed')
                    else:
                        edge_colors.append('lightgray')
                        edge_widths.append(1.0)
                        edge_styles.append('solid')
                node_colors = ['#ffcccc' if n == 'Balderas' else 'lightyellow' if n in ruta else 'white' for n in G_draw.nodes()]
            except nx.NetworkXNoPath:
                st.error("No hay ruta disponible.")

    # --------------------------------------------------------
    # WHAT-IF 2: MODERNIZACIÓN
    # --------------------------------------------------------
    elif algoritmo == "What-If 2: Modernización de Vías (Kruskal)":
        st.write("**Análisis de Sensibilidad (What-If 2)**")
        st.write("Explicación: Se reducen los pesos en tramos específicos para simular una modernización en la periferia de la red. Esto modifica la estructura del árbol de expansión mínima resultante.")
        st.info("Simulación: Tramos Oceanía-C.Azteca y Pantitlán-La Paz reducen su costo.")
        if st.button("Recalcular Proyecto Eléctrico"):
            G_whatif2 = G_base.copy()
            G_whatif2['Oceanía']['Ciudad Azteca']['weight'] = 5
            G_whatif2['Pantitlán']['La Paz']['weight'] = 6
            
            mst = nx.minimum_spanning_tree(G_whatif2, weight='weight', algorithm='kruskal')
            costo = sum(d['weight'] for u, v, d in mst.edges(data=True))
            st.success(f"**Nuevo Costo del Proyecto:** {costo} unidades")
            
            G_draw = G_whatif2
            mst_edges = list(mst.edges())
            
            edge_colors, edge_widths = [], []
            for u, v in G_draw.edges():
                if ((u == 'Oceanía' and v == 'Ciudad Azteca') or (v == 'Oceanía' and u == 'Ciudad Azteca') or 
                    (u == 'Pantitlán' and v == 'La Paz') or (v == 'Pantitlán' and u == 'La Paz')):
                    edge_colors.append('magenta')
                    edge_widths.append(4.0)
                elif (u, v) in mst_edges or (v, u) in mst_edges:
                    edge_colors.append('#43B047')
                    edge_widths.append(3.0)
                else:
                    edge_colors.append('lightgray')
                    edge_widths.append(1.0)
            node_colors = ['white' for n in G_draw.nodes()]

# ==========================================
# RENDERIZADO DEL GRAFO
# ==========================================
with col2:
    if 'G_draw' in locals():
        fig, ax = plt.subplots(figsize=(14, 12))
        
        # Tamaño dinámico de nodos (más grandes si son hubs de la Técnica 3)
        node_sizes = [1500 if node_colors[i] == 'cyan' else 700 for i, n in enumerate(G_draw.nodes())]
        
        nx.draw_networkx_nodes(G_draw, pos, ax=ax, node_size=node_sizes, node_color=node_colors, edgecolors='black', linewidths=1.5)
        nx.draw_networkx_labels(G_draw, pos, ax=ax, font_size=8, font_weight='bold')
        
        if algoritmo == "What-If 1: Cierre de Balderas (Dijkstra)":
            for i, (u, v) in enumerate(G_draw.edges()):
                nx.draw_networkx_edges(G_draw, pos, edgelist=[(u, v)], ax=ax, 
                                       edge_color=edge_colors[i], width=edge_widths[i], style=edge_styles[i])
        else:
            nx.draw_networkx_edges(G_draw, pos, ax=ax, edge_color=edge_colors, width=edge_widths)
        
        edge_labels = nx.get_edge_attributes(G_draw, 'weight')
        if "What-If 1" in algoritmo:
            for k in edge_labels:
                if edge_labels[k] == 9999: edge_labels[k] = 'M'
                    
        nx.draw_networkx_edge_labels(G_draw, pos, edge_labels=edge_labels, font_size=8, font_color='blue')
        
        plt.axis('off')
        st.pyplot(fig)
    else:
        st.info("Selecciona una técnica en el panel izquierdo y presiona el botón para visualizar el modelo de red.")

# ==========================================
# 5. Conclusiones y Referencias
# ==========================================
with st.expander("3. Interpretación, Conclusiones y Referencias", expanded=False):
    st.markdown("""
    ### Interpretación y Conclusiones
    A lo largo de este proyecto comprobamos cómo distintos modelos ofrecen diferentes respuestas basadas en el objetivo principal:
    
    | Técnica | Enfoque de la Solución | Completitud ante la problemática |
    | :--- | :--- | :--- |
    | **Dijkstra (Ruta Corta)** | Operativa y logística de usuarios. | Parcial. Resuelve la micro-movilidad diaria pero no temas de infraestructura. |
    | **Kruskal (Árbol Mínimo)** | Táctica y de mantenimiento. | Parcial. Ideal para tender cables o hacer redes cerradas eficientes. |
    | **Prog. Entera (Cobertura)** | Estratégica y de presupuesto de seguridad. | **La más completa**. Evalúa todo el sistema binariamente garantizando un 100% de cobertura con recursos limitados. |

    **Conclusión:** Consideramos que la Programación Entera Binaria resultó ser la solución más completa a nivel de planteamiento integral. A diferencia de las técnicas de redes directas que resuelven trayectos de punto A al punto B, las restricciones lógicas y de conjunto aseguran el cumplimiento estricto de las reglas del negocio (100% de cobertura de salud o seguridad), mitigando riesgos globales en el sistema.

    ---
    ### Referencias
    * Taha, H. A. (2017). *Investigación de operaciones* (10.a ed.). Pearson Educación.
    * Apuntes del curso: *Mundo 3 Programación Entera*, Técnicas de Solución y Planteamiento Binario (Problema de Cobertura de Conjuntos).
    """)    