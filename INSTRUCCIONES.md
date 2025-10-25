# 🎯 Instrucciones para usar la aplicación

## 🚀 Iniciar el servidor

### Opción 1: Script automático (Recomendado)
```bash
python start_server.py
```

### Opción 2: Comando directo
```bash
python app.py
```

## 📊 Acceder al panel de administración

1. **Página principal:** http://127.0.0.1:5000
2. **Panel admin:** http://127.0.0.1:5000/admin
3. **Login admin:** Usuario: `admin`, Contraseña: `admin123`

## 🔧 Solución de problemas

### Error: "Servidor no disponible"
- **Causa:** Flask no está corriendo
- **Solución:** Ejecuta `python start_server.py` o `python app.py`

### Error: "Error de conexión a base de datos"
- **Causa:** Variable BD_STRING no configurada
- **Solución:** Configura tu archivo `.env` con:
  ```
  BD_STRING=postgresql://usuario:contraseña@host:puerto/nombre_bd
  ```

### Error: "Failed to fetch"
- **Causa:** Servidor Flask no está corriendo
- **Solución:** Inicia el servidor con `python start_server.py`

## 📱 Funcionalidades del admin

### Dashboard
- ✅ Estadísticas en tiempo real
- ✅ Boletos disponibles calculados automáticamente
- ✅ Montos totales y pendientes

### Compras pendientes
- ✅ Lista de compras por aprobar
- ✅ Botones para aprobar/rechazar
- ✅ Modal con detalles completos

### Tickera
- ✅ Grid de 10,000 boletos
- ✅ Boletos vendidos resaltados
- ✅ Click para ver detalles de compra

## 🎯 Flujo de trabajo

1. **Usuario compra** → Se registra como "pendiente"
2. **Admin ve compra** → Aparece en "Ventas Pendientes"
3. **Admin aprueba** → Boletos se marcan como "vendidos"
4. **Admin rechaza** → Se puede agregar comentario

## 🔄 Botón recargar

- **Ubicación:** Header del admin, a la izquierda del icono de usuario
- **Función:** Actualiza todos los datos del dashboard
- **Animación:** El icono rota al hacer hover

¡Listo para usar! 🎉
