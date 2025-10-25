#!/usr/bin/env python3
"""
Script para inicializar la base de datos con datos de ejemplo
"""

import os
from dotenv import load_dotenv
from database import db_manager
import logging

# Cargar variables de entorno
load_dotenv()

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def init_database():
    """Inicializa la base de datos con datos de ejemplo"""
    try:
        logger.info("Inicializando base de datos...")
        
        # Crear rifa activa
        rifa_query = """
        INSERT INTO rifas (nombre, descripcion, total_boletos, precio_boleto, fecha_sorteo, estado)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT DO NOTHING
        RETURNING id
        """
        
        rifa_data = (
            'Gana con el Ingeniero - Diciembre 2024',
            'Rifa de fin de año con premios increíbles para la construcción',
            10000,
            300.00,
            '2024-12-31 20:00:00+00',
            'activa'
        )
        
        result = db_manager.execute_query(rifa_query, rifa_data, fetch_one=True)
        
        if result:
            logger.info(f"Rifa creada con ID: {result['id']}")
        else:
            logger.info("La rifa ya existe")
        
        # Verificar que la rifa esté activa
        rifa_activa = db_manager.obtener_rifa_activa()
        if rifa_activa:
            logger.info(f"Rifa activa: {rifa_activa['nombre']}")
            logger.info(f"Total de boletos: {rifa_activa['total_boletos']}")
            logger.info(f"Precio por boleto: {rifa_activa['precio_boleto']} BS")
            logger.info(f"Fecha del sorteo: {rifa_activa['fecha_sorteo']}")
        else:
            logger.error("No se pudo crear o encontrar la rifa activa")
            
        logger.info("Base de datos inicializada correctamente")
        
    except Exception as e:
        logger.error(f"Error inicializando base de datos: {e}")
        raise

if __name__ == "__main__":
    init_database()
