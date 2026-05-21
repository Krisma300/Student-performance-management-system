import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes: RouteRecordRaw[] = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/LoginView.vue'),
    meta: { title: '登录', requiresAuth: false },
  },
  {
    path: '/',
    component: () => import('@/layouts/MainLayout.vue'),
    redirect: '/dashboard',
    meta: { requiresAuth: true },
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/DashboardView.vue'),
        meta: { title: '首页', icon: 'Odometer' },
      },
      {
        path: 'students',
        name: 'Students',
        component: () => import('@/views/StudentsView.vue'),
        meta: { title: '学生管理', icon: 'User' },
      },
      {
        path: 'teachers',
        name: 'Teachers',
        component: () => import('@/views/TeachersView.vue'),
        meta: { title: '教师管理', icon: 'UserFilled' },
      },
      {
        path: 'courses',
        name: 'Courses',
        component: () => import('@/views/CoursesView.vue'),
        meta: { title: '课程管理', icon: 'Reading' },
      },
      {
        path: 'grades',
        name: 'Grades',
        component: () => import('@/views/GradesView.vue'),
        meta: { title: '成绩管理', icon: 'Document' },
      },
      {
        path: 'statistics',
        name: 'Statistics',
        component: () => import('@/views/StatisticsView.vue'),
        meta: { title: '数据统计', icon: 'DataAnalysis' },
      },
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('@/views/ProfileView.vue'),
        meta: { title: '个人中心', icon: 'Setting' },
      },
    ],
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('@/views/NotFoundView.vue'),
    meta: { title: '404' },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

// 路由守卫
router.beforeEach(async (to, _from, next) => {
  document.title = `${to.meta.title || '页面'} - 学生成绩管理系统`

  const authStore = useAuthStore()

  if (to.meta.requiresAuth === false) {
    // 不需要认证的页面
    if (authStore.isLoggedIn && to.path === '/login') {
      next('/')
    } else {
      next()
    }
    return
  }

  // 需要认证的页面
  if (!authStore.isLoggedIn) {
    next('/login')
    return
  }

  // 首次加载时验证 Token
  if (!authStore.userInfo) {
    const valid = await authStore.checkAuth()
    if (!valid) {
      next('/login')
      return
    }
  }

  next()
})

export default router
