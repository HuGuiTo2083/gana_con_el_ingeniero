// ==========================================
// PROGRESS-BAR.JS - Barra de progreso dinámica
// ==========================================

document.addEventListener('DOMContentLoaded', function() {
    loadRifaStats();
    
    // Recargar estadísticas cada 30 segundos
    setInterval(loadRifaStats, 30000);
});

async function loadRifaStats() {
    try {
        console.log('📊 Cargando estadísticas de la rifa...');
        
        const response = await fetch('/api/rifa/stats');
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        
        const data = await response.json();
        
        if (data.success) {
            updateProgressBar(data.stats);
            console.log('✅ Estadísticas actualizadas:', data.stats);
        } else {
            console.error('❌ Error en respuesta:', data.error);
            showError('Error cargando estadísticas de la rifa');
        }
    } catch (error) {
        console.error('❌ Error cargando estadísticas:', error);
        // No mostrar error al usuario para no interrumpir la experiencia
    }
}

function updateProgressBar(stats) {
    const {
        boletos_vendidos,
        boletos_pendientes,
        boletos_disponibles,
        porcentaje_vendido,
        total_boletos
    } = stats;
    
    // Actualizar porcentaje
    const percentageElement = document.getElementById('progress-percentage');
    if (percentageElement) {
        percentageElement.textContent = `${porcentaje_vendido}%`;
    }
    
    // Actualizar barra de progreso
    const progressBarFill = document.getElementById('progress-bar-fill');
    if (progressBarFill) {
        progressBarFill.style.width = `${porcentaje_vendido}%`;
        
        // Cambiar color según el porcentaje
        if (porcentaje_vendido >= 75) {
            progressBarFill.style.background = 'linear-gradient(90deg, #ef4444, #dc2626)'; // Rojo
        } else if (porcentaje_vendido >= 50) {
            progressBarFill.style.background = 'linear-gradient(90deg, #f59e0b, #d97706)'; // Naranja
        } else if (porcentaje_vendido >= 25) {
            progressBarFill.style.background = 'linear-gradient(90deg, #eab308, #ca8a04)'; // Amarillo
        } else {
            progressBarFill.style.background = 'linear-gradient(90deg, #10b981, #059669)'; // Verde
        }
    }
    
    // Actualizar contadores
    const vendidosElement = document.getElementById('boletos-vendidos-count');
    if (vendidosElement) {
        vendidosElement.textContent = formatNumber(boletos_vendidos);
    }
    
    const disponiblesElement = document.getElementById('boletos-disponibles-count');
    if (disponiblesElement) {
        disponiblesElement.textContent = formatNumber(boletos_disponibles);
    }
    
    // Actualizar título de la sección con información adicional
    const progressHeader = document.querySelector('.progress-header h3');
    if (progressHeader && boletos_pendientes > 0) {
        progressHeader.innerHTML = `Progreso de la Rifa <small style="font-size: 0.7em; opacity: 0.8;">(${formatNumber(boletos_pendientes)} pendientes)</small>`;
    } else if (progressHeader) {
        progressHeader.textContent = 'Progreso de la Rifa';
    }
}

function formatNumber(number) {
    return new Intl.NumberFormat('en-US').format(number);
}

function showError(message) {
    // Función para mostrar errores (si existe showToast)
    if (typeof showToast === 'function') {
        showToast(message);
    } else {
        console.error('Error:', message);
    }
}
