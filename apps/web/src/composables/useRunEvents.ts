import { onScopeDispose } from 'vue'
import { subscribeToRunEvents } from '@/services/realtime/sse'

export function useRunEvents(runId: string, onMessage: (event: MessageEvent) => void) {
  const source = subscribeToRunEvents(runId, onMessage)
  onScopeDispose(() => source.close())
  return source
}
