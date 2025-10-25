// ==========================================
// REGISTRO.JS - Funcionalidad del formulario
// ==========================================

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('registroForm');
    
    if (form) {
        form.addEventListener('submit', handleSubmit);
        
        // Validación en tiempo real
        setupFormValidation();
        
        // Formatear inputs
        setupInputFormatting();
    }
});

// Manejar envío del formulario
async function handleSubmit(e) {
    e.preventDefault();
    
    const form = e.target;
    const submitBtn = form.querySelector('.btn-submit');
    const submitText = submitBtn.querySelector('span');
    const originalText = submitText.textContent;
    
    // Validar formulario
    if (!validateForm(form)) {
        showToast('Por favor completa todos los campos requeridos');
        return;
    }
    
    // Deshabilitar botón
    submitBtn.disabled = true;
    submitText.textContent = 'Enviando...';
    submitBtn.style.opacity = '0.7';
    
    // Recopilar datos
    const formData = new FormData(form);
    const data = {
        nombre: formData.get('nombre'),
        telefono: formData.get('telefono'),
        email: formData.get('email') || '',
        cantidad_boletos: formData.get('cantidad_boletos'),
        banco: formData.get('banco'),
        referencia: formData.get('referencia'),
        monto: formData.get('monto'),
        comentarios: formData.get('comentarios') || ''
    };
    
    console.log('Datos del formulario:', data);
    console.log('Cantidad de boletos seleccionada:', data.cantidad_boletos);
    
    try {
        // Simular envío (puedes cambiar esto por una llamada real a la API)
        const response = await fetch('/api/registrar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        console.log('Respuesta del servidor:', result);
        
        if (result.success) {
            // Mostrar mensaje de éxito
            showSuccessMessage(result);
            
            // Limpiar formulario
            form.reset();
            
            // Scroll al top
            window.scrollTo({ top: 0, behavior: 'smooth' });
        } else {
            showToast(result.message || 'Error al procesar el registro. Intenta de nuevo.');
        }
    } catch (error) {
        console.error('Error:', error);
        showToast('Error de conexión. Por favor intenta de nuevo.');
    } finally {
        // Rehabilitar botón
        submitBtn.disabled = false;
        submitText.textContent = originalText;
        submitBtn.style.opacity = '1';
    }
}

// Validar formulario
function validateForm(form) {
    let isValid = true;
    
    // Validar campos requeridos
    const requiredFields = form.querySelectorAll('[required]');
    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            field.style.borderColor = '#ef4444';
            isValid = false;
        } else {
            field.style.borderColor = '';
        }
    });
    
    // Validar número de boleto (0-9999)
    const numeroBoleto = form.querySelector('#numero_boleto');
    if (numeroBoleto) {
        const valor = parseInt(numeroBoleto.value);
        if (valor < 0 || valor > 9999) {
            numeroBoleto.style.borderColor = '#ef4444';
            isValid = false;
        }
    }
    
    // Validar teléfono (10 dígitos)
    const telefono = form.querySelector('#telefono');
    if (telefono) {
        const valor = telefono.value.replace(/\D/g, '');
        if (valor.length !== 10) {
            telefono.style.borderColor = '#ef4444';
            isValid = false;
        }
    }
    
    // Validar email si está presente
    const email = form.querySelector('#email');
    if (email && email.value) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(email.value)) {
            email.style.borderColor = '#ef4444';
            isValid = false;
        }
    }
    
    // Validar cantidad de boletos (mínimo 2)
    const cantidadBoletos = form.querySelector('#cantidad_boletos');
    if (cantidadBoletos) {
        const cantidad = parseInt(cantidadBoletos.value);
        if (!cantidad || cantidad < 2) {
            cantidadBoletos.style.borderColor = '#ef4444';
            isValid = false;
        }
    }
    
    // Validar monto (debe estar calculado automáticamente)
    const monto = form.querySelector('#monto');
    if (monto) {
        const valor = parseInt(monto.value);
        if (!valor || valor < 600) {
            monto.style.borderColor = '#ef4444';
            isValid = false;
        }
    }
    
    return isValid;
}

// Configurar validación en tiempo real
function setupFormValidation() {
    const inputs = document.querySelectorAll('#registroForm input, #registroForm select, #registroForm textarea');
    
    inputs.forEach(input => {
        input.addEventListener('blur', function() {
            if (this.required && !this.value.trim()) {
                this.style.borderColor = '#ef4444';
            } else {
                this.style.borderColor = '';
            }
        });
        
        // Validación especial para cantidad de boletos
        if (input.id === 'cantidad_boletos') {
            input.addEventListener('change', function() {
                const cantidad = parseInt(this.value);
                if (cantidad && cantidad >= 2) {
                    this.style.borderColor = '#10b981';
                } else if (cantidad && cantidad < 2) {
                    this.style.borderColor = '#ef4444';
                } else {
                    this.style.borderColor = '';
                }
            });
        }
        
        input.addEventListener('input', function() {
            if (this.style.borderColor === 'rgb(239, 68, 68)') {
                this.style.borderColor = '';
            }
        });
    });
}

// Configurar formateo de inputs
function setupInputFormatting() {
    // Formatear teléfono
    const telefono = document.getElementById('telefono');
    if (telefono) {
        telefono.addEventListener('input', function(e) {
            let value = e.target.value.replace(/\D/g, '');
            value = value.substring(0, 10);
            e.target.value = value;
        });
    }
    
    // Formatear número de boleto
    const numeroBoleto = document.getElementById('numero_boleto');
    if (numeroBoleto) {
        numeroBoleto.addEventListener('input', function(e) {
            let value = parseInt(e.target.value);
            if (value < 0) value = 0;
            if (value > 9999) value = 9999;
            if (isNaN(value)) value = '';
            e.target.value = value;
        });
    }
    
    // Calcular monto automáticamente según cantidad de boletos
    const cantidadBoletos = document.getElementById('cantidad_boletos');
    const monto = document.getElementById('monto');
    
    if (cantidadBoletos && monto) {
        cantidadBoletos.addEventListener('change', function(e) {
            const cantidad = parseInt(e.target.value);
            if (cantidad && cantidad >= 2) {
                const montoTotal = cantidad * 300;
                monto.value = montoTotal;
                
                // Actualizar el estilo del input
                monto.style.backgroundColor = '#f0f9ff';
                monto.style.color = '#0369a1';
                monto.style.borderColor = '#0ea5e9';
            } else {
                monto.value = '';
                monto.style.backgroundColor = '#f8fafc';
                monto.style.color = '#64748b';
                monto.style.borderColor = '';
            }
        });
    }
}

// Mostrar mensaje de éxito
function showSuccessMessage(response) {
    console.log('Datos recibidos en showSuccessMessage:', response);
    
    const numerosBoletos = response.numeros_boletos || [];
    const cantidadBoletos = response.cantidad_boletos || 1;
    const montoTotal = response.monto_total || 600;
    
    console.log('Números de boletos:', numerosBoletos);
    console.log('Cantidad de boletos:', cantidadBoletos);
    console.log('Monto total:', montoTotal);
    
    // Formatear números de boletos
    const numerosFormateados = numerosBoletos.map(num => `#${String(num).padStart(4, '0')}`).join(', ');
    
    // Crear modal de éxito
    const modal = document.createElement('div');
    modal.className = 'modal show';
    modal.innerHTML = `
        <div class="modal-content" style="max-width: 500px; text-align: center; padding: 1.5rem; max-height: 95vh; overflow-y: auto; scrollbar-width: thin; scrollbar-color: #cbd5e1 transparent;">
            <style>
                .modal-content::-webkit-scrollbar {
                    width: 6px;
                }
                .modal-content::-webkit-scrollbar-track {
                    background: transparent;
                }
                .modal-content::-webkit-scrollbar-thumb {
                    background-color: #cbd5e1;
                    border-radius: 3px;
                }
                .modal-content::-webkit-scrollbar-thumb:hover {
                    background-color: #94a3b8;
                }
            </style>
            <div style="width: 70px; height: 70px; background: linear-gradient(135deg, #fbbf24, #f59e0b); 
                        border-radius: 50%; display: flex; align-items: center; justify-content: center; 
                        margin: 0 auto 1.5rem; font-size: 1.8rem; color: white;">
                <i class="fas fa-check"></i>
            </div>
            <h2 style="font-size: 1.8rem; margin-bottom: 1rem; color: #1e293b;">¡Compra Exitosa!</h2>
            
            <div style="background: #f8fafc; padding: 1.5rem; border-radius: 0.75rem; margin: 1.5rem 0; border-left: 4px solid #fbbf24;">
                <h3 style="color: #f59e0b; margin-bottom: 1rem; font-size: 1.3rem;">🎫 Tus Boletos</h3>
                <p style="font-size: 1.1rem; color: #1e293b; margin-bottom: 1rem;">
                    <strong>${cantidadBoletos} boletos</strong> - <strong>${montoTotal} BS</strong>
                </p>
                <div style="background: white; padding: 1rem; border-radius: 0.5rem; margin: 1rem 0;">
                    <p style="font-size: 1rem; color: #64748b; margin-bottom: 0.75rem;">Números asignados:</p>
                    <div style="display: flex; flex-wrap: wrap; gap: 0.5rem; justify-content: center;">
                        ${numerosBoletos.map(num => `
                            <span style="background: #fbbf24; color: white; padding: 0.5rem 0.75rem; 
                                        border-radius: 0.5rem; font-weight: bold; font-size: 1rem;">
                                #${String(num).padStart(4, '0')}
                            </span>
                        `).join('')}
                    </div>
                </div>
            </div>
            
            <div style="background: #e0f2fe; padding: 1rem; border-radius: 0.5rem; margin: 1.5rem 0;">
                <p style="color: #0369a1; font-size: 1rem; margin: 0;">
                    <i class="fas fa-envelope" style="margin-right: 0.5rem;"></i>
                    <strong>¡Revisa tu correo!</strong> Te hemos enviado todos los detalles de tu compra.
                </p>
            </div>
            
            <p style="font-size: 0.9rem; color: #64748b; margin-bottom: 1.5rem; line-height: 1.4;">
                Guarda este número de referencia y los números de tus boletos. 
                Te contactaremos si resultas ganador en el sorteo del 31 de diciembre.
            </p>
            
            <button onclick="this.closest('.modal').remove()" 
                    style="padding: 1rem 2rem; background: linear-gradient(135deg, #fbbf24, #f59e0b); 
                           color: white; border: none; border-radius: 0.5rem; font-weight: 700; 
                           cursor: pointer; font-size: 1.1rem;">
                <i class="fas fa-check-circle"></i> Entendido
            </button>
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

