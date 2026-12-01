
async function checkLink() {
  const input = document.getElementById("videoUrl");
  const message = document.getElementById("message");
  const url = input.value.trim();

  if (!url) {
    message.textContent = "⚠️ Pega un enlace primero.";
    return;
  }

  let parsed;

  try {
    parsed = new URL(url);

    if (!["http:", "https:"].includes(parsed.protocol)) {
      throw new Error();
    }
  } catch {
    message.textContent = "⚠️ El enlace no es válido.";
    return;
  }

  message.textContent = "⏳ Comprobando enlace...";

  try {
    const response = await fetch("/api", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ url })
    });

    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error);
    }

    const extension = parsed.pathname.split(".").pop().toLowerCase();

    if (!["mp4", "webm", "mov"].includes(extension)) {
      message.textContent =
        "✓ Enlace reconocido, pero todavía no es un archivo de video directo compatible.";
      return;
    }

    const link = document.createElement("a");
    link.href = url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = "Abrir video";
    link.style.color = "#b995ff";
    link.style.display = "inline-block";
    link.style.marginTop = "12px";

    message.textContent = "✓ Video detectado: ";

    const oldLink = document.getElementById("videoResult");
    if (oldLink) oldLink.remove();

    link.id = "videoResult";
    message.appendChild(link);

  } catch (error) {
    message.textContent = "❌ No se pudo comprobar el enlace.";
  }
}
