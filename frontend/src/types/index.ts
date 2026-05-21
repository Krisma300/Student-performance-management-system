/** 统一 API 响应类型 */
export interface ApiResponse<T = any> {
  success: boolean
  message: string
  data: T | null
}

/** 分页数据 */
export interface PageResult<T = any> {
  items: T[]
  total: number
  page: number
  page_size: number
  total_pages: number
}

/** 登录请求 */
export interface LoginRequest {
  username: string
  password: string
}

/** 登录响应 */
export interface LoginData {
  access_token: string
  token_type: string
  user_id: number
  username: string
  real_name: string
  role: string
  avatar: string | null
}

/** 用户信息 */
export interface UserInfo {
  id: number
  username: string
  real_name: string
  role: string
  avatar: string | null
  phone: string | null
  email: string | null
  status: number
  created_at: string | null
}

/** 学生 */
export interface Student {
  id: number
  student_no: string
  name: string
  gender: string | null
  age: number | null
  phone: string | null
  email: string | null
  class_id: number | null
  enrollment_date: string | null
  created_at: string | null
  class_name: string | null
}

/** 教师 */
export interface Teacher {
  id: number
  teacher_no: string
  name: string
  title: string | null
  phone: string | null
  email: string | null
  department: string | null
  created_at: string | null
}

/** 课程 */
export interface Course {
  id: number
  course_no: string
  course_name: string
  credit: number
  semester: string | null
  teacher_id: number | null
  teacher_name: string | null
  description: string | null
  created_at: string | null
}

/** 成绩 */
export interface Grade {
  id: number
  student_id: number
  course_id: number
  student_no: string | null
  student_name: string | null
  course_no: string | null
  course_name: string | null
  regular_score: number | null
  midterm_score: number | null
  final_score: number | null
  total_score: number | null
  gpa: number | null
  semester: string | null
  created_at: string | null
}
