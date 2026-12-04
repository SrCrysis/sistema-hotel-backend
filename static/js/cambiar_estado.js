// Habilitar / deshabilitar registros sin borrarlos
document.addEventListener('click', function (event) {
    const boton = event.target.closest('.cambiar-estado');
    if (!boton) return;

    // Si hoy está habilitado, enviamos el estado contrario y viceversa.
    const nuevoEstado = boton.dataset.current !== 'true';
    const datos = new FormData();
    datos.append('habilitado', nuevoEstado);

    const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
    fetch(boton.dataset.url, {
        method: 'POST',
        headers: {
            'X-CSRFToken': csrfToken,
            'X-Requested-With': 'XMLHttpRequest'
        },
        body: datos
    })
        .then(function (respuesta) {
            if (respuesta.ok) {
                window.location.reload();
            } else {
                alert('No fue posible cambiar el estado del registro.');
            }
        })
        .catch(function (error) {
            console.error('Error al cambiar el estado:', error);
        });
});