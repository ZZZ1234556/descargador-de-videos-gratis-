document.addEventListener('DOMContentLoaded', () => {
    const urlInput = document.getElementById('urlInput'); // Cambia por el ID real de tu input si es diferente
    const analyzeBtn = document.getElementById('analyzeBtn'); // Cambia por el ID de tu botón de análisis
    const resultContainer = document.getElementById('resultContainer'); // Contenedor donde muestras el resultado

    if (analyzeBtn) {
        analyzeBtn.addEventListener('click', async () => {
            const url = urlInput.value.trim();
            
            if (!url) {
                alert('Por favor, ingresa una URL válida.');
                return;
            }

            // Mostrar estado de carga
            if (resultContainer) {
                resultContainer.innerHTML = '<p>Cargando información del video...</p>';
            }

            try {
                // Petición al backend en Flask (/api/download)
                const response = await fetch('/api/download', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ url: url, type: 'mp4' })
                });

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(data.error || 'Ocurrió un error al procesar el video.');
                }

                if (data.success) {
                    // Renderizar la miniatura, título y botón de descarga en pantalla
                    resultContainer.innerHTML = `
                        <div class="video-card" style="margin-top: 15px; text-align: center;">
                            <img src="${data.thumbnail}" alt="Miniatura" style="max-width: 100%; height: auto; border-radius: 8px; max-height: 200px;" />
                            <h3>${data.title}</h3>
                            <button id="downloadFinalBtn" style="background: #28a745; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; margin-top: 10px; font-weight: bold;">
                                Descargar Archivo
                            </button>
                        </div>
                    `;

                    // Acción al hacer clic en el botón de descarga final
                    document.getElementById('downloadFinalBtn').addEventListener('click', () => {
                        // Abrir el enlace de descarga directa en una nueva pestaña
                        window.open(data.download_url, '_blank');
                    });
                }
            } catch (error) {
                if (resultContainer) {
                    resultContainer.innerHTML = `<p style="color: red;">Error: ${error.message}</p>`;
                }
            }
        });
    }
});