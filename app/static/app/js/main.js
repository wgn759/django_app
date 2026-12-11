document.addEventListener('DOMContentLoaded', () => {
    
    // Seleccionamos todos los botones de "Añadir rápido"
    const botonesAgregar = document.querySelectorAll('.add-to-cart');

    botonesAgregar.forEach(boton => {
        boton.addEventListener('click', (e) => {
            // Evitar que el botón recargue la página
            e.preventDefault();
            
            // Animación simple de feedback
            const textoOriginal = boton.innerText;
            boton.innerText = '¡Añadido!';
            boton.style.backgroundColor = '#8A9A5B';
            boton.style.color = 'white';

            // Volver al estado original después de 2 segundos
            setTimeout(() => {
                boton.innerText = textoOriginal;
                boton.style.backgroundColor = 'white';
                boton.style.color = 'black';
            }, 2000);
            
            // Aquí iría tu lógica real de carrito (fetch a una API o Django forms)
            console.log('Producto añadido al carrito');
        });
    });
});