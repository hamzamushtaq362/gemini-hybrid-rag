import { useRef, useState } from "react";

const fmt = (b) => (b > 1048576 ? `${(b / 1048576).toFixed(1)} MB` : `${Math.max(1, Math.round(b / 1024))} KB`);

export default function DocumentPanel({ docs, uploading, error, onUpload, onDelete }) {
  const input = useRef(null);
  const [drag, setDrag] = useState(false);

  const handle = (files) => [...files].forEach(onUpload);

  return (
    <div className="flex h-full flex-col">
      <div className="p-4">
        <h2 className="text-sm font-semibold text-slate-700">Knowledge base</h2>
        <p className="mt-1 text-xs text-slate-500">Upload PDF, TXT or DOCX files to chat with them.</p>
      </div>

      <div
        onClick={() => input.current?.click()}
        onDragOver={(e) => { e.preventDefault(); setDrag(true); }}
        onDragLeave={() => setDrag(false)}
        onDrop={(e) => { e.preventDefault(); setDrag(false); handle(e.dataTransfer.files); }}
        className={`mx-4 cursor-pointer rounded-xl border-2 border-dashed p-5 text-center text-sm transition ${
          drag ? "border-indigo-500 bg-indigo-50" : "border-slate-300 hover:border-indigo-400 hover:bg-slate-50"
        }`}
      >
        <input ref={input} type="file" multiple hidden accept=".pdf,.txt,.docx"
          onChange={(e) => { handle(e.target.files); e.target.value = ""; }} />
        <div className="text-slate-600">
          {uploading > 0 ? `Indexing ${uploading} file${uploading > 1 ? "s" : ""}…` : "Drop files here or click to browse"}
        </div>
        {uploading > 0 && <div className="mx-auto mt-3 h-1 w-24 animate-pulse rounded bg-indigo-400" />}
      </div>

      {error && <div className="mx-4 mt-3 rounded-lg bg-red-50 p-2 text-xs text-red-700">{error}</div>}

      <ul className="mt-4 flex-1 space-y-2 overflow-y-auto px-4 pb-4">
        {docs.length === 0 && <li className="text-xs text-slate-400">No documents yet.</li>}
        {docs.map((d) => (
          <li key={d.id} className="group flex items-center gap-3 rounded-lg border border-slate-200 bg-white p-3">
            <div className="grid h-9 w-9 shrink-0 place-items-center rounded-md bg-indigo-100 text-[10px] font-bold uppercase text-indigo-700">
              {d.filename.split(".").pop()}
            </div>
            <div className="min-w-0 flex-1">
              <div className="truncate text-sm font-medium text-slate-800" title={d.filename}>{d.filename}</div>
              <div className="text-xs text-slate-500">{d.chunks} chunks · {fmt(d.size)}</div>
            </div>
            <button onClick={() => onDelete(d.id)} title="Delete"
              className="rounded p-1 text-slate-400 hover:bg-red-50 hover:text-red-600">✕</button>
          </li>
        ))}
      </ul>
    </div>
  );
}
