// Delegacia 5.0 - Main JavaScript

// Atualizar valor do slider de hora
document.addEventListener('DOMContentLoaded', function() {
    const horaSlider = document.getElementById('hora');
    const horaValue = document.getElementById('horaValue');
    
    if (horaSlider && horaValue) {
        horaSlider.addEventListener('input', function() {
            horaValue.textContent = this.value;
        });
    }
    
    // Carregar bairros quando cidade for selecionada
    const cidadeSelect = document.getElementById('cidade');
    const bairroSelect = document.getElementById('bairro');
    
    if (cidadeSelect && bairroSelect) {
        cidadeSelect.addEventListener('change', function() {
            const cidade = this.value;
            
            if (cidade) {
                // Habilitar select de bairro
                bairroSelect.disabled = false;
                bairroSelect.innerHTML = '<option value="">Carregando...</option>';
                
                // Buscar bairros da cidade
                fetch(`/api/bairros/${encodeURIComponent(cidade)}`)
                    .then(response => response.json())
                    .then(bairros => {
                        bairroSelect.innerHTML = '<option value="">Todos os bairros</option>';
                        bairros.forEach(bairro => {
                            const option = document.createElement('option');
                            option.value = bairro;
                            option.textContent = bairro;
                            bairroSelect.appendChild(option);
                        });
                    })
                    .catch(error => {
                        console.error('Erro ao carregar bairros:', error);
                        bairroSelect.innerHTML = '<option value="">Erro ao carregar</option>';
                    });
            } else {
                bairroSelect.disabled = true;
                bairroSelect.innerHTML = '<option value="">Primeiro selecione uma cidade...</option>';
            }
        });
    }
});

// Função para formatar data
function formatarData(dataStr) {
    if (!dataStr) return 'Não especificada';
    const data = new Date(dataStr + 'T00:00:00');
    return data.toLocaleDateString('pt-BR');
}

// Função para obter classe de badge de risco
function getRiscoBadgeClass(risco) {
    switch(risco.toLowerCase()) {
        case 'baixo':
            return 'badge-risco-baixo';
        case 'médio':
        case 'medio':
            return 'badge-risco-medio';
        case 'alto':
            return 'badge-risco-alto';
        default:
            return 'badge-risco-medio';
    }
}

// Função para mostrar notificação
function showNotification(message, type = 'info') {
    // Criar elemento de notificação
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} alert-dismissible fade show position-fixed top-0 start-50 translate-middle-x mt-3`;
    notification.style.zIndex = '9999';
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(notification);
    
    // Remover após 5 segundos
    setTimeout(() => {
        notification.remove();
    }, 5000);
}

// Smooth scroll para âncoras
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});
