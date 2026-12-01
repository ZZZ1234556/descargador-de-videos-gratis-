document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('download-form');
    const urlInput = document.getElementById('url-input');
    const resultDiv = document.getElementById('result');

    let currentUrl = '';

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        currentUrl = urlInput.value.trim();
        if (!currentUrl) return;

        resultDiv.innerHTML = '<p class="loading">Cargando información del video...</p>';

        try {
            // Hacemos una consulta rápida solo para obtener el título y la miniatura
            const response = await fetch('/api/download', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ url: currentUrl, type: 'mp4' })
            });

            const data = await response.json();

            if (response.ok && data.success) {
                // Mostramos la "ventanita" o tarjeta con opciones de formato
                resultDiv.innerHTML = `
                    <div class="video-card">
                        <img src="${data.thumbnail}" alt="Miniatura" class="thumb">
                        <h3>${data.title}</h3>
                        <p>Elige el formato de descarga:</p>
                        <div class="format-buttons">
                            <button id="btn-mp4" class="btn format-btn">Descargar MP4 (Video)</button>
                            <button id="btn-mp3" class="btn format-btn">Descargar MP3 (Audio)</button>
                        </div>
                    </div>
                `;

                // Eventos para los botones de descarga final
                document.getElementById('btn-mp4').addEventListener('click', () => triggerDownload('mp4'));
                document.getElementById('btn-mp3').addEventListener('click', () => triggerDownload('mp3'));

            } else {
                resultDiv.innerHTML = `<p class="error">Error: ${data.error || 'No se pudo procesar el video'}</p>`;
            }
        } catch (err) {
            resultDiv.innerHTML = `<p class="error">Error de conexión con el servidor.</p>`;
        }
    });

    async function triggerDownload(type) {
        resultDiv.innerHTML += `<p class="loading">Generando enlace en ${type.toUpperCase()}...</p>`;
        
        try {
            const response = await fetch('/api/download', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ url: currentUrl, type: type })
            });

            const data = await response.json();

            if (response.ok && data.success) {
                // Abrir o redirigir al enlace de descarga directa
                window.open(data.download_url, '_blank');
                resultDiv.querySelector('.loading').remove();
            } else {
                alert('No se pudo generar el archivo.');
            }
        } catch (e) {
            alert('Error al descargar.');
        }
    }
});