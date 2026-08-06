import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAppStore = defineStore('app', () => {
  const activeWorkspaceId = ref<string | null>(null)
  return { activeWorkspaceId }
})
