'use client';

import React, { useState } from 'react';

export default function Section({
  title,
  items
}: any) {

  const [open, setOpen] = useState(false);

  const list = Array.isArray(items)
    ? items
    : [];

  const preview = list.slice(0, 8);

  return (
    <div className="border border-white/10 rounded-2xl bg-zinc-900 overflow-hidden">

      <button
        onClick={() => setOpen(!open)}
        className="w-full flex items-center justify-between p-4 hover:bg-white/5 transition"
      >

        <div className="flex items-center gap-3">

          <div className="font-semibold text-white">
            {title}
          </div>

          <div className="text-xs bg-white/10 px-2 py-1 rounded-full text-zinc-400">
            {list.length}
          </div>

        </div>

        <div className="text-zinc-500">
          {open ? "−" : "+"}
        </div>

      </button>

      <div className="px-4 pb-4">

        {!open ? (

          <div className="space-y-2">

            {preview.map((item: any, i: number) => (

              <div
                key={i}
                className="text-xs text-zinc-400 truncate border border-white/5 bg-black/30 rounded-lg p-2"
              >

                {typeof item === "string"
                  ? item
                  : JSON.stringify(item)}

              </div>

            ))}

          </div>

        ) : (

          <div className="space-y-2 max-h-[500px] overflow-auto pr-2">

            {list.map((item: any, i: number) => (

              <div
                key={i}
                className="text-xs text-zinc-300 break-all border border-white/5 bg-black/40 rounded-lg p-3"
              >

                {typeof item === "string"
                  ? item
                  : (
                    <pre className="whitespace-pre-wrap">
                      {JSON.stringify(item, null, 2)}
                    </pre>
                  )}

              </div>

            ))}

          </div>

        )}

      </div>
    </div>
  );
}