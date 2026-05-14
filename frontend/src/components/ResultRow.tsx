'use client';

import React, { memo } from 'react';
import Section from './Section';

function ResultRow({
  r,
  open,
  setOpen,
  index
}: any) {

  const expanded = open === index;

  const endpoints = r?.endpoints || [];
  const js = r?.javascript || [];
  const requests = r?.requests || [];
  const cookies = r?.cookies || [];
  const tech = r?.technologies || [];

  const riskColor =
    r?.risk === "HIGH"
      ? "bg-red-500/20 text-red-400 border-red-500/30"
      : r?.risk === "MEDIUM"
      ? "bg-yellow-500/20 text-yellow-400 border-yellow-500/30"
      : "bg-emerald-500/20 text-emerald-400 border-emerald-500/30";

  return (
    <div className="rounded-3xl overflow-hidden border border-white/10 bg-[#0b0f17] shadow-2xl">

      {/* HEADER */}
      <button
        onClick={() => setOpen(expanded ? null : index)}
        className="w-full text-left p-7 hover:bg-white/[0.03] transition-all duration-300"
      >

        <div className="flex items-start justify-between gap-6">

          <div className="min-w-0">

            <div className="text-cyan-400 text-sm truncate">
              {r?.url}
            </div>

            <h2 className="text-3xl font-bold mt-2 text-white">
              {r?.title || "Untitled"}
            </h2>

            <p className="text-zinc-400 mt-3 max-w-3xl">
              {r?.overview}
            </p>

            {/* TECH TAGS */}
            <div className="flex flex-wrap gap-2 mt-5">

              {tech.slice(0, 8).map((t: string, i: number) => (
                <div
                  key={i}
                  className="px-3 py-1 rounded-full bg-white/5 border border-white/10 text-xs text-zinc-300"
                >
                  {t}
                </div>
              ))}

            </div>

          </div>

          {/* RISK */}
          <div className={`px-4 py-2 rounded-xl border text-sm font-bold shrink-0 ${riskColor}`}>
            {r?.risk}
          </div>

        </div>

        {/* STATS */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-8">

          <Stat
            label="Endpoints"
            value={endpoints.length}
            color="text-cyan-400"
          />

          <Stat
            label="Requests"
            value={requests.length}
            color="text-violet-400"
          />

          <Stat
            label="JavaScript"
            value={js.length}
            color="text-emerald-400"
          />

          <Stat
            label="Cookies"
            value={cookies.length}
            color="text-orange-400"
          />

        </div>

      </button>

      {/* EXPANDABLE PANEL */}
      <div
        className={`transition-all duration-500 overflow-hidden ${
          expanded ? 'max-h-[5000px]' : 'max-h-0'
        }`}
      >

        <div className="border-t border-white/10 p-6 bg-black/20">

          {/* ERROR */}
          {r?.error && (
            <div className="mb-6 p-4 rounded-2xl bg-red-500/10 border border-red-500/30 text-red-300 text-sm">
              {r.error}
            </div>
          )}

          {/* GRID */}
          <div className="grid grid-cols-1 xl:grid-cols-2 gap-6">

            <Section
              title="Endpoints"
              items={endpoints}
              limit={80}
            />

            <Section
              title="JavaScript Files"
              items={js}
              limit={80}
            />

            <Section
              title="Requests"
              items={requests.map((x: any) =>
                `${x.method} ${x.url}`
              )}
              limit={120}
            />

            <Section
              title="Cookies"
              items={cookies}
              limit={50}
            />

          </div>

        </div>

      </div>

    </div>
  );
}

function Stat({ label, value, color }: any) {
  return (
    <div className="rounded-2xl border border-white/10 bg-black/30 p-5">

      <div className="text-zinc-500 text-xs uppercase tracking-wider">
        {label}
      </div>

      <div className={`text-3xl font-bold mt-2 ${color}`}>
        {value}
      </div>

    </div>
  );
}

export default memo(ResultRow);