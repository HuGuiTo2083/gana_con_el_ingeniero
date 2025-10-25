// Admin Panel con datos dinámicos
class AdminPanel {
    constructor() {
        this.dashboardData = null;
        this.init();
    }

    async init() {
        await this.loadDashboardData();
        this.setupEventListeners();
    }

    async loadDashboardData() {
        try {
            // Mostrar indicador de carga
            this.showLoading();
            
            const response = await fetch('/api/admin/dashboard');
            
            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }
            
            const data = await response.json();
            
            if (data.success) {
                this.dashboardData = data;
                this.updateDashboard(data);
                this.updateTickera(data.boletos_tickera);
                this.hideLoading();
            } else {
                console.error('Error cargando datos:', data.error);
                this.showError('Error cargando datos del dashboard: ' + (data.error || 'Error desconocido'));
                this.hideLoading();
            }
        } catch (error) {
            console.error('Error:', error);
            this.hideLoading();
            
            if (error.name === 'TypeError' && error.message.includes('Failed to fetch')) {
                this.showError('Servidor no disponible. Asegúrate de que Flask esté corriendo en el puerto 5000.');
            } else {
                this.showError('Error de conexión: ' + error.message);
            }
        }
    }

    updateDashboard(data) {
        // Actualizar estadísticas
        this.updateStats(data.stats);
        
        // Actualizar compras pendientes
        this.updateComprasPendientes(data.compras_pendientes);
    }

    updateStats(stats) {
        // Actualizar contadores (verificar que los elementos existan)
        const totalComprasEl = document.getElementById('total-compras');
        const comprasPendientesEl = document.getElementById('compras-pendientes');
        const comprasAprobadasEl = document.getElementById('compras-aprobadas');
        const comprasRechazadasEl = document.getElementById('compras-rechazadas');
        const montoTotalEl = document.getElementById('monto-total');
        const montoPendienteEl = document.getElementById('monto-pendiente');
        
        if (totalComprasEl) totalComprasEl.textContent = stats.total_compras || 0;
        if (comprasPendientesEl) comprasPendientesEl.textContent = stats.compras_pendientes || 0;
        if (comprasAprobadasEl) comprasAprobadasEl.textContent = stats.compras_aprobadas || 0;
        if (comprasRechazadasEl) comprasRechazadasEl.textContent = stats.compras_rechazadas || 0;
        
        // Actualizar montos
        const montoAprobado = stats.monto_total_aprobado || 0;
        const montoPendiente = stats.monto_pendiente || 0;
        
        if (montoTotalEl) montoTotalEl.textContent = this.formatCurrency(montoAprobado);
        if (montoPendienteEl) montoPendienteEl.textContent = this.formatCurrency(montoPendiente);
        
        // Actualizar badge del sidebar
        const badgeEl = document.getElementById('compras-pendientes-badge');
        if (badgeEl) badgeEl.textContent = stats.compras_pendientes || 0;
        
        // Actualizar boletos disponibles
        const boletosDisponiblesEl = document.getElementById('boletos-disponibles');
        const porcentajeDisponibleEl = document.getElementById('porcentaje-disponible');
        
        if (boletosDisponiblesEl) {
            const disponibles = stats.boletos_disponibles || 10000;
            boletosDisponiblesEl.textContent = this.formatNumber(disponibles);
        }
        
        if (porcentajeDisponibleEl) {
            const disponibles = stats.boletos_disponibles || 10000;
            const porcentaje = ((disponibles / 10000) * 100).toFixed(1);
            porcentajeDisponibleEl.textContent = `${porcentaje}%`;
            
            // Cambiar color según el porcentaje
            if (porcentaje >= 50) {
                porcentajeDisponibleEl.style.color = 'var(--success)';
            } else if (porcentaje >= 25) {
                porcentajeDisponibleEl.style.color = 'var(--warning)';
            } else {
                porcentajeDisponibleEl.style.color = 'var(--danger)';
            }
            
            // Debug: mostrar cálculo en consola
            console.log(`📊 Cálculo de porcentaje:`);
            console.log(`   Boletos disponibles: ${disponibles}`);
            console.log(`   Total de boletos: 10,000`);
            console.log(`   Porcentaje: (${disponibles} / 10,000) * 100 = ${porcentaje}%`);
        }
    }

    updateComprasPendientes(compras) {
        const container = document.getElementById('compras-pendientes-list');
        if (!container) return;

        if (compras.length === 0) {
            container.innerHTML = `
                <div class="no-data">
                    <i class="fas fa-check-circle"></i>
                    <p>No hay compras pendientes</p>
                </div>
            `;
            return;
        }

        container.innerHTML = compras.map(compra => {
            // Generar iniciales del nombre
            const iniciales = this.getInitials(compra.nombre_completo);
            
            // Calcular tiempo transcurrido
            const tiempoTranscurrido = this.getTimeAgo(compra.created_at);
            
            return `
                <div class="venta-item" data-compra-id="${compra.id}">
                    <div class="venta-avatar">${iniciales}</div>
                    <div class="venta-info">
                        <h4>${compra.nombre_completo}</h4>
                        <p><i class="fas fa-ticket-alt"></i> ${compra.cantidad_boletos} boletos</p>
                        <span class="venta-time"><i class="fas fa-clock"></i> ${tiempoTranscurrido}</span>
                    </div>
                    <div class="venta-details">
                        <p class="venta-ref">Ref: ${compra.referencia_bancaria || 'N/A'}</p>
                        <p class="venta-amount">${this.formatCurrency(compra.monto_total)}</p>
                        <span class="venta-bank">${compra.banco || 'Banesco'}</span>
                    </div>
                    <div class="venta-actions">
                        <button class="btn-approve" onclick="adminPanel.approveCompra('${compra.id}')">
                            <i class="fas fa-check"></i> Aprobar
                        </button>
                        <button class="btn-reject" onclick="adminPanel.rejectCompra('${compra.id}')">
                            <i class="fas fa-times"></i> Rechazar
                        </button>
                        <button class="btn-details" onclick="adminPanel.showCompraDetails('${compra.id}')">
                            <i class="fas fa-eye"></i> Ver Detalles
                        </button>
                    </div>
                </div>
            `;
        }).join('');
    }

    updateTickera(boletosTickera) {
        const tickeraGrid = document.getElementById('tickera-grid');
        if (!tickeraGrid) return;

        // Crear mapas para búsqueda rápida
        const boletosVendidosMap = new Map();
        const boletosPendientesMap = new Map();
        
        boletosTickera.forEach(boleto => {
            if (boleto.compra_estado === 'aprobada') {
                boletosVendidosMap.set(boleto.numero_boleto, boleto);
            } else if (boleto.compra_estado === 'pendiente') {
                boletosPendientesMap.set(boleto.numero_boleto, boleto);
            }
        });
        
        // Limpiar el grid
        tickeraGrid.innerHTML = '';
        
        // Generar grid de 10,000 boletos (del 1 al 10,000)
        for (let i = 1; i <= 10000; i++) {
            const boletoVendido = boletosVendidosMap.get(i);
            const boletoPendiente = boletosPendientesMap.get(i);
            
            // Determinar la clase CSS según el estado
            let boletoClass = 'disponible';
            let boletoData = null;
            
            if (boletoVendido) {
                boletoClass = 'vendido';
                boletoData = boletoVendido;
            } else if (boletoPendiente) {
                boletoClass = 'pendiente';
                boletoData = boletoPendiente;
            }
            
            // Crear el elemento del boleto
            const boletoElement = document.createElement('div');
            boletoElement.className = `tickera-boleto ${boletoClass}`;
            boletoElement.setAttribute('data-boleto', i);
            boletoElement.textContent = String(i).padStart(4, '0'); // Formato 0001, 0002, etc.
            
            // Si tiene datos (vendido o pendiente), agregar click handler
            if (boletoData && boletoData.compra_id) {
                boletoElement.setAttribute('data-compra-id', boletoData.compra_id);
                boletoElement.style.cursor = 'pointer';
                boletoElement.addEventListener('click', () => {
                    console.log(`🎫 Click en boleto #${i}, compra: ${boletoData.compra_id}`);
                    this.showBoletoDetails(i, boletoData.compra_id);
                });
            }
            
            // Agregar directamente al DOM
            tickeraGrid.appendChild(boletoElement);
        }
        
        // Actualizar contadores
        this.updateTickeraCounters(boletosVendidosMap.size, boletosPendientesMap.size);
    }

    updateTickeraCounters(vendidosCount, pendientesCount = 0) {
        const totalOcupados = vendidosCount + pendientesCount;
        const disponiblesCount = 10000 - totalOcupados;
        
        // Actualizar contadores si existen
        const vendidosEl = document.getElementById('boletos-vendidos-count');
        const disponiblesEl = document.getElementById('boletos-disponibles-count');
        const pendientesEl = document.getElementById('boletos-pendientes-count');
        
        if (vendidosEl) vendidosEl.textContent = this.formatNumber(vendidosCount);
        if (disponiblesEl) disponiblesEl.textContent = this.formatNumber(disponiblesCount);
        if (pendientesEl) pendientesEl.textContent = this.formatNumber(pendientesCount);
        
        console.log(`📊 Tickera actualizada:`);
        console.log(`   Boletos vendidos: ${vendidosCount}`);
        console.log(`   Boletos pendientes: ${pendientesCount}`);
        console.log(`   Boletos disponibles: ${disponiblesCount}`);
    }

    async approveCompra(compraId) {
        if (!confirm('¿Estás seguro de aprobar esta compra?')) return;
        
        try {
            console.log(`Aprobando compra: ${compraId}`);
            
            const response = await fetch(`/api/admin/compra/${compraId}/estado`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    estado: 'aprobada'
                })
            });
            
            console.log(`Respuesta del servidor: ${response.status}`);
            
            if (!response.ok) {
                const errorText = await response.text();
                console.error(`Error HTTP ${response.status}: ${errorText}`);
                this.showError(`Error del servidor: ${response.status}`);
                return;
            }
            
            const data = await response.json();
            console.log('Datos recibidos:', data);
            
            if (data.success) {
                this.showSuccess('Compra aprobada exitosamente');
                await this.loadDashboardData(); // Recargar datos
            } else {
                this.showError(data.error || 'Error aprobando compra');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showError('Error de conexión: ' + error.message);
        }
    }

    async rejectCompra(compraId) {
        const confirmacion = confirm('⚠️ ADVERTENCIA: Al rechazar esta compra se eliminarán TODOS los boletos asociados y la compra completa.\n\n¿Estás seguro de continuar?');
        if (!confirmacion) return;
        
        const comentarios = prompt('Motivo del rechazo (opcional):');
        if (comentarios === null) return; // Usuario canceló
        
        try {
            console.log(`Rechazando compra: ${compraId}`);
            
            const response = await fetch(`/api/admin/compra/${compraId}/estado`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    estado: 'rechazada',
                    comentarios: comentarios || ''
                })
            });
            
            console.log(`Respuesta del servidor: ${response.status}`);
            
            if (!response.ok) {
                const errorText = await response.text();
                console.error(`Error HTTP ${response.status}: ${errorText}`);
                this.showError(`Error del servidor: ${response.status}`);
                return;
            }
            
            const data = await response.json();
            console.log('Datos recibidos:', data);
            
            if (data.success) {
                if (data.compra_eliminada) {
                    this.showSuccess('Compra rechazada y eliminada exitosamente');
                } else {
                    this.showSuccess('Compra rechazada exitosamente');
                }
                await this.loadDashboardData(); // Recargar datos
            } else {
                this.showError(data.error || 'Error rechazando compra');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showError('Error de conexión: ' + error.message);
        }
    }

    async showCompraDetails(compraId) {
        try {
            const response = await fetch(`/api/admin/compra/${compraId}`);
            const data = await response.json();
            
            if (data.success) {
                this.showCompraModal(data.compra, data.boletos);
            } else {
                this.showError(data.error || 'Error cargando detalles');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showError('Error de conexión');
        }
    }

    async showBoletoDetails(numeroBoleto, compraId) {
        console.log(`🔍 showBoletoDetails llamado con:`, { numeroBoleto, compraId });
        
        try {
            console.log(`📡 Haciendo petición a: /api/admin/compra/${compraId}`);
            const response = await fetch(`/api/admin/compra/${compraId}`);
            
            console.log(`📡 Respuesta recibida:`, response.status, response.statusText);
            
            if (!response.ok) {
                throw new Error(`HTTP ${response.status}: ${response.statusText}`);
            }
            
            const data = await response.json();
            console.log(`📊 Datos recibidos:`, data);
            
            if (data.success) {
                console.log(`✅ Mostrando modal para boleto #${numeroBoleto}`);
                this.showBoletoModal(data.compra, data.boletos, numeroBoleto);
            } else {
                console.error(`❌ Error en respuesta:`, data.error);
                this.showError(data.error || 'Error cargando detalles del boleto');
            }
        } catch (error) {
            console.error('❌ Error en showBoletoDetails:', error);
            this.showError('Error de conexión al cargar detalles del boleto: ' + error.message);
        }
    }

    showBoletoModal(compra, boletos, numeroBoleto) {
        const modal = document.createElement('div');
        modal.className = 'modal show';
        
        // Determinar el estado del boleto
        const estadoBoleto = compra.estado === 'aprobada' ? 'vendido' : 'pendiente';
        const colorEstado = compra.estado === 'aprobada' ? '#ef4444' : '#f59e0b';
        const iconoEstado = compra.estado === 'aprobada' ? 'fa-check-circle' : 'fa-clock';
        
        modal.innerHTML = `
            <div class="modal-content" style="max-width: 600px; max-height: 90vh; overflow-y: auto;">
                <div class="modal-header">
                    <h3>
                        <i class="fas fa-ticket-alt" style="color: ${colorEstado}; margin-right: 0.5rem;"></i>
                        Boleto #${String(numeroBoleto).padStart(4, '0')}
                    </h3>
                    <button class="modal-close" onclick="this.closest('.modal').remove()">
                        <i class="fas fa-times"></i>
                    </button>
                </div>
                <div class="modal-body">
                    <div class="boleto-status-banner" style="background: ${colorEstado}; color: white; padding: 1rem; border-radius: 0.5rem; margin-bottom: 1.5rem; text-align: center;">
                        <i class="fas ${iconoEstado}" style="font-size: 1.5rem; margin-right: 0.5rem;"></i>
                        <strong>Boleto ${estadoBoleto.toUpperCase()}</strong>
                        <p style="margin: 0.5rem 0 0 0; opacity: 0.9;">Estado de la compra: ${compra.estado}</p>
                    </div>
                    
                    <div class="compra-detail-section">
                        <h4><i class="fas fa-user"></i> Información del Usuario</h4>
                        <div class="detail-grid">
                            <div class="detail-item">
                                <strong>Nombre:</strong> ${compra.nombre_completo}
                            </div>
                            <div class="detail-item">
                                <strong>Email:</strong> ${compra.email}
                            </div>
                            <div class="detail-item">
                                <strong>Teléfono:</strong> ${compra.telefono}
                            </div>
                        </div>
                    </div>
                    
                    <div class="compra-detail-section">
                        <h4><i class="fas fa-shopping-cart"></i> Detalles de la Compra</h4>
                        <div class="detail-grid">
                            <div class="detail-item">
                                <strong>ID de Compra:</strong> ${compra.id}
                            </div>
                            <div class="detail-item">
                                <strong>Cantidad de Boletos:</strong> ${compra.cantidad_boletos}
                            </div>
                            <div class="detail-item">
                                <strong>Monto Total:</strong> ${this.formatCurrency(compra.monto_total)}
                            </div>
                            <div class="detail-item">
                                <strong>Referencia Bancaria:</strong> ${compra.referencia_bancaria || 'N/A'}
                            </div>
                            <div class="detail-item">
                                <strong>Estado:</strong> <span class="estado-${compra.estado}">${compra.estado}</span>
                            </div>
                            <div class="detail-item">
                                <strong>Fecha:</strong> ${this.formatDate(compra.created_at)}
                            </div>
                            ${compra.comentarios ? `<div class="detail-item"><strong>Comentarios:</strong> ${compra.comentarios}</div>` : ''}
                        </div>
                    </div>
                    
                    <div class="compra-detail-section">
                        <h4><i class="fas fa-tickets"></i> Todos los Boletos de esta Compra</h4>
                        <div class="boletos-grid">
                            ${boletos.map(boleto => `
                                <span class="boleto-numero ${boleto.numero_boleto == numeroBoleto ? 'boleto-seleccionado' : ''}">
                                    #${String(boleto.numero_boleto).padStart(4, '0')}
                                    ${boleto.numero_boleto == numeroBoleto ? '<i class="fas fa-star" style="margin-left: 0.25rem; color: #fbbf24;"></i>' : ''}
                                </span>
                            `).join('')}
                        </div>
                    </div>
                </div>
            </div>
        `;
        
        document.body.appendChild(modal);
        
        // Cerrar al hacer clic fuera
        modal.addEventListener('click', function(e) {
            if (e.target === modal) {
                modal.remove();
            }
        });
    }

    showCompraModal(compra, boletos) {
        const modal = document.createElement('div');
        modal.className = 'modal show';
        modal.innerHTML = `
            <div class="modal-content">
                <div class="modal-header">
                    <h3>Detalles de Compra</h3>
                    <button class="modal-close" onclick="this.closest('.modal').remove()">
                        <i class="fas fa-times"></i>
                    </button>
                </div>
                <div class="modal-body">
                    <div class="compra-detail-section">
                        <h4>Información del Usuario</h4>
                        <p><strong>Nombre:</strong> ${compra.nombre_completo}</p>
                        <p><strong>Email:</strong> ${compra.email}</p>
                        <p><strong>Teléfono:</strong> ${compra.telefono}</p>
                    </div>
                    
                    <div class="compra-detail-section">
                        <h4>Detalles de la Compra</h4>
                        <p><strong>ID de Compra:</strong> ${compra.id}</p>
                        <p><strong>Cantidad de Boletos:</strong> ${compra.cantidad_boletos}</p>
                        <p><strong>Monto Total:</strong> ${this.formatCurrency(compra.monto_total)}</p>
                        <p><strong>Referencia Bancaria:</strong> ${compra.referencia_bancaria || 'N/A'}</p>
                        <p><strong>Estado:</strong> <span class="estado-${compra.estado}">${compra.estado}</span></p>
                        <p><strong>Fecha:</strong> ${this.formatDate(compra.created_at)}</p>
                        ${compra.comentarios ? `<p><strong>Comentarios:</strong> ${compra.comentarios}</p>` : ''}
                    </div>
                    
                    <div class="compra-detail-section">
                        <h4>Boletos Asignados</h4>
                        <div class="boletos-grid">
                            ${boletos.map(boleto => `
                                <span class="boleto-numero">#${String(boleto.numero_boleto).padStart(4, '0')}</span>
                            `).join('')}
                        </div>
                    </div>
                </div>
            </div>
        `;
        
        document.body.appendChild(modal);
        
        // Cerrar al hacer clic fuera
        modal.addEventListener('click', function(e) {
            if (e.target === modal) {
                modal.remove();
            }
        });
    }

    setupEventListeners() {
        // Botón de recargar
        const reloadBtn = document.getElementById('reload-data');
        if (reloadBtn) {
            reloadBtn.addEventListener('click', () => this.loadDashboardData());
        }

        // Búsqueda de boletos
        const searchInput = document.getElementById('searchBoleto');
        if (searchInput) {
            searchInput.addEventListener('input', (e) => this.searchBoletos(e.target.value));
        }

        // Botones de filtro
        const filterButtons = document.querySelectorAll('.filter-btn');
        filterButtons.forEach(btn => {
            btn.addEventListener('click', (e) => {
                const filter = e.currentTarget.getAttribute('data-filter');
                this.setActiveFilter(e.currentTarget);
                this.filterBoletos(filter);
            });
        });
    }

    searchBoletos(searchTerm) {
        const boletos = document.querySelectorAll('.tickera-boleto');
        const term = searchTerm.toLowerCase();
        
        boletos.forEach(boleto => {
            const numero = boleto.textContent;
            if (numero.includes(term)) {
                boleto.style.display = 'flex';
            } else {
                boleto.style.display = 'none';
            }
        });
    }

    setActiveFilter(activeButton) {
        // Remover clase active de todos los botones
        const allButtons = document.querySelectorAll('.filter-btn');
        allButtons.forEach(btn => btn.classList.remove('active'));
        
        // Agregar clase active al botón seleccionado
        activeButton.classList.add('active');
    }

    filterBoletos(filter) {
        const boletos = document.querySelectorAll('.tickera-boleto');
        let visibleCount = 0;
        
        boletos.forEach(boleto => {
            let show = true;
            
            switch (filter) {
                case 'vendidos':
                    show = boleto.classList.contains('vendido');
                    break;
                case 'disponibles':
                    show = boleto.classList.contains('disponible');
                    break;
                case 'pendientes':
                    show = boleto.classList.contains('pendiente');
                    break;
                case 'all':
                default:
                    show = true;
                    break;
            }
            
            boleto.style.display = show ? 'flex' : 'none';
            if (show) visibleCount++;
        });
        
        // Actualizar contador de boletos mostrados
        this.updateFilteredCount(visibleCount, filter);
        
        console.log(`🔍 Filtro aplicado: ${filter} - Mostrando ${visibleCount} boletos`);
    }

    updateFilteredCount(count, filter) {
        const countElement = document.getElementById('filtered-count');
        if (countElement) {
            let filterText = '';
            switch(filter) {
                case 'vendidos':
                    filterText = 'vendidos';
                    break;
                case 'pendientes':
                    filterText = 'pendientes';
                    break;
                case 'disponibles':
                    filterText = 'disponibles';
                    break;
                default:
                    filterText = 'todos';
            }
            
            countElement.innerHTML = `Mostrando: <strong>${this.formatNumber(count)}</strong> boletos ${filterText}`;
        }
    }

    formatCurrency(amount) {
        // Formatear número con comas como separador de miles
        const formattedNumber = new Intl.NumberFormat('en-US', {
            minimumFractionDigits: 0,
            maximumFractionDigits: 0
        }).format(amount);
        
        // Agregar "BS" al final
        return `${formattedNumber} BS`;
    }

    formatNumber(number) {
        return new Intl.NumberFormat('en-US').format(number);
    }

    formatDate(dateString) {
        return new Date(dateString).toLocaleString('es-VE');
    }

    getInitials(nombreCompleto) {
        return nombreCompleto
            .split(' ')
            .map(nombre => nombre.charAt(0).toUpperCase())
            .slice(0, 2)
            .join('');
    }

    getTimeAgo(dateString) {
        const ahora = new Date();
        const fecha = new Date(dateString);
        const diffMs = ahora - fecha;
        const diffMins = Math.floor(diffMs / 60000);
        const diffHours = Math.floor(diffMins / 60);
        const diffDays = Math.floor(diffHours / 24);

        if (diffMins < 1) {
            return 'Hace un momento';
        } else if (diffMins < 60) {
            return `Hace ${diffMins} minuto${diffMins > 1 ? 's' : ''}`;
        } else if (diffHours < 24) {
            return `Hace ${diffHours} hora${diffHours > 1 ? 's' : ''}`;
        } else {
            return `Hace ${diffDays} día${diffDays > 1 ? 's' : ''}`;
        }
    }

    showSuccess(message) {
        this.showToast(message, 'success');
    }

    showError(message) {
        this.showToast(message, 'error');
    }

    showLoading() {
        // Crear o mostrar indicador de carga
        let loadingEl = document.getElementById('admin-loading');
        if (!loadingEl) {
            loadingEl = document.createElement('div');
            loadingEl.id = 'admin-loading';
            loadingEl.className = 'admin-loading';
            loadingEl.innerHTML = `
                <div class="loading-spinner">
                    <i class="fas fa-spinner fa-spin"></i>
                    <span>Cargando datos...</span>
                </div>
            `;
            document.body.appendChild(loadingEl);
        }
        loadingEl.style.display = 'flex';
    }

    hideLoading() {
        const loadingEl = document.getElementById('admin-loading');
        if (loadingEl) {
            loadingEl.style.display = 'none';
        }
    }

    showToast(message, type = 'info') {
        const toast = document.createElement('div');
        toast.className = `toast toast-${type}`;
        toast.innerHTML = `
            <i class="fas fa-${type === 'success' ? 'check-circle' : 'exclamation-circle'}"></i>
            <span>${message}</span>
        `;
        
        document.body.appendChild(toast);
        
        setTimeout(() => toast.classList.add('show'), 100);
        setTimeout(() => {
            toast.classList.remove('show');
            setTimeout(() => toast.remove(), 300);
        }, 3000);
    }
}

// Inicializar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', () => {
    window.adminPanel = new AdminPanel();
});
