'use client';

import React, { useState } from 'react';

export default function UrlSubmissionForm({ onSubmit }: any) {

  const [text, setText] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {

    e.preventDefault();

    const urls = text
      .split('\n')
      .map((u) => u.trim())
      .filter(Boolean);

    if (!urls.length) return;

    await onSubmit(urls);
  };

  return (
    <form onSubmit={handleSubmit}>

      <div className="flex items-center justify-between mb-4">

        <div>

          <h2 className="text-2xl font-bold">
            Target Input
          </h2>

          <p className="text-zinc-400 text-sm mt-1">
            Enter one URL per line
          </p>

        </div>

        <button
          className="
            px-6 py-3 rounded-xl
            bg-cyan-500
            hover:bg-cyan-400
            transition
            text-black
            font-bold
          "
        >
          Run Scan
        </button>

      </div>

      <textarea
        className="
          w-full h-44 rounded-2xl
          bg-black/30
          border border-white/10
          p-5
          outline-none
          focus:border-cyan-400/50
          text-sm
        "
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder={`https://github.com\nhttps://stripe.com`}
      />

    </form>
  );
}