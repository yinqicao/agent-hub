export function subscribeToRunEvents(runId: string, onMessage: (event: MessageEvent) => void): EventSource {
  const source = new EventSource(`/api/v1/runs/${runId}/events`)
  source.onmessage = onMessage
  return source
}
