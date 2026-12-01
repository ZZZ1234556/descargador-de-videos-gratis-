
async function checkLink() {
  const input = document.getElementById("videoUrl");
  const message = document.getElementById("message");
  const url = input.value.trim();

  document.getElementById("videoResult")?.remove();

  if (!url) {
    message.textContent = "⚠️ Pega un enlace primero.";
    return;
  }

  try {
    const parsed = new URL(url);

    if (!["http:", "https:"].includes(parsed.protocol)) {
      throw new Error("Enlace inválido");
    }

    message.textContent = "⏳ Comprobando enlace...";

    const response = await fetch("/api", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url })
    });

    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error);
    }

    const extension = parsed.pathname.split(".").pop().toLowerCase();

    if (!["mp4", "webm", "mov"].includes(extension)) {
      message.textContent =
        "✓ Enlace reconocido, pero no es un archivo directo compatible.";
      return;
    }

    message.textContent = "✓ Video detectado. ";

    const link = document.createElement("a");
    link.id = "videoResult";
    link.href = url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = "Abrir video";

    message.appendChild(link);

  } catch (error) {
    message.textContent = "❌ " + error.message;
  }
}
