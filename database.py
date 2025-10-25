import os
import psycopg2
import psycopg2.extras
from psycopg2 import pool
from dotenv import load_dotenv
import logging

# Cargar variables de entorno
load_dotenv()

# Configuración de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseManager:
    def __init__(self):
        self.connection_pool = None
        self.init_connection_pool()
    
    def init_connection_pool(self):
        """Inicializa el pool de conexiones a la base de datos"""
        try:
            # Obtener string de conexión desde variable de entorno
            database_url = os.getenv('BD_STRING')
            
            if not database_url:
                raise ValueError("Variable de entorno BD_STRING no está definida")
            
            logger.info("Usando BD_STRING para conexión")
            self.connection_pool = psycopg2.pool.ThreadedConnectionPool(
                minconn=1,
                maxconn=10,
                dsn=database_url
            )
            logger.info("Pool de conexiones inicializado correctamente con BD_STRING")
            
        except Exception as e:
            logger.error(f"Error inicializando pool de conexiones: {e}")
            logger.error(f"BD_STRING: {'Definida' if os.getenv('BD_STRING') else 'No definida'}")
            raise
    
    def get_connection(self):
        """Obtiene una conexión del pool"""
        try:
            return self.connection_pool.getconn()
        except Exception as e:
            logger.error(f"Error obteniendo conexión: {e}")
            raise
    
    def return_connection(self, connection):
        """Devuelve una conexión al pool"""
        try:
            self.connection_pool.putconn(connection)
        except Exception as e:
            logger.error(f"Error devolviendo conexión: {e}")
    
    def execute_query(self, query, params=None, fetch=False, fetch_one=False):
        """Ejecuta una consulta SQL"""
        connection = None
        cursor = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
            
            cursor.execute(query, params)
            
            if fetch:
                result = cursor.fetchall()
            elif fetch_one:
                result = cursor.fetchone()
            else:
                result = None
            
            connection.commit()
            return result
            
        except Exception as e:
            if connection:
                connection.rollback()
            logger.error(f"Error ejecutando consulta: {e}")
            raise
        finally:
            if cursor:
                cursor.close()
            if connection:
                self.return_connection(connection)
    
    def crear_usuario(self, nombre_completo, email, telefono):
        """Crea un nuevo usuario en la base de datos"""
        query = """
        INSERT INTO usuarios (nombre_completo, email, telefono)
        VALUES (%s, %s, %s)
        RETURNING id, created_at
        """
        return self.execute_query(query, (nombre_completo, email, telefono), fetch_one=True)
    
    def obtener_rifa_activa(self):
        """Obtiene la rifa activa"""
        query = """
        SELECT * FROM rifas 
        WHERE estado = 'activa' 
        ORDER BY created_at DESC 
        LIMIT 1
        """
        return self.execute_query(query, fetch_one=True)
    
    def crear_compra(self, usuario_id, rifa_id, cantidad_boletos, monto_total, banco, referencia_bancaria):
        """Crea una nueva compra"""
        query = """
        INSERT INTO compras (usuario_id, rifa_id, cantidad_boletos, monto_total, banco, referencia_bancaria)
        VALUES (%s, %s, %s, %s, %s, %s)
        RETURNING id, created_at
        """
        return self.execute_query(query, (usuario_id, rifa_id, cantidad_boletos, monto_total, banco, referencia_bancaria), fetch_one=True)
    
    def obtener_boletos_ocupados(self, rifa_id):
        """Obtiene todos los números de boletos ya ocupados para una rifa"""
        query = """
        SELECT numero_boleto FROM boletos 
        WHERE rifa_id = %s AND estado IN ('reservado', 'vendido')
        """
        result = self.execute_query(query, (rifa_id,), fetch=True)
        return [row['numero_boleto'] for row in result] if result else []
    
    def generar_numeros_boletos_unicos(self, rifa_id, cantidad, total_boletos=10000):
        """Genera números de boletos únicos que no estén ocupados"""
        import random
        
        # Obtener boletos ya ocupados
        boletos_ocupados = set(self.obtener_boletos_ocupados(rifa_id))
        
        # Generar números disponibles
        numeros_disponibles = []
        for num in range(1, total_boletos + 1):
            if num not in boletos_ocupados:
                numeros_disponibles.append(num)
        
        # Verificar que hay suficientes boletos disponibles
        if len(numeros_disponibles) < cantidad:
            raise ValueError(f"No hay suficientes boletos disponibles. Disponibles: {len(numeros_disponibles)}, Solicitados: {cantidad}")
        
        # Seleccionar números aleatorios únicos
        numeros_seleccionados = random.sample(numeros_disponibles, cantidad)
        return sorted(numeros_seleccionados)
    
    def crear_boletos(self, rifa_id, compra_id, usuario_id, numeros_boletos):
        """Crea los boletos en la base de datos"""
        if not numeros_boletos:
            return []
        
        # Crear la consulta de inserción múltiple
        values = []
        params = []
        for numero in numeros_boletos:
            values.append("(%s, %s, %s, %s, %s)")
            params.extend([rifa_id, numero, compra_id, usuario_id, 'vendido'])
        
        query = f"""
        INSERT INTO boletos (rifa_id, numero_boleto, compra_id, usuario_id, estado)
        VALUES {', '.join(values)}
        RETURNING id, numero_boleto
        """
        
        return self.execute_query(query, params, fetch=True)
    
    def obtener_compra_completa(self, compra_id):
        """Obtiene los detalles completos de una compra"""
        query = """
        SELECT 
            c.*,
            u.nombre_completo,
            u.email,
            u.telefono,
            r.nombre as rifa_nombre,
            r.precio_boleto
        FROM compras c
        JOIN usuarios u ON c.usuario_id = u.id
        JOIN rifas r ON c.rifa_id = r.id
        WHERE c.id = %s
        """
        return self.execute_query(query, (compra_id,), fetch_one=True)
    
    def obtener_boletos_por_compra(self, compra_id):
        """Obtiene todos los boletos de una compra"""
        query = """
        SELECT numero_boleto, estado, created_at
        FROM boletos
        WHERE compra_id = %s
        ORDER BY numero_boleto
        """
        return self.execute_query(query, (compra_id,), fetch=True)

# Instancia global del manager de base de datos
db_manager = DatabaseManager()
