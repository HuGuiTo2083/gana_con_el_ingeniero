# 🏗️ Gana con el Ingeniero

Sistema web moderno y elegante para gestionar rifas en línea, diseñado con los colores distintivos amarillo y dorado. Optimizado especialmente para dispositivos móviles.

## ✨ Características

- 📱 **Mobile-First Design** - Diseñado primero para celulares, el dispositivo principal de acceso
- 💛 **Diseño Amarillo/Dorado** - Colores vibrantes que destacan la marca "Gana con el Ingeniero"
- 🏗️ **Temática de Ingeniero** - Iconos y elementos visuales relacionados con construcción e ingeniería
- 🎭 **Animaciones Fluidas** - Transiciones y animaciones que mejoran la experiencia de usuario
- 📝 **Formulario de Registro** - Sistema completo para registro de boletos con validación en tiempo real
- 🔐 **Panel de Administración** - Dashboard completo con estadísticas y gestión de ventas
- 🎫 **Tickera Interactiva** - Visualización de todos los 10,000 boletos con estados (disponible/vendido/pendiente)
- ⚡ **Sin Base de Datos** - Versión estática para visualizar el diseño (fácil de conectar a BD después)

## 🎨 Paleta de Colores

- **Principal:** Gradiente amarillo-dorado (#fbbf24 → #f59e0b)
- **Secundario:** Amarillo claro (#fcd34d)
- **Acento:** Amarillo brillante (#facc15)
- **Éxito:** Verde (#10b981)
- **Advertencia:** Naranja (#f59e0b)
- **Peligro:** Rojo (#ef4444)
- **Fondo:** Gris claro (#f8fafc)

## 🚀 Instalación Rápida

1. **Instala las dependencias:**
```bash
pip install -r requirements.txt
```

2. **Ejecuta la aplicación:**
```bash
python app.py
```

3. **Abre tu navegador:**
```
http://localhost:5000
```

## 📁 Estructura del Proyecto

```
VNZ/
├── app.py                     # Aplicación Flask simplificada
├── requirements.txt           # Dependencias
├── README.md                 # Este archivo
├── templates/                # Plantillas HTML
│   ├── base.html            # Template base
│   ├── index.html           # Página principal (landing + formulario)
│   ├── login.html           # Página de login para admin
│   └── admin.html           # Panel de administración
└── static/                   # Archivos estáticos
    ├── css/
    │   └── style.css        # CSS completo (1600+ líneas)
    └── js/
        ├── main.js          # JavaScript general
        ├── registro.js      # Lógica del formulario
        └── admin.js         # Lógica del panel admin
```

## 🎯 Las 3 Páginas Principales

### 1. **Página Principal** (`/`)
- Hero section con casco de ingeniero y gradiente amarillo
- **Título:** "Gana con el Ingeniero"
- **Subtítulo:** "¡Construye tu suerte y gana increíbles premios!"
- Cards informativos (fecha, precio, boletos totales)
- Barra de progreso animada mostrando ventas
- Formulario completo de registro con campos:
  - Nombre completo
  - Teléfono (10 dígitos)
  - Email (opcional)
  - Número de boleto (0-9999)
  - Banco
  - Número de referencia bancaria
  - Monto pagado
  - Comentarios (opcional)
- Información bancaria para transferencias

### 2. **Login** (`/login`)
- Diseño minimalista con fondo amarillo-dorado
- Logo con casco de ingeniero
- Animaciones de fondo con formas flotantes
- Validación de credenciales
- **Credenciales de prueba:**
  - Usuario: `admin`
  - Contraseña: `admin123`

### 3. **Panel Admin** (`/admin`)
- **Sidebar** con logo de casco de ingeniero (responsivo en móvil)
- **Dashboard** con 4 tarjetas de estadísticas:
  - Boletos vendidos (6,750)
  - Ingresos totales ($337,500)
  - Ventas pendientes (8)
  - Boletos disponibles (3,250)
- **Ventas Pendientes:** Lista de 8 ventas por verificar con opciones para aprobar/rechazar
- **Tickera:** Grid completo de 10,000 boletos con:
  - Visualización por páginas (1000 boletos por página)
  - Búsqueda de boleto específico
  - Filtros (todos/vendidos/disponibles/pendientes)
  - Modal con detalles al hacer clic en un boleto
  - Scroll infinito para mejor rendimiento
- Logout

## 🏗️ Elementos de Ingeniero

- **Iconos temáticos:**
  - Casco de construcción (fas fa-hard-hat) como logo principal
  - Herramientas y elementos de construcción
  - Clipboard para ventas pendientes
  - Caja de herramientas para boletos disponibles

- **Frases relacionadas:**
  - "Construye tu suerte"
  - "Construye tu camino al premio"
  - "Admin Ingeniero"

## 🎨 Diseño y Características Técnicas

### Animaciones Implementadas
- `fadeIn` - Aparición suave
- `slideUp` - Deslizamiento desde abajo
- `slideDown` - Deslizamiento desde arriba
- `shake` - Sacudida (para errores)
- `shimmer` - Brillo animado (amarillo)
- `float` - Flotación suave
- `pulse` - Pulsación

### Responsive Design
- **Desktop:** > 1024px - Vista completa con sidebar fija
- **Tablet:** 768px - 1024px - Sidebar colapsable
- **Móvil:** < 768px - Diseño adaptado para celular
- **Móvil pequeño:** < 480px - Optimización adicional

## 🔧 Funcionalidades Implementadas

### Página Principal
- ✅ Validación de formulario en tiempo real
- ✅ Formateo automático de campos (teléfono, número de boleto, monto)
- ✅ Modal de confirmación con colores amarillos
- ✅ Toast notifications
- ✅ Animaciones de scroll
- ✅ Smooth scroll
- ✅ Información bancaria: "Gana con el Ingeniero"

### Panel Admin
- ✅ Sidebar colapsable en móvil con logo de casco
- ✅ Estadísticas en tiempo real (simuladas)
- ✅ Sistema de aprobación/rechazo de ventas
- ✅ Tickera con 10,000 boletos
- ✅ Búsqueda de boleto específico
- ✅ Filtros por estado
- ✅ Modal con detalles de boleto
- ✅ Paginación de tickera
- ✅ Scroll infinito
- ✅ Estados de boletos: disponible (verde), vendido (gris), pendiente (amarillo)

## 💡 Cómo Usar

### Para Compradores (Página Principal)
1. Visita la página principal "Gana con el Ingeniero"
2. Revisa la información de la rifa
3. Realiza tu transferencia bancaria a los datos mostrados
4. Completa el formulario con tus datos y referencia bancaria
5. Espera la confirmación

### Para Administradores
1. Ve a `/login`
2. Ingresa las credenciales (admin/admin123)
3. Accede al panel de control "Admin Ingeniero"
4. Revisa ventas pendientes y aprueba/rechaza
5. Visualiza la tickera completa
6. Busca boletos específicos
7. Filtra por estado

## 🔐 Seguridad

**Nota:** Esta es una versión demo con datos hardcodeados. Para producción:
- Implementa autenticación real (JWT, sessions seguras)
- Conecta a una base de datos
- Usa HTTPS
- Implementa CSRF protection
- Valida datos en el backend
- Hashea contraseñas
- Implementa rate limiting

## 🚀 Próximos Pasos para Producción

1. **Dominio:**
   - Contratar dominio "ganaconelIngeniero.com" o similar
   - Configurar DNS y SSL

2. **Base de Datos:**
   - Conectar PostgreSQL o MySQL
   - Crear modelos de Rifa, Boleto, Usuario, Transacción
   - Implementar migrations

3. **Backend:**
   - Endpoints API REST completos
   - Autenticación JWT
   - Validación de datos
   - Manejo de errores
   - Logging

4. **Notificaciones:**
   - Email/SMS al confirmar boleto
   - WhatsApp notifications
   - Recordatorios de sorteo

5. **Pagos:**
   - Integración con Stripe/PayPal
   - Webhooks de confirmación
   - Generación de comprobantes

## 📱 Optimización Móvil

El diseño está optimizado para móviles con:
- Touch-friendly (botones grandes, espaciado adecuado)
- Viewport optimizado
- Fonts legibles (clamp para tamaños responsivos)
- Sin hover states problemáticos en móvil
- Formularios adaptados al teclado móvil
- Prevención de zoom accidental en inputs
- Sidebar que se convierte en menú hamburguesa
- Colores vibrantes que destacan en pantallas pequeñas

## 🎨 Personalización

### Cambiar Colores
Edita las variables CSS en `static/css/style.css`:
```css
:root {
    --primary: linear-gradient(135deg, #fbbf24 0%, #f59e0b 100%);
    --primary-solid: #fbbf24;
    --primary-dark: #f59e0b;
    /* ... más variables ... */
}
```

### Cambiar Información de la Rifa
Edita `templates/index.html` para cambiar:
- Nombre del premio
- Fecha del sorteo
- Precio del boleto
- Total de boletos
- Datos bancarios

### Cambiar Estadísticas del Admin
Edita `templates/admin.html` para cambiar las cifras mostradas.

## 🛠️ Tecnologías Utilizadas

- **Backend:** Flask 3.0.0
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Iconos:** Font Awesome 6.4.0
- **Fuentes:** Inter (Google Fonts)
- **Efectos:** CSS Animations, Gradients, Backdrop Filters
- **Colores:** Amarillo/Dorado como protagonista

## 📝 Datos de Prueba

### Login Admin
- Usuario: `admin`
- Contraseña: `admin123`

### Datos Bancarios (Demo)
- Banco: BBVA
- Cuenta: 0123 4567 8901 2345
- CLABE: 012 180 0123 4567 8901 23
- Titular: **Gana con el Ingeniero**

### Estadísticas Simuladas
- Total de boletos: 10,000
- Vendidos: 6,750 (67.5%)
- Disponibles: 3,250 (32.5%)
- Pendientes: 8
- Ingresos: $337,500 MXN

## 🐛 Soporte y Troubleshooting

**Puerto en uso:**
```bash
# Cambia el puerto en app.py línea 51
app.run(debug=True, host='0.0.0.0', port=5001)  # Cambia 5000 por otro puerto
```

**Problemas con animaciones:**
- Verifica que tengas conexión a internet (Font Awesome CDN)
- Limpia la caché del navegador

**El admin no carga:**
- Asegúrate de estar logueado
- Verifica la consola del navegador para errores de JavaScript

## 🌟 Marca "Gana con el Ingeniero"

Este sistema está diseñado específicamente para la marca **"Gana con el Ingeniero"** con:
- Colores amarillo y dorado distintivos
- Iconografía relacionada con ingeniería y construcción
- Mensajes motivacionales: "Construye tu suerte"
- Logo con casco de ingeniero
- Diseño profesional pero accesible

## 📄 Licencia

Este proyecto es de código abierto. Libre para uso personal y comercial.

---

**¡Construye tu suerte con el Ingeniero! 🏗️💛**

_Diseñado especialmente para "Gana con el Ingeniero"_
_Desarrollado con ❤️ en colores amarillo y dorado_
