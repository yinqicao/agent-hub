<script setup lang="ts">
import { computed, ref } from 'vue'
import { useMessage } from 'naive-ui'

type AuthMode = 'login' | 'register'

const mode = ref<AuthMode>('login')
const showPassword = ref(false)
const keepSignedIn = ref(true)
const acceptedTerms = ref(true)
const message = useMessage()

const isRegister = computed(() => mode.value === 'register')
const heading = computed(() => (isRegister.value ? '创建企业工作区' : '欢迎回来'))
const description = computed(() =>
  isRegister.value
    ? '注册后即可邀请团队成员并创建第一个 Agent 编队。'
    : '继续进入 AgentHub 控制台，管理你的智能体与工作流。',
)
const selectedConsent = computed({
  get: () => (isRegister.value ? acceptedTerms.value : keepSignedIn.value),
  set: (value: boolean) => {
    if (isRegister.value) acceptedTerms.value = value
    else keepSignedIn.value = value
  },
})

function switchMode(next: AuthMode) {
  mode.value = next
  showPassword.value = false
}

function submit() {
  if (isRegister.value && !acceptedTerms.value) {
    message.warning('请先同意企业服务条款')
    return
  }
  message.info('演示页面：认证接口尚未接入')
}

function sendVerificationCode() {
  message.info('演示页面：验证码发送接口尚未接入')
}
</script>

<template>
  <main class="auth-page">
    <section class="brand-panel">
      <div class="brand-glow" aria-hidden="true" />
      <div class="brand-content">
        <div class="eyebrow"><span>✦</span> 下一代企业 AI 工作平台</div>
        <h1>登录你的<br />AI Agent 协作中枢</h1>
        <p class="brand-copy">
          在统一工作台中调度 ChatGPT、Claude、Cursor、Dify、Coze 与内部 Agent，完成代码、知识库、数据分析、PR 审查和自动化工作流。
        </p>
        <div class="stats" aria-label="平台数据">
          <article><strong>24</strong><span>Agent 在线协作</span></article>
          <article><strong>98.6%</strong><span>任务成功率</span></article>
          <article><strong>1.8s</strong><span>平均响应</span></article>
        </div>
        <ul class="benefits">
          <li>企业级 SSO / MFA 安全体系</li>
          <li>多 Agent 工作流与 MCP 工具权限隔离</li>
          <li>知识库、代码与数据资产全链路审计</li>
        </ul>
      </div>
      <p class="compliance">♢　SOC2 Ready · Private Cloud · Audit Log</p>
    </section>

    <section class="form-area">
      <form class="auth-card" @submit.prevent="submit">
        <div class="mode-tabs" role="tablist" aria-label="认证方式">
          <button :class="{ active: !isRegister }" type="button" role="tab" :aria-selected="!isRegister" @click="switchMode('login')">登录</button>
          <button :class="{ active: isRegister }" type="button" role="tab" :aria-selected="isRegister" @click="switchMode('register')">注册</button>
        </div>

        <header class="form-header">
          <h2>{{ heading }}</h2>
          <p>{{ description }}</p>
        </header>

        <label v-if="isRegister" class="field">
          <span>企业 / 团队名称</span>
          <div class="input-wrap"><svg class="field-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 21h18M5 21V6l7-3 7 3v15M9 21v-5h6v5M9 9h.01M15 9h.01M9 12h.01M15 12h.01" /></svg><input placeholder="科技研发团队" autocomplete="organization" /></div>
        </label>
        <label class="field">
          <span>邮箱</span>
          <div class="input-wrap"><svg class="field-icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2" /><path d="m3 7 9 6 9-6" /></svg><input type="email" placeholder="zhang@agenthub.ai" autocomplete="email" required /></div>
        </label>
        <label v-if="isRegister" class="field">
          <span>邮箱验证码</span>
          <div class="input-wrap"><svg class="field-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v14H4zM4 8h16M8 3v4M16 3v4M9 13h6M12 10v6" /></svg><input inputmode="numeric" maxlength="6" placeholder="请输入 6 位验证码" autocomplete="one-time-code" /><button class="verification-button" type="button" @click="sendVerificationCode">发送验证码</button></div>
        </label>
        <label class="field">
          <span>密码</span>
          <div class="input-wrap"><svg class="field-icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="10" width="16" height="11" rx="2" /><path d="M8 10V7a4 4 0 0 1 8 0v3M12 14v3" /></svg><input :type="showPassword ? 'text' : 'password'" placeholder="请输入密码" :autocomplete="isRegister ? 'new-password' : 'current-password'" required /><button class="visibility" type="button" :aria-label="showPassword ? '隐藏密码' : '显示密码'" @click="showPassword = !showPassword"><svg v-if="showPassword" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.5-6 10-6 10 6 10 6-3.5 6-10 6S2 12 2 12Z" /><circle cx="12" cy="12" r="2.5" /></svg><svg v-else viewBox="0 0 24 24" aria-hidden="true"><path d="m3 3 18 18M10.6 6.2A10.8 10.8 0 0 1 12 6c6.5 0 10 6 10 6a18.8 18.8 0 0 1-3.1 3.8M6.1 6.2A18.8 18.8 0 0 0 2 12s3.5 6 10 6a10.8 10.8 0 0 0 3.1-.5M9.9 9.9a3 3 0 0 0 4.2 4.2" /></svg></button></div>
        </label>

        <div class="options">
          <label class="check"><input v-model="selectedConsent" type="checkbox" /><span>{{ isRegister ? '同意企业服务条款' : '保持登录' }}</span></label>
          <button v-if="!isRegister" type="button" class="link-button" @click="message.info('找回密码流程尚未接入')">忘记密码?</button>
        </div>

        <button class="primary-action" type="submit">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path v-if="isRegister" d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8ZM19 8v6M16 11h6" /><path v-else d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4M10 17l5-5-5-5M15 12H3" /></svg>
          {{ isRegister ? '创建并进入工作台' : '进入 AgentHub' }} <b>→</b>
        </button>

        <template v-if="!isRegister">
          <div class="divider"><span>或使用企业身份登录</span></div>
          <div class="provider-actions">
          <button type="button" @click="message.info('GitHub 登录尚未接入')"><svg class="provider-icon github-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.18-3.37-1.18-.46-1.16-1.11-1.47-1.11-1.47-.9-.62.07-.61.07-.61 1 .07 1.52 1.03 1.52 1.03.89 1.52 2.33 1.08 2.9.83.09-.65.35-1.08.64-1.33-2.22-.25-4.56-1.11-4.56-4.95 0-1.1.39-2 1.03-2.7-.1-.26-.45-1.28.1-2.67 0 0 .84-.27 2.75 1.03A9.5 9.5 0 0 1 12 6.42c.85 0 1.7.11 2.5.34 1.91-1.3 2.75-1.03 2.75-1.03.55 1.39.2 2.41.1 2.67.64.7 1.03 1.6 1.03 2.7 0 3.85-2.34 4.69-4.57 4.94.36.31.68.91.68 1.84v2.73c0 .27.18.58.69.48A10 10 0 0 0 12 2Z" /></svg> GitHub</button>
          <button type="button" @click="message.info('SSO 登录尚未接入')"><svg class="provider-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 7 3v5c0 4.7-3 8.2-7 10-4-1.8-7-5.3-7-10V6l7-3Z" /><path d="m9 12 2 2 4-4" /></svg> SSO</button>
          </div>
        </template>
        <p v-else class="existing-account">已有企业工作区？<button type="button" @click="switchMode('login')">去登录</button></p>
      </form>
    </section>
  </main>
</template>
