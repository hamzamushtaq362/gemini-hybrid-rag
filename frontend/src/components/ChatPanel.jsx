import { useEffect, useRef, useState } from "react";
import Message from "./Message.jsx";

const SUGGESTIONS = ["Summarize the uploaded documents", "What are the key policies?", "List any deadlines or dates mentioned"];

export default function ChatPanel({ messages, loading, hasDocs, onSend, onClear }) {
  const [text, setText] = useState("");
  const end = useRef(null);

  useEffect(() => { end.current?.scrollIntoView({ behavior: "smooth" }); }, [messages, loading]);

  const submit = () => {
    const q = text.trim();
    if (!q || loading) return;
    setText("");
    onSend(q);
  };

  return (
    <div className="flex h-full flex-col">
      <div className="flex-1 space-y-4 overflow-y-auto p-4 md:p-6">
        {messages.length === 0 ? (
          <div className="mx-auto mt-16 max-w-md text-center">
            <div className="mx-auto mb-4 grid h-12 w-12 place-items-center rounded-2xl bg-indigo-600 text-xl text-white">✦</div>
            <h2 className="text-lg font-semibold text-slate-800">Ask your documents anything</h2>
            <p className="mt-1 text-sm text-slate-500">
              {hasDocs ? "Answers are grounded in your files, with citations." : "Upload a document in the sidebar to get started."}
            </p>
            {hasDocs && (
              <div className="mt-5 flex flex-wrap justify-center gap-2">
                {SUGGESTIONS.map((s) => (
                  <button key={s} onClick={() => onSend(s)}
                    className="rounded-full border border-slate-200 bg-white px-3 py-1.5 text-xs text-slate-600 hover:border-indigo-400 hover:text-indigo-600">
                    {s}
                  </button>
                ))}
              </div>
            )}
          </div>
        ) : (
          messages.map((m, i) => <Message key={i} m={m} />)
        )}
        {loading && (
          <div className="flex">
            <div className="flex gap-1 rounded-2xl border border-slate-200 bg-white px-4 py-3">
              {[0, 150, 300].map((d) => (
                <span key={d} className="h-2 w-2 animate-bounce rounded-full bg-slate-400" style={{ animationDelay: `${d}ms` }} />
              ))}
            </div>
          </div>
        )}
        <div ref={end} />
      </div>

      <div className="border-t border-slate-200 bg-white p-3 md:p-4">
        <div className="mx-auto flex max-w-3xl items-end gap-2">
          {messages.length > 0 && (
            <button onClick={onClear} title="Clear chat"
              className="rounded-xl border border-slate-200 px-3 py-2.5 text-sm text-slate-500 hover:bg-slate-50">New</button>
          )}
          <textarea
            rows={1}
            value={text}
            onChange={(e) => setText(e.target.value)}
            onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); submit(); } }}
            placeholder="Ask a question…  (Shift+Enter for new line)"
            className="max-h-40 min-h-[42px] flex-1 resize-none rounded-xl border border-slate-300 px-3 py-2.5 text-sm outline-none focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100"
          />
          <button onClick={submit} disabled={!text.trim() || loading}
            className="rounded-xl bg-indigo-600 px-4 py-2.5 text-sm font-medium text-white hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-40">
            Send
          </button>
        </div>
      </div>
    </div>
  );
}
