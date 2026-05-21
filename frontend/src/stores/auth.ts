import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { loginApi, getUserInfoApi } from '@/api'
import type { UserInfo, LoginData } from '@/types'
import { ElMessage } from 'element-plus'
import router from '@/router'

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string>(localStorage.getItem('access_token') || '')
  const userInfo = ref<UserInfo | null>(
    JSON.parse(localStorage.getItem('user_info') || 'null')
  )

  const isLoggedIn = computed(() => !!token.value)
  const role = computed(() => userInfo.value?.role || '')

  /** 登录 */
  async function login(username: string, password: string) {
    try {
      const res = await loginApi({ username, password })
      const data = res.data.data as LoginData
      token.value = data.access_token
      localStorage.setItem('access_token', data.access_token)

      // 保存用户信息
      const info: UserInfo = {
        id: data.user_id,
        username: data.username,
        real_name: data.real_name,
        role: data.role,
        avatar: data.avatar,
        phone: null,
        email: null,
        status: 1,
        created_at: null,
      }
      userInfo.value = info
      localStorage.setItem('user_info', JSON.stringify(info))

      ElMessage.success('登录成功')
      router.push('/')
    } catch (error) {
      // 错误已在拦截器处理
    }
  }

  /** 退出登录 */
  function logout() {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem('access_token')
    localStorage.removeItem('user_info')
    ElMessage.success('已退出登录')
    router.push('/login')
  }

  /** 检查登录状态 */
  async function checkAuth() {
    if (!token.value) return false
    try {
      const res = await getUserInfoApi()
      userInfo.value = res.data.data as UserInfo
      localStorage.setItem('user_info', JSON.stringify(userInfo.value))
      return true
    } catch {
      logout()
      return false
    }
  }

  return { token, userInfo, isLoggedIn, role, login, logout, checkAuth }
})
