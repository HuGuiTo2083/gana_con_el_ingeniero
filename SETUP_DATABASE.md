# 🗄️ Configuración de Base de Datos - Gana con el Ingeniero

## 📋 Pasos para configurar la base de datos

### 1. **Configurar variable de entorno**

Agrega esta variable a tu archivo `.env`:

```env
# Configuración de Base de Datos PostgreSQL
BD_STRING=postgresql://usuario:contraseña@host:puerto/nombre_bd

# Ejemplo:
BD_STRING=postgresql://postgres:123456@localhost:5432/rifa_db
```

### 2. **Instalar dependencias**

```bash
pip install -r requirements.txt
```

### 3. **Crear la base de datos**

Conecta a PostgreSQL y crea la base de datos:

```sql
CREATE DATABASE rifa_db;
```

### 4. **Ejecutar las tablas**

Ejecuta el script SQL que proporcionaste para crear las tablas:

```sql
-- 1. Tabla de Usuarios
CREATE TABLE usuarios (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  nombre_completo TEXT NOT NULL,
  email TEXT NOT NULL UNIQUE,
  telefono TEXT NOT NULL,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 2. Tabla de Rifas
CREATE TABLE rifas (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  nombre TEXT NOT NULL,
  descripcion TEXT,
  total_boletos INTEGER DEFAULT 10000,
  precio_boleto DECIMAL(10,2) NOT NULL,
  fecha_sorteo TIMESTAMPTZ,
  estado TEXT DEFAULT 'activa' CHECK (estado IN ('activa', 'finalizada', 'cancelada')),
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 3. Tabla de Compras
CREATE TABLE compras (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id UUID REFERENCES usuarios(id) ON DELETE CASCADE,
  rifa_id UUID REFERENCES rifas(id) ON DELETE CASCADE,
  cantidad_boletos INTEGER NOT NULL,
  monto_total DECIMAL(10,2) NOT NULL,
  banco TEXT,
  referencia_bancaria TEXT,
  estado TEXT DEFAULT 'pendiente' CHECK (estado IN ('pendiente', 'aprobada', 'rechazada')),
  comentarios TEXT,
  created_at TIMESTAMPTZ DEFAULT NOW(),
  updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 4. Tabla de Boletos
CREATE TABLE boletos (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  rifa_id UUID REFERENCES rifas(id) ON DELETE CASCADE,
  numero_boleto INTEGER NOT NULL,
  compra_id UUID REFERENCES compras(id) ON DELETE SET NULL,
  usuario_id UUID REFERENCES usuarios(id) ON DELETE SET NULL,
  estado TEXT DEFAULT 'disponible' CHECK (estado IN ('disponible', 'reservado', 'vendido')),
  created_at TIMESTAMPTZ DEFAULT NOW(),
  UNIQUE(rifa_id, numero_boleto)
);
```

### 5. **Inicializar datos**

Ejecuta el script de inicialización:

```bash
python init_database.py
```

### 6. **Ejecutar la aplicación**

```bash
python app.py
```

## 🎯 **Funcionalidades implementadas:**

### ✅ **Registro completo en BD:**
- **Usuarios:** Se crean automáticamente con datos únicos
- **Compras:** Se registran con todos los detalles
- **Boletos:** Se crean con números únicos e irrepetibles
- **Rifas:** Sistema para manejar múltiples rifas

### ✅ **Números únicos garantizados:**
- Consulta la BD para obtener boletos ocupados
- Genera números aleatorios únicos
- Evita duplicados automáticamente
- Maneja hasta 10,000 boletos por rifa

### ✅ **Sistema robusto:**
- Pool de conexiones para mejor rendimiento
- Logging completo para debugging
- Manejo de errores y transacciones
- Rollback automático en caso de error

### ✅ **Email con ID de compra:**
- Incluye ID único de compra en el correo
- Datos completos del usuario
- Números de boletos asignados
- Confirmación de registro en BD

## 🔧 **Archivos creados/modificados:**

1. **`database.py`** - Manager de base de datos
2. **`app.py`** - Endpoint actualizado con BD
3. **`init_database.py`** - Script de inicialización
4. **`requirements.txt`** - Dependencias actualizadas
5. **`.env`** - Variables de entorno (agregar manualmente)

## 🚀 **Para probar:**

1. Configura las variables de entorno
2. Ejecuta `python init_database.py`
3. Ejecuta `python app.py`
4. Haz una compra desde la web
5. Verifica en la BD que se registraron los datos
6. Revisa el correo con los números únicos

¡Listo! Tu sistema de rifas ahora está completamente integrado con PostgreSQL! 🎉
