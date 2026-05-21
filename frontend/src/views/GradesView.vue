<template>
  <div class="page-container">
    <div class="page-header">
      <h2>成绩管理</h2>
      <el-button type="primary" :icon="Plus" @click="handleAdd">录入成绩</el-button>
    </div>

    <el-card shadow="never" class="search-card">
      <el-form :inline="true" :model="queryParams" size="default">
        <el-form-item label="学生">
          <el-input v-model="queryParams.student_keyword" placeholder="学号/姓名" clearable @clear="loadData" />
        </el-form-item>
        <el-form-item label="课程">
          <el-select v-model="queryParams.course_id" placeholder="选择课程" clearable filterable>
            <el-option v-for="c in courseList" :key="c.id" :label="c.course_name" :value="c.id" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" :icon="Search" @click="loadData">搜索</el-button>
          <el-button :icon="Refresh" @click="resetQuery">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card shadow="never">
      <el-table :data="tableData" v-loading="loading" stripe border>
        <el-table-column prop="student_no" label="学号" width="120" />
        <el-table-column prop="student_name" label="姓名" width="100" />
        <el-table-column prop="course_name" label="课程" min-width="130" />
        <el-table-column prop="regular_score" label="平时" width="70" align="center" />
        <el-table-column prop="midterm_score" label="期中" width="70" align="center" />
        <el-table-column prop="final_score" label="期末" width="70" align="center" />
        <el-table-column prop="total_score" label="总成绩" width="80" align="center">
          <template #default="{ row }">
            <el-tag :type="getScoreType(row.total_score)">{{ row.total_score }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="gpa" label="GPA" width="70" align="center" />
        <el-table-column prop="semester" label="学期" width="130" />
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="handleEdit(row)">编辑</el-button>
            <el-popconfirm title="确认删除该成绩？" @confirm="handleDelete(row.id)">
              <template #reference>
                <el-button type="danger" link size="small">删除</el-button>
              </template>
            </el-popconfirm>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination
          v-model:current-page="queryParams.page"
          v-model:page-size="queryParams.page_size"
          :page-sizes="[10, 20, 50]"
          :total="total"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="loadData"
          @current-change="loadData"
        />
      </div>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑成绩' : '录入成绩'" width="520px" destroy-on-close>
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="学生" prop="student_id">
          <el-select v-model="form.student_id" placeholder="选择学生" filterable :disabled="isEdit">
            <el-option v-for="s in studentList" :key="s.id" :label="`${s.student_no} - ${s.name}`" :value="s.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="课程" prop="course_id">
          <el-select v-model="form.course_id" placeholder="选择课程" filterable :disabled="isEdit">
            <el-option v-for="c in courseList" :key="c.id" :label="`${c.course_no} - ${c.course_name}`" :value="c.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="平时成绩">
          <el-input-number v-model="form.regular_score" :min="0" :max="100" />
        </el-form-item>
        <el-form-item label="期中成绩">
          <el-input-number v-model="form.midterm_score" :min="0" :max="100" />
        </el-form-item>
        <el-form-item label="期末成绩">
          <el-input-number v-model="form.final_score" :min="0" :max="100" />
        </el-form-item>
        <el-form-item label="学期">
          <el-input v-model="form.semester" placeholder="如：2024-2025-1" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="submitLoading" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { Plus, Search, Refresh } from '@element-plus/icons-vue'
import { ElMessage, type FormInstance, type FormRules } from 'element-plus'
import request from '@/utils/request'
import type { Grade, Student, Course, PageResult } from '@/types'

const loading = ref(false)
const submitLoading = ref(false)
const tableData = ref<Grade[]>([])
const studentList = ref<Student[]>([])
const courseList = ref<Course[]>([])
const total = ref(0)
const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref<number | null>(null)
const formRef = ref<FormInstance>()

const queryParams = reactive({
  student_keyword: '', course_id: null as number | null,
  page: 1, page_size: 10,
})

const form = reactive({
  student_id: null as number | null,
  course_id: null as number | null,
  regular_score: null as number | null,
  midterm_score: null as number | null,
  final_score: null as number | null,
  semester: '',
})

const rules: FormRules = {
  student_id: [{ required: true, message: '请选择学生', trigger: 'change' }],
  course_id: [{ required: true, message: '请选择课程', trigger: 'change' }],
}

function getScoreType(score: number | null) {
  if (score === null) return 'info'
  if (score >= 90) return 'success'
  if (score >= 60) return 'warning'
  return 'danger'
}

async function loadData() {
  loading.value = true
  try {
    const res = await request.get('/grades', { params: queryParams })
    const data = res.data.data as PageResult<Grade>
    tableData.value = data.items
    total.value = data.total
  } finally { loading.value = false }
}

async function loadOptions() {
  const [sRes, cRes] = await Promise.all([
    request.get('/students', { params: { page: 1, page_size: 1000 } }),
    request.get('/courses', { params: { page: 1, page_size: 1000 } }),
  ])
  studentList.value = (sRes.data.data as PageResult<Student>).items
  courseList.value = (cRes.data.data as PageResult<Course>).items
}

function resetQuery() {
  queryParams.student_keyword = ''
  queryParams.course_id = null
  queryParams.page = 1
  loadData()
}

function handleAdd() {
  isEdit.value = false; editId.value = null
  Object.assign(form, { student_id: null, course_id: null, regular_score: null, midterm_score: null, final_score: null, semester: '' })
  dialogVisible.value = true
}

function handleEdit(row: Grade) {
  isEdit.value = true; editId.value = row.id
  Object.assign(form, {
    student_id: row.student_id, course_id: row.course_id,
    regular_score: row.regular_score, midterm_score: row.midterm_score,
    final_score: row.final_score, semester: row.semester || '',
  })
  dialogVisible.value = true
}

async function handleSubmit() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (!valid) return
    submitLoading.value = true
    try {
      if (isEdit.value && editId.value) {
        await request.put(`/grades/${editId.value}`, form)
        ElMessage.success('更新成功')
      } else {
        await request.post('/grades', form)
        ElMessage.success('创建成功')
      }
      dialogVisible.value = false; loadData()
    } finally { submitLoading.value = false }
  })
}

async function handleDelete(id: number) {
  await request.delete(`/grades/${id}`)
  ElMessage.success('删除成功'); loadData()
}

onMounted(() => { loadData(); loadOptions() })
</script>

<style scoped>
.page-container { max-width: 1200px; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.page-header h2 { font-size: 20px; color: #333; margin: 0; }
.search-card { margin-bottom: 16px; }
.search-card :deep(.el-card__body) { padding-bottom: 2px; }
.pagination-wrap { display: flex; justify-content: flex-end; margin-top: 16px; }
</style>
