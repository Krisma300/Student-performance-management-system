<template>
  <div class="dashboard">
    <h2 class="page-title">首页概览</h2>

    <!-- 统计卡片 -->
    <el-row :gutter="20" class="stat-cards">
      <el-col :xs="12" :sm="6" v-for="card in statCards" :key="card.title">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-icon" :style="{ background: card.color }">
            <el-icon :size="28"><component :is="card.icon" /></el-icon>
          </div>
          <div class="stat-info">
            <div class="stat-value">{{ card.value }}</div>
            <div class="stat-label">{{ card.title }}</div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 快捷入口 -->
    <el-card shadow="hover" class="quick-entry">
      <template #header>
        <span>快捷入口</span>
      </template>
      <el-row :gutter="16">
        <el-col :xs="12" :sm="6" v-for="item in quickEntries" :key="item.title">
          <div class="entry-item" @click="$router.push(item.path)">
            <el-icon :size="32" :color="item.color"><component :is="item.icon" /></el-icon>
            <span>{{ item.title }}</span>
          </div>
        </el-col>
      </el-row>
    </el-card>

    <!-- 欢迎信息 -->
    <el-card shadow="hover">
      <template #header>
        <span>欢迎使用</span>
      </template>
      <div class="welcome">
        <p>你好，<strong>{{ authStore.userInfo?.real_name }}</strong>！欢迎回到学生成绩管理系统。</p>
        <p class="role-tag">
          当前角色：
          <el-tag :type="roleTagType">{{ roleText }}</el-tag>
        </p>
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, reactive } from 'vue'
import { useAuthStore } from '@/stores/auth'
import request from '@/utils/request'

const authStore = useAuthStore()

const stats = reactive({
  student_count: 0,
  teacher_count: 0,
  course_count: 0,
  grade_count: 0,
})

const statCards = computed(() => [
  { title: '学生总数', value: stats.student_count, icon: 'User', color: '#409eff' },
  { title: '教师总数', value: stats.teacher_count, icon: 'UserFilled', color: '#67c23a' },
  { title: '课程总数', value: stats.course_count, icon: 'Reading', color: '#e6a23c' },
  { title: '成绩记录', value: stats.grade_count, icon: 'Document', color: '#f56c6c' },
])

const quickEntries = [
  { title: '学生管理', path: '/students', icon: 'User', color: '#409eff' },
  { title: '成绩录入', path: '/grades', icon: 'Edit', color: '#67c23a' },
  { title: '数据统计', path: '/statistics', icon: 'DataAnalysis', color: '#e6a23c' },
  { title: '课程管理', path: '/courses', icon: 'Reading', color: '#f56c6c' },
]

const roleText = computed(() => {
  const map: Record<string, string> = { admin: '管理员', teacher: '教师', student: '学生' }
  return map[authStore.role] || authStore.role
})

const roleTagType = computed(() => {
  const map: Record<string, string> = { admin: 'danger', teacher: 'warning', student: 'success' }
  return (map[authStore.role] || 'info') as any
})

async function loadStats() {
  try {
    const res = await request.get('/statistics/dashboard')
    Object.assign(stats, res.data.data)
  } catch {
    // 使用默认值
  }
}

onMounted(() => loadStats())
</script>

<style scoped>
.dashboard {
  max-width: 1200px;
}
.page-title {
  font-size: 20px;
  color: #333;
  margin-bottom: 20px;
}
.stat-cards {
  margin-bottom: 20px;
}
.stat-card {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 8px;
  cursor: default;
}
.stat-icon {
  width: 56px;
  height: 56px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  flex-shrink: 0;
}
.stat-value {
  font-size: 28px;
  font-weight: 700;
  color: #333;
  line-height: 1;
}
.stat-label {
  font-size: 13px;
  color: #999;
  margin-top: 4px;
}
.quick-entry {
  margin-bottom: 20px;
}
.entry-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  padding: 20px;
  border-radius: 8px;
  cursor: pointer;
  transition: background 0.2s;
}
.entry-item:hover {
  background: #f5f7fa;
}
.entry-item span {
  font-size: 14px;
  color: #666;
}
.welcome {
  font-size: 15px;
  color: #666;
  line-height: 2;
}
.role-tag {
  margin-top: 8px;
}
</style>
