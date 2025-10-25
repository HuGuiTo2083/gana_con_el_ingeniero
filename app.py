from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import os
import smtplib
import random
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from database import db_manager
import logging

# Cargar variables de entorno
try:
    load_dotenv()
except:
    pass

app = Flask(__name__)
app.config['SECRET_KEY'] = 'tu-clave-secreta-temporal'

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuración de Gmail
GMAIL_EMAIL = 'hug.huhm@gmail.com'
GMAIL_APP_PASSWORD = 'oxez ajke ptro uqfa'

print(f"Email configurado: {GMAIL_EMAIL}")
print(f"App password configurado: {'*' * len(GMAIL_APP_PASSWORD)}")

# Ruta principal - Landing page con formulario de registro
@app.route('/')
def index():
    return render_template('index.html')

# Ruta de login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        # Credenciales hardcodeadas para demo
        if username == 'admin' and password == 'admin123':
            session['logged_in'] = True
            return redirect(url_for('admin'))
        else:
            return render_template('login.html', error='Credenciales incorrectas')
    return render_template('login.html')

# Ruta del panel admin
@app.route('/admin')
def admin():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('admin.html')

# Ruta de test
@app.route('/test-admin')
def test_admin():
    return render_template('test_admin.html')

# Logout
@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

def asignar_numeros_boletos(cantidad_boletos, rifa_id):
    """Asigna números aleatorios de boletos únicos desde la base de datos"""
    try:
        numeros_asignados = db_manager.generar_numeros_boletos_unicos(rifa_id, cantidad_boletos)
        logger.info(f"Números asignados: {numeros_asignados}")
        return numeros_asignados
    except Exception as e:
        logger.error(f"Error asignando números de boletos: {e}")
        raise

def enviar_correo_confirmacion(datos_usuario, numeros_boletos, compra_id):
    """Envía correo de confirmación con números de boletos asignados"""
    try:
        logger.info(f"Preparando correo para: {datos_usuario['email']}")

        # Crear mensaje
        msg = MIMEMultipart()
        msg['From'] = GMAIL_EMAIL
        msg['To'] = datos_usuario['email']
        msg['Subject'] = "🎫 Confirmación de Compra - Gana con el Ingeniero"

        # Calcular cantidad de boletos
        cantidad_boletos = len(numeros_boletos)
        monto_total = cantidad_boletos * 300
        
        # Crear contenido del email
        numeros_formateados = [f"#{str(num).zfill(4)}" for num in numeros_boletos]
        numeros_texto = ", ".join(numeros_formateados)
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                .header {{ background: linear-gradient(135deg, #fbbf24, #f59e0b); color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0; }}
                .content {{ background: #f8fafc; padding: 30px; border-radius: 0 0 10px 10px; }}
                .boleto-number {{ background: #fbbf24; color: white; padding: 10px 20px; border-radius: 5px; font-weight: bold; font-size: 18px; display: inline-block; margin: 5px; }}
                .info-box {{ background: white; padding: 20px; border-radius: 8px; margin: 20px 0; border-left: 4px solid #fbbf24; }}
                .footer {{ text-align: center; margin-top: 30px; color: #666; font-size: 14px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🏗️ Gana con el Ingeniero</h1>
                    <h2>¡Compra Confirmada!</h2>
                </div>
                
                <div class="content">
                    <h3>Hola {datos_usuario['nombre']},</h3>
                    
                    <p>¡Excelente! Tu compra ha sido procesada exitosamente. Aquí están los detalles:</p>
                    
                    <div class="info-box">
                        <h4>📋 Detalles de tu Compra:</h4>
                        <p><strong>Nombre:</strong> {datos_usuario['nombre']}</p>
                        <p><strong>Teléfono:</strong> {datos_usuario['telefono']}</p>
                        <p><strong>Email:</strong> {datos_usuario['email']}</p>
                        <p><strong>Cantidad de Boletos:</strong> {cantidad_boletos}</p>
                        <p><strong>Monto Total:</strong> {monto_total} BS</p>
                        <p><strong>Referencia Bancaria:</strong> {datos_usuario['referencia']}</p>
                    </div>
                    
                    <div class="info-box">
                        <h4>🎫 Tus Números de Boletos Asignados:</h4>
                        <div style="text-align: center; margin: 20px 0;">
                            {''.join([f'<span class="boleto-number">{num}</span>' for num in numeros_formateados])}
                        </div>
                        
                    </div>
                    
                  
                    
                    <p><strong>¡Buena suerte!</strong> Te contactaremos si resultas ganador.</p>
                    
                    <p>Si tienes alguna pregunta, no dudes en contactarnos.</p>
                </div>
                
                <div class="footer">
                    <p>🏗️ Gana con el Ingeniero</p>
                    <p>¡Construye tu suerte y gana increíbles premios!</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        # Adjuntar contenido HTML
        msg.attach(MIMEText(html_content, 'html'))
        
        # Configurar servidor SMTP
        logger.info("Conectando a Gmail SMTP...")
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        logger.info("Iniciando sesión...")
        server.login(GMAIL_EMAIL, GMAIL_APP_PASSWORD)

        # Enviar correo
        logger.info("Enviando correo...")
        text = msg.as_string()
        server.sendmail(GMAIL_EMAIL, datos_usuario['email'], text)
        server.quit()

        logger.info("Correo enviado exitosamente!")
        return True

    except Exception as e:
        logger.error(f"Error enviando correo: {e}")
        return False

# API para registro de boleto con base de datos
@app.route('/api/registrar', methods=['POST'])
def registrar():
    try:
        data = request.get_json()
        logger.info(f"Datos recibidos: {data}")

        # Obtener cantidad de boletos directamente del formulario
        cantidad_boletos = int(data.get('cantidad_boletos', 2))
        monto_total = cantidad_boletos * 300

        logger.info(f"Cantidad de boletos: {cantidad_boletos}")
        logger.info(f"Monto total: {monto_total}")

        # Validar cantidad mínima
        if cantidad_boletos < 2:
            logger.warning("Error: Cantidad mínima no cumplida")
            return jsonify({
                'success': False,
                'message': 'La cantidad mínima de boletos es 2.'
            }), 400

        # Obtener rifa activa
        rifa_activa = db_manager.obtener_rifa_activa()
        if not rifa_activa:
            logger.error("No hay rifa activa")
            return jsonify({
                'success': False,
                'message': 'No hay rifa activa en este momento.'
            }), 400

        rifa_id = rifa_activa['id']
        logger.info(f"Rifa activa: {rifa_activa['nombre']}")

        # Crear o obtener usuario
        try:
            usuario = db_manager.crear_usuario(
                nombre_completo=data.get('nombre', ''),
                email=data.get('email', ''),
                telefono=data.get('telefono', '')
            )
            usuario_id = usuario['id']
            logger.info(f"Usuario creado: {usuario_id}")
        except Exception as e:
            # Si el usuario ya existe, obtenerlo por email
            logger.info(f"Usuario ya existe, obteniendo por email: {e}")
            usuario_query = "SELECT id FROM usuarios WHERE email = %s"
            usuario = db_manager.execute_query(usuario_query, (data.get('email', ''),), fetch_one=True)
            if usuario:
                usuario_id = usuario['id']
            else:
                raise

        # Crear compra
        compra = db_manager.crear_compra(
            usuario_id=usuario_id,
            rifa_id=rifa_id,
            cantidad_boletos=cantidad_boletos,
            monto_total=monto_total,
            banco='Banesco',  # Puedes hacer esto dinámico
            referencia_bancaria=data.get('referencia', '')
        )
        compra_id = compra['id']
        logger.info(f"Compra creada: {compra_id}")

        # Asignar números aleatorios de boletos únicos
        numeros_boletos = asignar_numeros_boletos(cantidad_boletos, rifa_id)
        logger.info(f"Números asignados: {numeros_boletos}")

        # Crear boletos en la base de datos
        boletos_creados = db_manager.crear_boletos(
            rifa_id=rifa_id,
            compra_id=compra_id,
            usuario_id=usuario_id,
            numeros_boletos=numeros_boletos
        )
        logger.info(f"Boletos creados en BD: {len(boletos_creados)}")

        # Preparar datos del usuario para el correo
        datos_usuario = {
            'nombre': data.get('nombre', ''),
            'telefono': data.get('telefono', ''),
            'email': data.get('email', ''),
            'referencia': data.get('referencia', ''),
            'monto': monto_total,
            'cantidad_boletos': cantidad_boletos
        }

        # Enviar correo de confirmación
        try:
            logger.info("Intentando enviar correo...")
            correo_enviado = enviar_correo_confirmacion(datos_usuario, numeros_boletos, compra_id)
            logger.info(f"Correo enviado: {correo_enviado}")

            if correo_enviado:
                return jsonify({
                    'success': True,
                    'compra_id': str(compra_id),
                    'numeros_boletos': numeros_boletos,
                    'cantidad_boletos': cantidad_boletos,
                    'monto_total': monto_total,
                    'message': f'¡Compra exitosa! Se te han asignado {cantidad_boletos} boletos. Revisa tu correo para ver los números asignados.'
                })
            else:
                # Aún así devolver éxito pero con advertencia
                return jsonify({
                    'success': True,
                    'compra_id': str(compra_id),
                    'numeros_boletos': numeros_boletos,
                    'cantidad_boletos': cantidad_boletos,
                    'monto_total': monto_total,
                    'message': f'¡Compra exitosa! Se te han asignado {cantidad_boletos} boletos. Hubo un problema enviando el correo, pero tu compra está registrada.'
                })
        except Exception as e:
            logger.error(f"Error enviando correo: {e}")
            # Devolver éxito con los números aunque falle el correo
            return jsonify({
                'success': True,
                'compra_id': str(compra_id),
                'numeros_boletos': numeros_boletos,
                'cantidad_boletos': cantidad_boletos,
                'monto_total': monto_total,
                'message': f'¡Compra exitosa! Se te han asignado {cantidad_boletos} boletos. Los números son: {", ".join([f"#{str(num).zfill(4)}" for num in numeros_boletos])}'
            })
    except Exception as e:
        logger.error(f"Error general en el endpoint: {e}")
        return jsonify({
            'success': False,
            'message': f'Error del servidor: {str(e)}'
        }), 500

# API para obtener datos del admin
@app.route('/api/admin/dashboard', methods=['GET'])
def admin_dashboard():
    try:
        # Obtener rifa activa
        rifa_activa = db_manager.obtener_rifa_activa()
        if not rifa_activa:
            return jsonify({'error': 'No hay rifa activa'}), 404
        
        rifa_id = rifa_activa['id']
        
        # Obtener estadísticas generales
        stats_query = """
        SELECT 
            COUNT(*) as total_compras,
            SUM(CASE WHEN estado = 'pendiente' THEN 1 ELSE 0 END) as compras_pendientes,
            SUM(CASE WHEN estado = 'aprobada' THEN 1 ELSE 0 END) as compras_aprobadas,
            SUM(CASE WHEN estado = 'rechazada' THEN 1 ELSE 0 END) as compras_rechazadas,
            SUM(CASE WHEN estado = 'aprobada' THEN monto_total ELSE 0 END) as monto_total_aprobado,
            SUM(CASE WHEN estado = 'pendiente' THEN monto_total ELSE 0 END) as monto_pendiente,
            SUM(cantidad_boletos) as total_boletos_comprados
        FROM compras 
        WHERE rifa_id = %s
        """
        
        stats = db_manager.execute_query(stats_query, (rifa_id,), fetch_one=True)
        
        # Calcular boletos disponibles
        total_boletos_comprados = stats.get('total_boletos_comprados', 0) or 0
        boletos_disponibles = 10000 - total_boletos_comprados
        stats['boletos_disponibles'] = boletos_disponibles
        stats['total_boletos_comprados'] = total_boletos_comprados
        
        # Obtener compras pendientes
        compras_pendientes_query = """
        SELECT 
            c.*,
            u.nombre_completo,
            u.email,
            u.telefono
        FROM compras c
        JOIN usuarios u ON c.usuario_id = u.id
        WHERE c.rifa_id = %s AND c.estado = 'pendiente'
        ORDER BY c.created_at DESC
        """
        
        compras_pendientes = db_manager.execute_query(compras_pendientes_query, (rifa_id,), fetch=True)
        
        # Obtener boletos vendidos y pendientes para la tickera
        boletos_tickera_query = """
        SELECT 
            b.numero_boleto, 
            b.estado, 
            b.compra_id, 
            b.usuario_id,
            c.estado as compra_estado
        FROM boletos b
        INNER JOIN compras c ON b.compra_id = c.id
        WHERE b.rifa_id = %s 
        AND c.estado IN ('pendiente', 'aprobada')
        ORDER BY b.numero_boleto
        """
        
        boletos_tickera = db_manager.execute_query(boletos_tickera_query, (rifa_id,), fetch=True)
        
        return jsonify({
            'success': True,
            'rifa': rifa_activa,
            'stats': stats,
            'compras_pendientes': compras_pendientes,
            'boletos_tickera': boletos_tickera
        })
        
    except Exception as e:
        logger.error(f"Error obteniendo datos del dashboard: {e}")
        return jsonify({'error': str(e)}), 500

# API para obtener detalles de una compra
@app.route('/api/rifa/stats', methods=['GET'])
def get_rifa_stats():
    """Obtener estadísticas de la rifa para la página principal"""
    try:
        # Obtener rifa activa
        rifa_activa = db_manager.obtener_rifa_activa()
        if not rifa_activa:
            return jsonify({
                'success': False,
                'error': 'No hay rifa activa'
            }), 404

        rifa_id = rifa_activa['id']
        
        # Obtener estadísticas de boletos
        stats_query = """
        SELECT 
            COUNT(CASE WHEN c.estado = 'aprobada' THEN 1 END) as boletos_vendidos,
            COUNT(CASE WHEN c.estado = 'pendiente' THEN 1 END) as boletos_pendientes,
            COALESCE(SUM(CASE WHEN c.estado = 'aprobada' THEN c.cantidad_boletos ELSE 0 END), 0) as total_vendidos,
            COALESCE(SUM(CASE WHEN c.estado = 'pendiente' THEN c.cantidad_boletos ELSE 0 END), 0) as total_pendientes
        FROM compras c
        WHERE c.rifa_id = %s
        """
        
        stats = db_manager.execute_query(stats_query, (rifa_id,), fetch_one=True)
        
        total_vendidos = stats['total_vendidos'] or 0
        total_pendientes = stats['total_pendientes'] or 0
        total_ocupados = total_vendidos + total_pendientes
        total_disponibles = 10000 - total_ocupados
        porcentaje_vendido = (total_vendidos / 10000) * 100 if total_vendidos > 0 else 0
        
        return jsonify({
            'success': True,
            'stats': {
                'boletos_vendidos': total_vendidos,
                'boletos_pendientes': total_pendientes,
                'boletos_disponibles': total_disponibles,
                'porcentaje_vendido': round(porcentaje_vendido, 1),
                'total_boletos': 10000
            }
        })
        
    except Exception as e:
        logger.error(f"Error obteniendo estadísticas de rifa: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/admin/compra/<compra_id>', methods=['GET'])
def get_compra_details(compra_id):
    try:
        # Obtener detalles de la compra
        compra = db_manager.obtener_compra_completa(compra_id)
        if not compra:
            return jsonify({'error': 'Compra no encontrada'}), 404
        
        # Obtener boletos de la compra
        boletos = db_manager.obtener_boletos_por_compra(compra_id)
        
        return jsonify({
            'success': True,
            'compra': compra,
            'boletos': boletos
        })
        
    except Exception as e:
        logger.error(f"Error obteniendo detalles de compra: {e}")
        return jsonify({'error': str(e)}), 500

# API para aprobar/rechazar compras
@app.route('/api/admin/compra/<compra_id>/estado', methods=['POST'])
def update_compra_estado(compra_id):
    try:
        data = request.get_json()
        nuevo_estado = data.get('estado')  # 'aprobada' o 'rechazada'
        comentarios = data.get('comentarios', '')
        
        logger.info(f"Actualizando compra {compra_id} a estado: {nuevo_estado}")
        
        if nuevo_estado not in ['aprobada', 'rechazada']:
            return jsonify({'error': 'Estado inválido'}), 400
        
        # Actualizar estado de la compra
        update_query = """
        UPDATE compras 
        SET estado = %s, comentarios = %s, updated_at = NOW()
        WHERE id = %s
        RETURNING *
        """
        
        logger.info(f"Ejecutando query: {update_query}")
        logger.info(f"Parámetros: estado={nuevo_estado}, comentarios={comentarios}, compra_id={compra_id}")
        
        compra_actualizada = db_manager.execute_query(
            update_query, 
            (nuevo_estado, comentarios, compra_id), 
            fetch_one=True
        )
        
        if not compra_actualizada:
            logger.error(f"Compra no encontrada: {compra_id}")
            return jsonify({'error': 'Compra no encontrada'}), 404
        
        logger.info(f"Compra actualizada: {compra_actualizada}")
        
        # Si se aprueba, marcar boletos como vendidos
        if nuevo_estado == 'aprobada':
            boletos_query = """
            UPDATE boletos 
            SET estado = 'vendido'
            WHERE compra_id = %s
            """
            logger.info(f"Marcando boletos como vendidos para compra: {compra_id}")
            db_manager.execute_query(boletos_query, (compra_id,))
            logger.info("Boletos marcados como vendidos exitosamente")
        
        # Si se rechaza, eliminar boletos y compra
        elif nuevo_estado == 'rechazada':
            logger.info(f"Rechazando compra y eliminando boletos: {compra_id}")
            
            # Eliminar boletos asociados
            delete_boletos_query = """
            DELETE FROM boletos 
            WHERE compra_id = %s
            """
            db_manager.execute_query(delete_boletos_query, (compra_id,))
            logger.info("Boletos eliminados exitosamente")
            
            # Eliminar la compra
            delete_compra_query = """
            DELETE FROM compras 
            WHERE id = %s
            """
            db_manager.execute_query(delete_compra_query, (compra_id,))
            logger.info("Compra eliminada exitosamente")
            
            # Retornar respuesta especial para compra eliminada
            return jsonify({
                'success': True,
                'compra_eliminada': True,
                'message': 'Compra rechazada y eliminada exitosamente'
            })
        
        return jsonify({
            'success': True,
            'compra': compra_actualizada,
            'message': f'Compra {nuevo_estado} exitosamente'
        })
        
    except Exception as e:
        logger.error(f"Error actualizando estado de compra: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

