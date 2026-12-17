const BASE = import.meta.env.VITE_API_URL ?? "";

async function req(path, opts) {
  const r = await fetch(BASE + path, opts);
  if (!r.ok) {
    let msg = r.statusText;
    try {
      const j = await r.json();
      msg = typeof j.detail === "string" ? j.detail : JSON.stringify(j.detail);
    } catch {}
    throw new Error(msg || `Request failed (${r.status})`);
  }
  return r.json();
}

export const listDocs = () => req("/api/documents");
export const deleteDoc = (id) => req(`/api/documents/${id}`, { method: "DELETE" });
export const uploadDoc = (file) => {
  const fd = new FormData();
  fd.append("file", file);
  return req("/api/documents", { method: "POST", body: fd });
};
export const sendChat = (question, history) =>
  req("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question, history }),
  });
