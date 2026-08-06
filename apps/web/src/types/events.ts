export interface RunEvent {
  type: string
  runId: string
  data: Record<string, unknown>
}
