export const safeArray = (v: any) =>
  Array.isArray(v) ? v : [];

export const normalizeUrl = (url: string) =>
  url.startsWith("http") ? url : `https://${url}`;

export const dedupe = (arr: any[]) =>
  Array.from(new Set((arr || []).filter(Boolean)));

export const safeNumber = (v: any) =>
  typeof v === "number" ? v : 0;

export const safeObject = (v: any) =>
  v && typeof v === "object" ? v : {};