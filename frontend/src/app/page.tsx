'use client';

import React, { useMemo, useState } from 'react';
import UrlSubmissionForm from '../components/UrlSubmissionForm';
import ResultsDisplay from '../components/ResultsDisplay';
import { submitUrl } from '../lib/api';

export default function HomePage() {

  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const results = result?.results || [];

  const totals = useMemo(() => {

    return results.reduce((acc: any, r: any) => {

      acc.endpoints += r?.endpoints?.length || 0;
      acc.requests += r?.requests?.length || 0;
      acc.cookies += r?.cookies?.length || 0;
      acc.js += r?.javascript?.length || 0;

      return acc;

    }, {
      endpoints: 0,
      requests: 0,
      cookies: 0,
      js: 0,
    });

  }, [results]);

  const handleSubmit = async (urls: string[]) => {

    setLoading(true);
    setError(null);

    try {

      const data = await submitUrl(urls);

      setResult(data);

    } catch (e: any) {

      setError(e.message || "Backend error");

    } finally {

      setLoading(false);

    }
  };

  return (
    <main className="min-h-screen px-6 py-10">

      <div className="max-w-7xl mx-auto">

        {/* HERO */}

        <div className="mb-10">

          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-cyan-500/10 border border-cyan-500/20 text-cyan-300 text-xs font-medium">
            AI Recon Platform
          </div>

          <h1 className="text-6xl font-black mt-5 tracking-tight">
            Security Intelligence Dashboard
          </h1>

          <p className="text-zinc-400 mt-4 text-lg max-w-3xl">
            Passive reconnaissance engine for endpoint discovery,
            JavaScript analysis, request interception,
            and attack surface visualization.
          </p>

        </div>

        {/* FORM */}

        <div className="card p-6 mb-8">

          <UrlSubmissionForm onSubmit={handleSubmit} />

        </div>

        {/* LOADING */}

        {loading && (

          <div className="card p-6 mb-8">

            <div className="flex items-center gap-4">

              <div className="w-3 h-3 rounded-full bg-cyan-400 animate-pulse" />

              <div className="text-cyan-300 font-medium">
                Running reconnaissance pipeline...
              </div>

            </div>

          </div>

        )}

        {/* ERROR */}

        {error && (

          <div className="card p-6 border border-red-500/20 text-red-300 mb-8">
            {error}
          </div>

        )}

        {/* STATS */}

        {!!results.length && (

          <div className="grid grid-cols-2 md:grid-cols-4 gap-5 mb-8">

            <Metric
              label="Endpoints"
              value={totals.endpoints}
              color="text-cyan-400"
            />

            <Metric
              label="Requests"
              value={totals.requests}
              color="text-violet-400"
            />

            <Metric
              label="JavaScript"
              value={totals.js}
              color="text-amber-400"
            />

            <Metric
              label="Cookies"
              value={totals.cookies}
              color="text-emerald-400"
            />

          </div>

        )}

        {/* RESULTS */}

        <ResultsDisplay results={results} />

      </div>

    </main>
  );
}

function Metric({
  label,
  value,
  color
}: any) {

  return (
    <div className="card p-5">

      <div className="section-title">
        {label}
      </div>

      <div className={`metric-value ${color}`}>
        {value}
      </div>

    </div>
  );
}