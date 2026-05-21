<template>
  <div class="page-container">
    <div class="page-header">
      <h2>课程管理</h2>
      <el-button type="primary" :icon="Plus" @click="handleAdd">新增课程</el-button>
    </div>

    <el-card shadow="never">
      <el-table :data="tableData" v-loading="loading" stripe border>
        <el-table-column prop="course_no" label="课程编号" width="120" />
        <el-table-column prop="course_name" label="课程名称" min-width="150" />
        <el-table-column prop="credit" label="学分" width="70" align="center" />
        <el-table-column prop="semester" label="学期" width="150" />
        <el-table-column prop="teacher_name" label="任课教师" width="120" />
        <el-table-column prop="description" label="描述" min-width="200" show-overflow-tooltip />
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="handleEdit(row)">编辑</el-button>
            <el-popconfirm title="确认删除该课程？" @confirm="handleDelete(row.id)">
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

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑课程' : '新增课程'" width="520px" destroy-on-close>
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="课程编号" prop="course_no">
          <el-input v-model="form.course_no" :disabled="isEdit" />
        </el-form-item>
        <el-form-item label="课程名称" prop="course_name">
          <el-input v-model="form.course_name" />
        </el-form-item>
        <el-form-item label="学分" prop="credit">
          <el-input-number v-model="form.credit" :min="0" :max="20" :step="0.5" />
        </el-form-item>
        <el-form-item label="学期">
          <el-input v-model="form.semester" placeholder="如：2024-2025-1" />
        </el-form-item>
        <el-form-item label="任课教师">
          <el-select v-model="form.teacher_id" placeholder="选择教师" clearable filterable>
            <el-option v-for="t in teacherList" :key="t.id" :label="t.name" :value="t.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="form.description" type="textarea" :rows="3" />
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
import { Plus } from '@element-plus/icons-vue'
import { ElMessage, type FormInstance, type FormRules } from 'element-plus'
import request from '@/utils/request'
import type { Course, Teacher, PageResult } from '@/types'

const loading = ref(false)
const submitLoading = ref(false)
const tableData = ref<Course[]>([])
const teacherList = ref<Teacher[]>([])
const total = ref(0)
const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref<number | null>(null)
const formRef = ref<FormInstance>()

const queryParams = reactive({ page: 1, page_size: 10 })

const form = reactive({
  course_no: '', course_name: '', credit: 3, semester: '',
  teacher_id: null as number | null, description: '',
})

const rules: FormRules = {
  course_no: [{ required: true, message: '请输入课程编号', trigger: 'blur' }],
  course_name: [{ required: true, message: '请输入课程名称', trigger: 'blur' }],
  credit: [{ required: true, message: '请输入学分', trigger: 'blur' }],
}

async function loadData() {
  loading.value = true
  try {
    const res = await request.get('/courses', { params: queryParams })
    const data = res.data.data as PageResult<Course>
    tableData.value = data.items
    total.value = data.total
  } finally { loading.value = false }
}

async function loadTeachers() {
  const res = await request.get('/teachers', { params: { page: 1, page_size: 100 } })
  teacherList.value = (res.data.data as PageResult<Teacher>).items
}

function handleAdd() {
  isEdit.value = false; editId.value = null
  Object.assign(form, { course_no: '', course_name: '', credit: 3, semester: '', teacher_id: null, description: '' })
  dialogVisible.value = true
}

function handleEdit(row: Course) {
  isEdit.value = true; editId.value = row.id
  Object.assign(form, { course_no: row.course_no, course_name: row.course_name, credit: row.credit, semester: row.semester || '', teacher_id: row.teacher_id, description: row.description || '' })
  dialogVisible.value = true
}

async function handleSubmit() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (!valid) return
    submitLoading.value = true
    try {
      if (isEdit.value && editId.value) {
        await request.put(`/courses/${editId.value}`, form)
        ElMessage.success('更新成功')
      } else {
        await request.post('/courses', form)
        ElMessage.success('创建成功')
      }
      dialogVisible.value = false; loadData()
    } finally { submitLoading.value = false }
  })
}

async function handleDelete(id: number) {
  await request.delete(`/courses/${id}`)
  ElMessage.success('删除成功'); loadData()
}

onMounted(() => { loadData(); loadTeachers() })
</script>

<style scoped>
.page-container { max-width: 1200px; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.page-header h2 { font-size: 20px; color: #333; margin: 0; }
.pagination-wrap { display: flex; justify-content: flex-end; margin-top: 16px; }
</style>
