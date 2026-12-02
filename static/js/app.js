document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('restaurantForm');
    
    if (form) {
        form.addEventListener('submit', async (e) => {
            // Prevenir comportamiento por defecto de recargar la página
            e.preventDefault(); 
            
            const formData = new FormData(form);
            const data = {
                name: formData.get('name'),
                city: formData.get('city'),
                category: formData.get('category'),
                price: parseInt(formData.get('price')) // El backend requiere un int, no un string
            };

            try {
                // Hacer el POST a tu API
                const response = await fetch('/api/v1/restaurants/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(data)
                });

                if (response.ok) {
                    document.getElementById('message').innerText = "¡Restaurante creado con éxito!";
                    form.reset();
                    // Opcional: redirigir a la lista después de unos segundos
                    setTimeout(() => window.location.href = "/", 1500);
                } else {
                    const error = await response.json();
                    document.getElementById('message').innerText = "Error: " + JSON.stringify(error);
                }
            } catch (err) {
                console.error(err);
                document.getElementById('message').innerText = "Error de conexión con la API.";
            }
        });
    }
});