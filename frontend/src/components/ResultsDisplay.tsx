'use client';

import React, { useMemo, useState } from 'react';
import ResultRow from './ResultRow';

export default function ResultsDisplay({ results }: any) {

  const [open, setOpen] = useState<number | null>(0);
  const [query, setQuery] = useState('');

  const safeResults = Array.isArray(results)
    ? results
    : [];

  const filtered = useMemo(() => {

    if (!query.trim()) {
      return safeResults;
    }

    return safeResults.filter((r: any) =>
      (r?.url || '')
        .toLowerCase()
        .includes(query.toLowerCase())
    );

  }, [safeResults, query]);

  if (!safeResults.length) {
    return (
      <div className="rounded-3xl border border-dashed border-white/10 p-10 text-center text-zinc-500 bg-black/20">
        No scan results yet
      </div>
    );
  }

  return (
    <div className="space-y-6">

      {/* SEARCH */}
      <div className="sticky top-0 z-20 backdrop-blur-xl bg-black/70 rounded-2xl border border-white/10 p-4">

        <input
          className="w-full bg-transparent outline-none text-white placeholder:text-zinc-500"
          placeholder="Search URL..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />

      </div>

      {/* RESULTS */}
      <div className="space-y-6">

        {filtered.map((r: any, i: number) => (
          <ResultRow
            key={`${r.url}-${i}`}
            r={r}
            index={i}
            open={open}
            setOpen={setOpen}
          />
        ))}

      </div>

    </div>
  );
}