import { useEffect, useState } from "react";
import ChatPanel from "./components/ChatPanel.jsx";
import DocumentPanel from "./components/DocumentPanel.jsx";
import { deleteDoc, listDocs, sendChat, uploadDoc } from "./api.js";

export default function App() {
  const [docs, setDocs] = useState([]);
  const [uploading, setUploading] = useState(0);
  const [docError, setDocError] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [drawer, setDrawer] = useState(false);

  const refresh = () => listDocs().then(setDocs).catch((e) => setDocError(e.message));
  useEffect(() => { refresh(); }, []);

  const onUpload = async (file) => {
    setDocError("");
    setUploading((n) => n + 1);
    try { await uploadDoc(file); await refresh(); }
    catch (e) { setDocError(`${file.name}: ${e.message}`); }
    finally { setUploading((n) => n - 1); }
  };

  const onDelete = async (id) => {
    try { await deleteDoc(id); await refresh(); } catch (e) { setDocError(e.message); }
  };

  const onSend = async (question) => {
    const history = messages.filter((m) => !m.error).map(({ role, content }) => ({ role, content }));
    setMessages((m) => [...m, { role: "user", content: question }]);
    setLoading(true);
    try {
      const res = await sendChat(question, history);
      setMessages((m) => [...m, { role: "assistant", content: res.answer, sources: res.sources }]);
    } catch (e) {
      setMessages((m) => [...m, { role: "assistant", content: e.message, error: true }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex h-screen bg-slate-100 text-slate-900">
      {drawer && <div className="fixed inset-0 z-10 bg-black/30 md:hidden" onClick={() => setDrawer(false)} />}
      <aside className={`fixed inset-y-0 left-0 z-20 w-72 border-r border-slate-200 bg-slate-50 transition-transform md:static md:translate-x-0 ${drawer ? "translate-x-0" : "-translate-x-full"}`}>
        <DocumentPanel docs={docs} uploading={uploading} error={docError} onUpload={onUpload} onDelete={onDelete} />
      </aside>

      <main className="flex min-w-0 flex-1 flex-col">
        <header className="flex items-center gap-3 border-b border-slate-200 bg-white px-4 py-3">
          <button onClick={() => setDrawer(true)} className="rounded p-1 text-slate-600 hover:bg-slate-100 md:hidden">☰</button>
          <h1 className="text-sm font-semibold">Enterprise Knowledge Assistant</h1>
          <span className="ml-auto text-xs text-slate-400">{docs.length} document{docs.length !== 1 && "s"}</span>
        </header>
        <div className="min-h-0 flex-1">
          <ChatPanel messages={messages} loading={loading} hasDocs={docs.length > 0}
            onSend={onSend} onClear={() => setMessages([])} />
        </div>
      </main>
    </div>
  );
}
