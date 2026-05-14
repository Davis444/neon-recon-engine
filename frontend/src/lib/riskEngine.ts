export function calculateRisk(data: any) {
  const endpoints = data?.endpoints?.length || 0;
  const js = data?.javascript?.length || 0;
  const cookies = data?.cookies?.length || 0;
  const requests = data?.requests?.length || 0;
  const security = data?.security?.length || 0;

  let score = 0;

  if (!security) score += 30;
  if (endpoints > 30) score += 20;
  if (js > 40) score += 15;
  if (cookies > 10) score += 10;
  if (requests > 100) score += 15;
  if (data?.forms?.length) score += 10;

  if (score >= 60) return { level: "HIGH", score };
  if (score >= 30) return { level: "MEDIUM", score };
  return { level: "LOW", score };
}

export function generateIssues(data: any) {
  const issues: string[] = [];

  if (!data?.security?.length) issues.push("Missing security headers");
  if ((data?.endpoints?.length || 0) > 30) issues.push("Large endpoint surface");
  if ((data?.javascript?.length || 0) > 40) issues.push("Heavy JavaScript exposure");
  if ((data?.cookies?.length || 0) > 10) issues.push("High cookie usage");
  if ((data?.requests?.length || 0) > 100) issues.push("High network activity");
  if (data?.forms?.length) issues.push("Input forms detected");

  return issues;
}