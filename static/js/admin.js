// ==========================================
// ADMIN.JS - Funcionalidad del panel admin
// ==========================================

// Estado simulado de boletos
let estadoBoletos = {};
let paginaActual = 1; // Iniciar en página 1 (0-999)

document.addEventListener('DOMContentLoaded', function() {
    console.log('🏗️ Gana con el Ingeniero - Admin Panel Cargado');
    
    // Generar estado de boletos
    estadoBoletos = generarEstadoBoletos();
    console.log('✅ Estado de boletos generado:', Object.keys(estadoBoletos).length, 'boletos');
    
    // Inicializar admin
    inicializarAdmin();
    
    // Renderizar tickera
    setTimeout(() => {
        renderizarTickera(paginaActual);
        console.log('✅ Tickera renderizada - Página', paginaActual);
    }, 100);
});

// Inicializar funcionalidad del admin
function inicializarAdmin() {
    // Toggle sidebar en móvil
    setupSidebarToggle();
    
    // Navegación
    setupNavigation();
    
    // Filtros de tickera
    setupTickeraFilters();
    
    // Búsqueda de boletos
    setupBoletosSearch();
}

// Toggle sidebar
function setupSidebarToggle() {
    const toggleBtn = document.querySelector('.mobile-menu-toggle');
    const sidebar = document.querySelector('.sidebar');
    
    if (toggleBtn && sidebar) {
        toggleBtn.addEventListener('click', () => {
            sidebar.classList.toggle('active');
        });
        
        // Cerrar al hacer clic fuera
        document.addEventListener('click', (e) => {
            if (window.innerWidth <= 1024 && 
                !sidebar.contains(e.target) && 
                !toggleBtn.contains(e.target) && 
                sidebar.classList.contains('active')) {
                sidebar.classList.remove('active');
            }
        });
    }
}

function toggleSidebar() {
    const sidebar = document.querySelector('.sidebar');
    if (sidebar) {
        sidebar.classList.toggle('active');
    }
}

// Navegación entre secciones
function navegarSeccion(event, seccionId) {
    event.preventDefault();
    
    console.log('📍 Navegando a sección:', seccionId);
    
    // Actualizar clase activa en el menú
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => item.classList.remove('active'));
    event.currentTarget.classList.add('active');
    
    // Hacer scroll a la sección
    const seccion = document.getElementById(seccionId);
    if (seccion) {
        // Cerrar sidebar en móvil
        const sidebar = document.querySelector('.sidebar');
        if (window.innerWidth <= 1024 && sidebar) {
            sidebar.classList.remove('active');
        }
        
        // Scroll suave a la sección
        const headerHeight = 80; // Altura del header
        const seccionTop = seccion.offsetTop - headerHeight;
        
        window.scrollTo({
            top: seccionTop,
            behavior: 'smooth'
        });
        
        // Resaltar temporalmente la sección
        seccion.style.animation = 'none';
        setTimeout(() => {
            seccion.style.animation = '';
            seccion.classList.add('highlight-section');
            setTimeout(() => {
                seccion.classList.remove('highlight-section');
            }, 1000);
        }, 10);
    } else {
        console.warn('⚠️ Sección no encontrada:', seccionId);
    }
}

// Setup navegación (deprecated pero mantenemos por compatibilidad)
function setupNavigation() {
    // La navegación ahora se maneja con la función navegarSeccion
    console.log('✅ Navegación configurada');
}

// Generar estado simulado de 10,000 boletos
function generarEstadoBoletos() {
    const boletos = {};
    const vendidos = 6750;
    const pendientes = 8; // Boletos específicos pendientes
    const boletosPendientes = [234, 1789, 5432, 3421, 7890, 2341, 8765, 4567];
    
    for (let i = 0; i < 10000; i++) {
        if (boletosPendientes.includes(i)) {
            boletos[i] = 'pendiente';
        } else if (i < vendidos) {
            boletos[i] = 'vendido';
        } else {
            boletos[i] = 'disponible';
        }
    }
    
    // Mezclar algunos vendidos aleatoriamente
    for (let i = vendidos; i < 10000; i++) {
        if (Math.random() < 0.3) {
            boletos[i] = 'vendido';
        }
    }
    
    return boletos;
}

// Renderizar tickera
function renderizarTickera(pagina) {
    const grid = document.getElementById('tickeraGrid');
    if (!grid) {
        console.error('❌ Grid de tickera no encontrado');
        return;
    }
    
    console.log('🎫 Renderizando tickera - Página', pagina);
    grid.innerHTML = '';
    paginaActual = pagina;
    
    const inicio = (pagina - 1) * 1000;
    const fin = Math.min(inicio + 1000, 10000);
    
    // Renderizar 300 boletos inicialmente para que se vea lleno
    const fragment = document.createDocumentFragment();
    const cantidadInicial = Math.min(300, fin - inicio);
    
    for (let i = inicio; i < inicio + cantidadInicial; i++) {
        const boleto = crearBoletoElement(i, estadoBoletos[i]);
        fragment.appendChild(boleto);
    }
    
    grid.appendChild(fragment);
    console.log('✅ Renderizados', cantidadInicial, 'boletos iniciales');
    
    // Scroll infinito para cargar más boletos
    if (inicio + cantidadInicial < fin) {
        setupInfiniteScroll(grid, inicio + cantidadInicial, fin);
    }
}

// Crear elemento de boleto
function crearBoletoElement(numero, estado) {
    const div = document.createElement('div');
    div.className = `tickera-boleto ${estado}`;
    div.textContent = String(numero).padStart(4, '0');
    div.dataset.numero = numero;
    
    div.addEventListener('click', () => mostrarDetalleBoleto(numero, estado));
    
    return div;
}

// Scroll infinito
function setupInfiniteScroll(grid, indiceActual, fin) {
    let cargando = false;
    
    grid.addEventListener('scroll', function() {
        if (cargando) return;
        
        const scrollTop = grid.scrollTop;
        const scrollHeight = grid.scrollHeight;
        const clientHeight = grid.clientHeight;
        
        if (scrollTop + clientHeight >= scrollHeight - 100 && indiceActual < fin) {
            cargando = true;
            
            const cantidad = Math.min(100, fin - indiceActual);
            const fragment = document.createDocumentFragment();
            
            for (let i = 0; i < cantidad; i++) {
                const numero = indiceActual + i;
                const boleto = crearBoletoElement(numero, estadoBoletos[numero]);
                fragment.appendChild(boleto);
            }
            
            grid.appendChild(fragment);
            indiceActual += cantidad;
            cargando = false;
        }
    });
}

// Cambiar página de tickera
function cambiarPagina(pagina) {
    console.log('📄 Cambiando a página', pagina);
    renderizarTickera(pagina);
    
    // Actualizar botones activos
    const botones = document.querySelectorAll('.btn-page');
    botones.forEach((btn, index) => {
        btn.classList.remove('active');
        // El botón en índice (pagina-1) debe estar activo
        if (index === pagina - 1) {
            btn.classList.add('active');
        }
    });
    
    // Scroll al top de la tickera
    const grid = document.getElementById('tickeraGrid');
    if (grid) {
        grid.scrollTop = 0;
    }
    
    // Scroll suave a la sección de tickera
    const tickeraSection = grid.closest('.section-card');
    if (tickeraSection) {
        tickeraSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
}

// Mostrar detalle de boleto
function mostrarDetalleBoleto(numero, estado) {
    const modal = document.getElementById('modalDetalle');
    const modalBody = document.getElementById('modalBody');
    
    if (!modal || !modalBody) return;
    
    const formattedNumber = String(numero).padStart(4, '0');
    
    let contenido = `
        <div style="text-align: center; padding: 1rem;">
            <div style="width: 80px; height: 80px; margin: 0 auto 1rem; 
                        background: linear-gradient(135deg, #fbbf24, #f59e0b); 
                        border-radius: 1rem; display: flex; align-items: center; 
                        justify-content: center; font-size: 2rem; color: white;">
                <i class="fas fa-ticket-alt"></i>
            </div>
            <h3 style="font-size: 2rem; margin-bottom: 0.5rem;">Boleto #${formattedNumber}</h3>
    `;
    
    if (estado === 'disponible') {
        contenido += `
            <span style="display: inline-block; background: #d1fae5; color: #065f46; 
                         padding: 0.5rem 1.5rem; border-radius: 2rem; font-weight: 700; margin-bottom: 1rem;">
                <i class="fas fa-check-circle"></i> Disponible
            </span>
            <p style="color: #64748b; margin-bottom: 2rem;">Este boleto está disponible para la venta.</p>
            <button class="btn-approve" style="padding: 1rem 2rem;">
                <i class="fas fa-plus-circle"></i> Asignar Manualmente
            </button>
        `;
    } else if (estado === 'vendido') {
        const nombres = ['Juan Pérez', 'María González', 'Carlos López', 'Ana Martínez'];
        const nombre = nombres[Math.floor(Math.random() * nombres.length)];
        const fecha = new Date(Date.now() - Math.random() * 7 * 24 * 60 * 60 * 1000);
        
        contenido += `
            <span style="display: inline-block; background: #f1f5f9; color: #475569; 
                         padding: 0.5rem 1.5rem; border-radius: 2rem; font-weight: 700; margin-bottom: 1rem;">
                <i class="fas fa-check-double"></i> Vendido
            </span>
            <div style="text-align: left; background: #f8fafc; padding: 1.5rem; border-radius: 0.5rem; margin-top: 1rem;">
                <p style="margin-bottom: 0.75rem;"><strong>Comprador:</strong> ${nombre}</p>
                <p style="margin-bottom: 0.75rem;"><strong>Fecha de compra:</strong> ${fecha.toLocaleDateString('es-MX')}</p>
                <p><strong>Estado:</strong> Confirmado</p>
            </div>
        `;
    } else if (estado === 'pendiente') {
        contenido += `
            <span style="display: inline-block; background: #fef3c7; color: #92400e; 
                         padding: 0.5rem 1.5rem; border-radius: 2rem; font-weight: 700; margin-bottom: 1rem;">
                <i class="fas fa-clock"></i> Pendiente de Verificación
            </span>
            <p style="color: #64748b; margin-bottom: 1rem;">Este boleto tiene un pago pendiente de verificación.</p>
            <div style="display: flex; gap: 1rem; justify-content: center; margin-top: 1.5rem;">
                <button class="btn-approve" onclick="aprobarVenta(${numero})">
                    <i class="fas fa-check"></i> Aprobar
                </button>
                <button class="btn-reject" onclick="rechazarVenta(${numero})">
                    <i class="fas fa-times"></i> Rechazar
                </button>
            </div>
        `;
    }
    
    contenido += '</div>';
    modalBody.innerHTML = contenido;
    modal.classList.add('show');
}

// Cerrar modal
function cerrarModal() {
    const modal = document.getElementById('modalDetalle');
    if (modal) {
        modal.classList.remove('show');
    }
}

// Aprobar venta
function aprobarVenta(boleto) {
    if (confirm('¿Confirmar la aprobación de este boleto?')) {
        estadoBoletos[boleto] = 'vendido';
        renderizarTickera(paginaActual);
        cerrarModal();
        showToast(`Boleto #${String(boleto).padStart(4, '0')} aprobado exitosamente`);
        
        // Actualizar contador de pendientes
        actualizarContadorPendientes();
    }
}

// Rechazar venta
function rechazarVenta(boleto) {
    if (confirm('¿Estás seguro de rechazar este boleto? Quedará disponible nuevamente.')) {
        estadoBoletos[boleto] = 'disponible';
        renderizarTickera(paginaActual);
        cerrarModal();
        showToast(`Boleto #${String(boleto).padStart(4, '0')} rechazado. Ahora está disponible.`);
        
        // Actualizar contador de pendientes
        actualizarContadorPendientes();
    }
}

// Actualizar contador de pendientes
function actualizarContadorPendientes() {
    const contador = Object.values(estadoBoletos).filter(e => e === 'pendiente').length;
    const badge = document.querySelector('.nav-item .badge');
    if (badge) {
        badge.textContent = contador;
    }
}

// Refrescar ventas
function refreshVentas() {
    const btn = document.querySelector('.btn-refresh i');
    if (btn) {
        btn.style.animation = 'none';
        setTimeout(() => {
            btn.style.animation = '';
        }, 10);
    }
    showToast('Ventas actualizadas');
}

// Configurar filtros de tickera
function setupTickeraFilters() {
    const filterSelect = document.getElementById('filterStatus');
    if (filterSelect) {
        filterSelect.addEventListener('change', function() {
            filtrarBoletos(this.value);
        });
    }
}

// Filtrar boletos
function filtrarBoletos(filtro) {
    const boletos = document.querySelectorAll('.tickera-boleto');
    boletos.forEach(boleto => {
        if (filtro === 'all') {
            boleto.style.display = 'flex';
        } else if (filtro === 'vendidos') {
            boleto.style.display = boleto.classList.contains('vendido') ? 'flex' : 'none';
        } else if (filtro === 'disponibles') {
            boleto.style.display = boleto.classList.contains('disponible') ? 'flex' : 'none';
        } else if (filtro === 'pendientes') {
            boleto.style.display = boleto.classList.contains('pendiente') ? 'flex' : 'none';
        }
    });
}

// Configurar búsqueda de boletos
function setupBoletosSearch() {
    const searchInput = document.getElementById('searchBoleto');
    if (searchInput) {
        searchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                buscarBoleto(this.value);
            }
        });
    }
}

// Buscar boleto
function buscarBoleto(numero) {
    const num = parseInt(numero);
    if (isNaN(num) || num < 0 || num > 9999) {
        showToast('Número de boleto inválido (0-9999)');
        return;
    }
    
    // Calcular en qué página está el boleto
    const pagina = Math.floor(num / 1000) + 1;
    cambiarPagina(pagina);
    
    // Esperar a que se renderice y luego hacer scroll
    setTimeout(() => {
        const boleto = document.querySelector(`.tickera-boleto[data-numero="${num}"]`);
        if (boleto) {
            boleto.scrollIntoView({ behavior: 'smooth', block: 'center' });
            boleto.style.animation = 'pulse 1s ease-in-out 3';
            
            // Resaltar temporalmente
            const originalBorder = boleto.style.border;
            boleto.style.border = '3px solid #fbbf24';
            setTimeout(() => {
                boleto.style.border = originalBorder;
            }, 3000);
        }
    }, 100);
}

// Cerrar modal al hacer clic fuera
document.addEventListener('click', function(e) {
    const modal = document.getElementById('modalDetalle');
    if (e.target === modal) {
        cerrarModal();
    }
});

