function procesarReserva() {
    const tutor = document.getElementById('nombreTutor').value.trim();
    const telefono = document.getElementById('telefonoTutor').value.trim();
    const mascota = document.getElementById('nombreMascota').value.trim();
    const especie = document.getElementById('especieMascota').value;
    const servicioSelect = document.getElementById('servicioMascota');
    const servicioNombre = servicioSelect.options[servicioSelect.selectedIndex].text;
    const fecha = document.getElementById('fechaCita').value;
    const turnoSelect = document.getElementById('turnoPreferido');
    const turnoNombre = turnoSelect.options[turnoSelect.selectedIndex].text;

    const codigoAleatorio = 'CHUMP-' + Math.floor(1000 + Math.random() * 9000);

    const datosReserva = {
        codigo: codigoAleatorio,
        tutor: tutor,
        telefono: telefono,
        mascota: mascota,
        especie: especie,
        servicioNombre: servicioNombre,
        fecha: fecha,
        turnoNombre: turnoNombre
    };

    sessionStorage.setItem('reservaChumpitaz', JSON.stringify(datosReserva));

    const modalEl = document.getElementById('modalReserva');
    const modalInstance = bootstrap.Modal.getInstance(modalEl);
    if (modalInstance) {
        modalInstance.hide();
    }
    document.getElementById('formularioReserva').reset();

    // Abre el archivo estático
    window.open('/confirmacion.html', '_blank');
}