<template>
  <div class="page-container">
    <h2 class="page-title">个人中心</h2>

    <el-row :gutter="20">
      <el-col :xs="24" :sm="12">
        <el-card shadow="hover">
          <template #header>个人信息</template>
          <el-descriptions :column="1" border>
            <el-descriptions-item label="用户名">{{ authStore.userInfo?.username }}</el-descriptions-item>
            <el-descriptions-item label="姓名">{{ authStore.userInfo?.real_name }}</el-descriptions-item>
            <el-descriptions-item label="角色">
              <el-tag :type="roleTagType">{{ roleText }}</el-tag>
            </el-descriptions-item>
            <el-descriptions-item label="手机号">{{ authStore.userInfo?.phone || '未设置' }}</el-descriptions-item>
            <el-descriptions-item label="邮箱">{{ authStore.userInfo?.email || '未设置' }}</el-descriptions-item>
          </el-descriptions>
        </el-card>
      </el-col>

      <el-col :xs="24" :sm="12">
        <el-card shadow="hover">
          <template #header>修改密码</template>
          <el-form ref="pwdFormRef" :model="pwdForm" :rules="pwdRules" label-width="80px">
            <el-form-item label="旧密码" prop="old_password">
              <el-input v-model="pwdForm.old_password" type="password" show-password />
            </el-form-item>
            <el-form-item label="新密码" prop="new_password">
              <el-input v-model="pwdForm.new_password" type="password" show-password />
            </el-form-item>
            <el-form-item label="确认密码" prop="confirm_password">
              <el-input v-model="pwdForm.confirm_password" type="password" show-password />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" :loading="loading" @click="handleChangePassword">修改密码</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { changePasswordApi } from '@/api'
import { ElMessage, type FormInstance, type FormRules } from 'element-plus'

const authStore = useAuthStore()
const pwdFormRef = ref<FormInstance>()
const loading = ref(false)

const pwdForm = reactive({
  old_password: '',
  new_password: '',
  confirm_password: '',
})

const pwdRules: FormRules = {
  old_password: [{ required: true, message: '请输入旧密码', trigger: 'blur' }],
  new_password: [
    { required: true, message: '请输入新密码', trigger: 'blur' },
    { min: 6, message: '密码长度至少6位', trigger: 'blur' },
  ],
  confirm_password: [
    { required: true, message: '请确认新密码', trigger: 'blur' },
    {
      validator: (_rule, value, callback) => {
        if (value !== pwdForm.new_password) {
          callback(new Error('两次输入的密码不一致'))
        } else {
          callback()
        }
      },
      trigger: 'blur',
    },
  ],
}

const roleText = computed(() => {
  const map: Record<string, string> = { admin: '管理员', teacher: '教师', student: '学生' }
  return map[authStore.role] || authStore.role
})

const roleTagType = computed(() => {
  const map: Record<string, string> = { admin: 'danger', teacher: 'warning', student: 'success' }
  return (map[authStore.role] || 'info') as any
})

async function handleChangePassword() {
  if (!pwdFormRef.value) return
  await pwdFormRef.value.validate(async (valid) => {
    if (!valid) return
    loading.value = true
    try {
      await changePasswordApi({
        old_password: pwdForm.old_password,
        new_password: pwdForm.new_password,
      })
      ElMessage.success('密码修改成功')
      pwdFormRef.value?.resetFields()
    } finally {
      loading.value = false
    }
  })
}
</script>

<style scoped>
.page-container { max-width: 900px; }
.page-title { font-size: 20px; color: #333; margin-bottom: 20px; }
</style>
