import request from '@/utils/request'
import type { ApiResponse, LoginRequest, LoginData, UserInfo } from '@/types'

// ========== 认证相关 ==========

export function loginApi(data: LoginRequest) {
  return request.post<ApiResponse<LoginData>>('/auth/login', data)
}

export function getUserInfoApi() {
  return request.get<ApiResponse<UserInfo>>('/auth/info')
}

export function changePasswordApi(data: { old_password: string; new_password: string }) {
  return request.post<ApiResponse>('/auth/change-password', data)
}

export function logoutApi() {
  return request.post<ApiResponse>('/auth/logout')
}
