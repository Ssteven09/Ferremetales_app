import streamlit as st

# Configuración de la página (Título en la pestaña del navegador y diseño ancho)
st.set_page_config(page_title="FERREMETALES", page_icon="⚙️💿", layout="wide")

if "total_pagar" not in st.session_state:
    st.session_state.total_pagar = 0.0

#Creamos una memoria para contar cuántas unidades lleva de este disco
if "cantidad_disco_especial" not in st.session_state:
    st.session_state.cantidad_disco_especial = 0

    if "carrito_1" not in st.session_state:
        st.session_state.carrito_1 = 0
        
    if "carrito_2" not in st.session_state:
        st.session_state.carrito_2 = 0
        
    if "carrito_3" not in st.session_state:
        st.session_state.carrito_3 = 0

    if "carrito_4" not in st.session_state:
        st.session_state.carrito_4 = 0

    if "carrito_5" not in st.session_state:
        st.session_state.carrito_5 = 0

    if "carrito_6" not in st.session_state:
        st.session_state.carrito_6 = 0

    if "carrito_7" not in st.session_state:
        st.session_state.carrito_7 = 0

    if "carrito_8" not in st.session_state:
        st.session_state.carrito_8 = 0

    if "carrito_9" not in st.session_state:
        st.session_state.carrito_9 = 0
        
    if "carrito_10" not in st.session_state:
        st.session_state.carrito_10 = 0

    if "carrito_11" not in st.session_state:
        st.session_state.carrito_11 = 0

    if "carrito_12" not in st.session_state:
        st.session_state.carrito_12 = 0

    if "carrito_13" not in st.session_state:
        st.session_state.carrito_13 = 0

    if "carrito_14" not in st.session_state:
        st.session_state.carrito_14 = 0
        
    if "carrito_15" not in st.session_state:
        st.session_state.carrito_15 = 0

if "seccion" not in st.session_state:
    st.session_state.seccion = "inicio"
    
def agregar_al_carrito(precio, nombre_producto):
    st.session_state.total_pagar += precio
    st.session_state.mensaje_totast = f"¡{nombre_producto} añadido al carrito! 🛒"
    
def agregar_disco_promocional():
    st.session_state.cantidad_disco_especial += 1
    
    if st.session_state.cantidad_disco_especial <= 9:
        precio_a_cobrar = 12000
    else:
        precio_a_cobrar = 10000
        
    st.session_state.total_pagar += precio_a_cobrar
    
    st.session_state.mensaje_toast = f"¡Disco añadido! Lllevas {st.session_state.cantidad_disco_especial} unidades"

# --- BARRA LATERAL (Sidebar) ---
st.sidebar.header("🛒 Carrito de Compras")
st.sidebar.subheader(f"Total a pagar: ${st.session_state.total_pagar:,.2f}")
st.sidebar.write("Aquí se mostrarán tus productos seleccionados.")
# Un botón interactivo en la barra lateral
if st.sidebar.button("Vaciar Carrito"):
    st.session_state.total_pagar = 0.0
    st.sidebar.success("¡Carrito vaciado!")
    st.rerun()
    
if st.session_state.seccion == "Ver carrito":

    # --- SECCIÓN DE PAGO (Formulario) ---
    st.subheader("💳 Formulario de Pedido")

    # Usamos st.form para que la página no se recargue con cada clic, sino al final
    with st.form("formulario_pago"):
        nombre = st.text_input("Nombre completo")
        direccion = st.text_input("Dirección de envío")
        metodo_pago = st.selectbox("Método de Pago", ["Tarjeta de Crédito", "PayPal", "Transferencia Bancaria"])
        st.write(f"Total a pagar: ${st.session_state.total_pagar:,.2f}")
        
        # Botón obligatorio para enviar el formulario
        boton_confirmar = st.form_submit_button("Confirmar Compra")
        st.write("Tel. 301 255 8978")

    if boton_confirmar:
        if nombre and direccion:
            st.success(f"¡Gracias por tu compra, {nombre}! Tu pedido será enviado a {direccion}. Pago procesado con {metodo_pago}.")
        else:
            st.error("Por favor, completa los campos de nombre y dirección.")
    
    
st.sidebar.title("Categorías")

# Definimos botones para cada tipo de desco y demas productos
if st.sidebar.button("🏠 Inicio"):
    st.session_state.seccion = "inicio"
    st.rerun() # Recarga la pagina para aplicar el cambio
    
if st.sidebar.button("Discos de corte"):
    st.session_state.seccion = "Discos de corte"
    st.rerun() # Recarga la pagina para aplicar el cambio

if st.sidebar.button("Discos de pulir"):
    st.session_state.seccion = "Discos de pulir"
    st.rerun() # Recarga la pagina para aplicar el cambio
    
if st.sidebar.button("Discos flap"):
    st.session_state.seccion = "Discos flap"
    st.rerun() # Recarga la pagina para aplicar el cambio
    
if st.sidebar.button("Fluxe-cored"):
    st.session_state.seccion = "Fluxe-cored"
    st.rerun() # Recarga la pagina para aplicar el cambio

if st.sidebar.button("Ver carrito"):
    st.session_state.seccion = "Ver carrito"
    st.rerun() # Recarga la pagina para aplicar el cambio
    

# --- ENCABEZADO PRINCIPAL ---
if st.session_state.seccion == "inicio":
    st.write("<== mire nuestro catalogo a la izquierda")
    st.title("⚙️💿 Bienvenido a FERREMETALES S.A.S")
    st.write("Explora nuestros productos disponibles y haz tu compra de forma fácil.")
    st.write("Tambien nos puedes encontrar en nuestro punto fisico en bogota")
    st.write("68 D # 39 - 05 Sur, Barrio Alquería la Fragua, Bogotá")
    st.write("Contactenos al 301 255 8978")
    st.markdown("---") # Línea divisoria


if st.session_state.seccion == "Discos de corte":
    # --- SECCIÓN DE PRODUCTOS (Uso de columnas) ---
    st.subheader("📦 Productos Disponibles")
# Creamos 3 columnas para mostrar los productos lado a lado
    col1, col2, col3 = st.columns(3)

    with col1:
        st.image("imagenes/4,5.png", caption="discos de 4,5", width=180)
        precio_unitario = 1000 
        total_paquete = precio_unitario * 50
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        st.write("min. 50")
        
        sub_col1, sub_col2, sub_col3 = st.columns([1, 1, 1], gap="small")
        
        with sub_col1:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_col1", use_container_width=True):
                if st.session_state.carrito_1 > 0:
                    st.session_state.carrito_1 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 50)
                    st.rerun()
                
        with sub_col2:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_1}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col3:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_col1", use_container_width=True):
                st.session_state.carrito_1 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 50)
                st.rerun()
    
    with col2:
        st.image("imagenes/dewalt.png", caption="discos dewalt de 4,5", width=180)
        precio_unitario = 1000 
        total_paquete = precio_unitario * 50
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        st.write("min. 50")

        sub_col4, sub_col5, sub_col6 = st.columns([1, 1, 1], gap="small")
        
        with sub_col4:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_col2", use_container_width=True):
                if st.session_state.carrito_2 > 0:
                    st.session_state.carrito_2 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 50)
                    st.rerun()
                
        with sub_col5:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_2}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col6:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_col2", use_container_width=True):
                st.session_state.carrito_2 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 50)
                st.rerun()
    
    with col3:
        st.image("imagenes/bosch.png", caption="discos bosch de 4,5", width=180)
        precio_unitario = 1000 
        total_paquete = precio_unitario * 50
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        st.write("min. 50")
        
        sub_col7, sub_col8, sub_col9 = st.columns([1, 1, 1], gap="small")
        
        with sub_col7:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_prod3", use_container_width=True):
                if st.session_state.carrito_3 > 0:
                    st.session_state.carrito_3 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 50)
                    st.rerun()
                
        with sub_col8:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_3}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col9:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_prod3", use_container_width=True):
                st.session_state.carrito_3 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 50)
                st.rerun()
          
    st.write("")
    
    col4, col5, col6 = st.columns(3)
            
    with col4:
        st.image("imagenes/makita.png", caption="discos makita de 4,5", width=180)
        precio_unitario = 1000 
        total_paquete = precio_unitario * 50
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        st.write("min. 50")

        
        sub_col10, sub_col11, sub_col12 = st.columns([1, 1, 1], gap="small")
        
        with sub_col10:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_prod4", use_container_width=True):
                if st.session_state.carrito_4 > 0:
                    st.session_state.carrito_4 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 50)
                    st.rerun()
                
        with sub_col11:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_4}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col12:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_prod4", use_container_width=True):
                st.session_state.carrito_4 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 50)
                st.rerun()
            
    with col5:
        st.image("imagenes/stanley.png", caption="discos stanley de 4,5", width=180)
        precio_unitario = 1000 
        total_paquete = precio_unitario * 50
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        st.write("min. 50")

        sub_col13, sub_col14, sub_col15 = st.columns([1, 1, 1], gap="small")
        
        with sub_col13:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_prod5", use_container_width=True):
                if st.session_state.carrito_5 > 0:
                    st.session_state.carrito_5 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 50)
                    st.rerun()
                
        with sub_col14:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_5}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col15:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_prod5", use_container_width=True):
                st.session_state.carrito_5 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 50)
                st.rerun()
        
    with col6:
        st.image("imagenes/tricraft 4,5.png", caption="discos tricraft de 4,5", width=180)
        precio_unitario = 1500 
        total_paquete = precio_unitario * 50
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        st.write("min. 50")
        
        sub_col16, sub_col17, sub_col18 = st.columns([1, 1, 1], gap="small")
        
        with sub_col16:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_prod6", use_container_width=True):
                if st.session_state.carrito_6 > 0:
                    st.session_state.carrito_6 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 50)
                    st.rerun()
                
        with sub_col17:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_6}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col18:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_prod6", use_container_width=True):
                st.session_state.carrito_6 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 50)
                st.rerun()
            
    st.write("")
    
    col7, col8, col9 = st.columns(3)

    with col7:
        st.image("imagenes/corte de 7.jpg", caption="Discos de corte de 7", width=180)
        precio_unitario = 2600 
        total_paquete = precio_unitario * 20
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        st.write("min. 20")

        sub_col19, sub_col20, sub_col21 = st.columns([1, 1, 1], gap="small")
        
        with sub_col19:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_prod7", use_container_width=True):
                if st.session_state.carrito_7 > 0:
                    st.session_state.carrito_7 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 20)
                    st.rerun()
                
        with sub_col20:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_7}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col21:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_prod7", use_container_width=True):
                st.session_state.carrito_7 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 20)
                st.rerun()
        
    with col8:
        st.image("imagenes/tricraft de 7.png", caption="Discos tricraft de 7", width=180)
        precio_unitario = 4000 
        total_paquete = precio_unitario * 20
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        st.write("min. 20")

        sub_col22, sub_col23, sub_col24 = st.columns([1, 1, 1], gap="small")
        
        with sub_col22:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_prod8", use_container_width=True):
                if st.session_state.carrito_8 > 0:
                    st.session_state.carrito_8 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 20)
                    st.rerun()
                
        with sub_col23:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_8}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col24:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_prod8", use_container_width=True):
                st.session_state.carrito_8 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 20)
                st.rerun()
        
    with col9:
        st.image("imagenes/tronzadora.png", caption="Discos de tronzadora", width=180)
        precio_unitario = 12000 
        total_paquete = precio_unitario 
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        
        sub_col25, sub_col26, sub_col27 = st.columns([1, 1, 1], gap="small")
        
        with sub_col25:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_promocional", use_container_width=True):
                if st.session_state.carrito_15 > 0:
                    if st.session_state.carrito_15 <= 9:
                        precio_restar = 12000
                    else: 
                        precio_restar = 10000 
                    
                    st.session_state.carrito_15 -= 1
                    st.session_state.total_pagar -= precio_restar
                    st.rerun()
                
        with sub_col26:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_15}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col27:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_promocional", use_container_width=True):
                
                st.session_state.carrito_15 += 1
                 
                if st.session_state.carrito_15 <=9:
                    precio_a_cobrar = 12000
                else:
                    precio_a_cobrar = 10000
                st.session_state.total_pagar += precio_a_cobrar
                st.rerun()
        
    st.write("")
    
if st.session_state.seccion == "Discos de pulir":
    # --- SECCIÓN DE PRODUCTOS (Uso de columnas) ---
    st.subheader("📦 Productos Disponibles")
# Creamos 3 columnas para mostrar los productos lado a lado
    col10, col11 = st.columns(2)
    
    with col10:
        st.image("imagenes/pulir 4,5.png", caption="discos de 4,5", width=180)
        precio_unitario = 3500 
        total_paquete = precio_unitario
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
    
        sub_col28, sub_col29, sub_col30 = st.columns([1, 1, 1], gap="small")

        with sub_col28:
            # Botón Menos
            if st.button("➖", key="btn_menos_col10", use_container_width=True):
                if st.session_state.carrito_9 > 0:
                    st.session_state.carrito_9 -= 1
                    st.session_state.total_pagar -= (precio_unitario * 5)  # Nota: Resta el precio unitario real
                st.rerun()

        with sub_col29:
            # Contador Central (El número 0)
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_9}</p>",
                unsafe_allow_html=True
            )

        with sub_col30:
            # Botón Más
            if st.button("➕", key="btn_mas_col10", use_container_width=True):
                st.session_state.carrito_9 += 1
                st.session_state.total_pagar += (precio_unitario * 5)
                st.rerun()
    
    with col11:
        st.image("imagenes/pulir 7.png", caption="discos de 7", width=180)
        precio_unitario = 5000 
        total_paquete = precio_unitario * 5
        st.write(f"**Precio:** ${precio_unitario:,} unidad")

        sub_col32, sub_col32, sub_col33 = st.columns([1, 1, 1], gap="small")
        
        with sub_col32:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_col11", use_container_width=True):
                if st.session_state.carrito_10 > 0:
                    st.session_state.carrito_10 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 5)
                    st.rerun()
                
        with sub_col32:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_10}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col33:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_col11", use_container_width=True):
                st.session_state.carrito_10 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 5)
                st.rerun()
        
    st.write("")
    
if st.session_state.seccion == "Discos flap":
    # --- SECCIÓN DE PRODUCTOS (Uso de columnas) ---
    st.subheader("📦 Productos Disponibles")
# Creamos 3 columnas para mostrar los productos lado a lado
    col12, col13 = st.columns(2)
    with col12:
        st.image("imagenes/flap 80.png", caption="discos de grano 80", width=180)
        precio_unitario = 2500 
        total_paquete = precio_unitario * 10
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        st.write("min. 10")
        
        sub_col34, sub_col35, sub_col36 = st.columns([1, 1, 1], gap="small")
        
        with sub_col34:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_col12", use_container_width=True):
                if st.session_state.carrito_11 > 0:
                    st.session_state.carrito_11 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 10)
                    st.rerun()
                
        with sub_col35:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_11}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col36:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_col12", use_container_width=True):
                st.session_state.carrito_11 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 10)
                st.rerun()
        
    with col13:
        st.image("imagenes/flap 60.png", caption="discos de grano 60", width=180)
        precio_unitario = 2500 
        total_paquete = precio_unitario * 10
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        st.write("min. 10")
        
        sub_col37, sub_col38, sub_col39 = st.columns([1, 1, 1], gap="small")
        
        with sub_col37:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_col13", use_container_width=True):
                if st.session_state.carrito_12 > 0:
                    st.session_state.carrito_12 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= (precio_unitario * 10)
                    st.rerun()
                
        with sub_col38:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_12}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col39:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_col13", use_container_width=True):
                st.session_state.carrito_12 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += (precio_unitario * 10)
                st.rerun()
        
if st.session_state.seccion == "Fluxe-cored":
    # --- SECCIÓN DE PRODUCTOS (Uso de columnas) ---
    st.subheader("📦 Productos Disponibles")
    
    # Creamos 3 columnas para mostrar los productos lado a lado
    col14, col15 = st.columns(2)
    with col14:
        st.image("imagenes/flux 1.jpg", caption="Fluxe-cored de 1kg", width=180)
        precio_unitario = 30000 
        total_paquete = precio_unitario 
        st.write(f"**Precio:** ${precio_unitario:,} unidad")
        
        sub_col40, sub_col41, sub_col42 = st.columns([1, 1, 1], gap="small")
        
        with sub_col40:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_col14", use_container_width=True):
                if st.session_state.carrito_13 > 0:
                    st.session_state.carrito_13 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= precio_unitario
                    st.rerun()
                
        with sub_col41:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_13}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col42:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_col14", use_container_width=True):
                st.session_state.carrito_13 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += precio_unitario
                st.rerun()
        
    with col15:
        st.image("imagenes/flux 5.jpg", caption="Fluxe-cored de 5kg", width=180)
        precio_unitario = 110000 
        total_paquete = precio_unitario 
        st.write(f"**Precio:** ${precio_unitario:,} unidad")

        sub_col43, sub_col44, sub_col45 = st.columns([1, 1, 1], gap="small")
        
        with sub_col43:
        # Botón Menos con KEY ÚNICA
            if st.button("➖", key="btn_menos_col15", use_container_width=True):
                if st.session_state.carrito_14 > 0:
                    st.session_state.carrito_14 -= 1
                    # Restamos el paquete completo de 50 unidades al total
                    st.session_state.total_pagar -= precio_unitario
                    st.rerun()
                
        with sub_col44:
        # Mostramos la cantidad actual en medio de los botones
            st.markdown(
                f"<p style='text-align: center; font-size: 16px; font-weight: bold; margin-top: 5px;'>"
                f"{st.session_state.carrito_14}</p>", 
                unsafe_allow_html=True
        )
        
        with sub_col45:
            # Botón Más con KEY ÚNICA
            if st.button("➕", key="btn_mas_col15", use_container_width=True):
                st.session_state.carrito_14 += 1
                # Sumamos el paquete completo de 50 unidades al total
                st.session_state.total_pagar += precio_unitario
                st.rerun()
        
    st.markdown("---")
    
# 1. Definimos las variables en el session_state si no existen para que no se borren al recargar

