import ReactMarkdown from "react-markdown";

function Sources({ sources }) {
  const cited = sources.filter((s) => s.cited);
  const shown = cited.length ? cited : sources;
  return (
    <details className="mt-3 text-xs">
      <summary className="cursor-pointer select-none font-medium text-slate-500 hover:text-slate-700">
        {shown.length} source{shown.length > 1 ? "s" : ""}
      </summary>
      <div className="mt-2 space-y-2">
        {shown.map((s) => (
          <div key={s.n} className="rounded-lg border border-slate-200 bg-slate-50 p-2">
            <div className="mb-1 flex items-center gap-2">
              <span className="grid h-5 w-5 place-items-center rounded bg-indigo-600 text-[10px] font-bold text-white">{s.n}</span>
              <span className="truncate font-medium text-slate-700">{s.filename}</span>
              {s.page && <span className="text-slate-500">p. {s.page}</span>}
            </div>
            <p className="line-clamp-3 text-slate-600">{s.snippet}</p>
          </div>
        ))}
      </div>
    </details>
  );
}

export default function Message({ m }) {
  if (m.role === "user") {
    return (
      <div className="flex justify-end">
        <div className="max-w-[85%] whitespace-pre-wrap rounded-2xl rounded-br-sm bg-indigo-600 px-4 py-2.5 text-sm text-white">
          {m.content}
        </div>
      </div>
    );
  }
  return (
    <div className="flex">
      <div className={`max-w-[90%] rounded-2xl rounded-bl-sm border px-4 py-3 text-sm shadow-sm ${
        m.error ? "border-red-200 bg-red-50 text-red-700" : "border-slate-200 bg-white text-slate-800"
      }`}>
        <div className="md"><ReactMarkdown>{m.content}</ReactMarkdown></div>
        {m.sources?.length > 0 && <Sources sources={m.sources} />}
      </div>
    </div>
  );
}
