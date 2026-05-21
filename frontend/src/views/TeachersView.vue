<template>
  <div class="page-container">
    <div class="page-header">
      <h2>教师管理</h2>
      <el-button type="primary" :icon="Plus" @click="handleAdd">新增教师</el-button>
    </div>

    <el-card shadow="never" class="search-card">
      <el-form :inline="true" :model="queryParams" size="default">
        <el-form-item label="关键词">
          <el-input v-model="queryParams.keyword" placeholder="工号/姓名" clearable @clear="loadData" @keyup.enter="loadData" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" :icon="Search" @click="loadData">搜索</el-button>
          <el-button :icon="Refresh" @click="resetQuery">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card shadow="never">
      <el-table :data="tableData" v-loading="loading" stripe border>
        <el-table-column prop="teacher_no" label="工号" width="120" />
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="title" label="职称" width="100" />
        <el-table-column prop="phone" label="手机号" width="140" />
        <el-table-column prop="email" label="邮箱" min-width="180" />
        <el-table-column prop="department" label="所属学院" min-width="150" />
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="handleEdit(row)">编辑</el-button>
            <el-popconfirm title="确认删除该教师？" @confirm="handleDelete(row.id)">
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

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑教师' : '新增教师'" width="520px" destroy-on-close>
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="工号" prop="teacher_no">
          <el-input v-model="form.teacher_no" :disabled="isEdit" />
        </el-form-item>
        <el-form-item label="姓名" prop="name">
          <el-input v-model="form.name" />
        </el-form-item>
        <el-form-item label="职称">
          <el-select v-model="form.title" placeholder="选择职称" clearable>
            <el-option label="教授" value="教授" />
            <el-option label="副教授" value="副教授" />
            <el-option label="讲师" value="讲师" />
            <el-option label="助教" value="助教" />
          </el-select>
        </el-form-item>
        <el-form-item label="手机号">
          <el-input v-model="form.phone" />
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input v-model="form.email" />
        </el-form-item>
        <el-form-item label="所属学院">
          <el-input v-model="form.department" />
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
import type { Teacher, PageResult } from '@/types'

const loading = ref(false)
const submitLoading = ref(false)
const tableData = ref<Teacher[]>([])
const total = ref(0)
const dialogVisible = ref(false)
const isEdit = ref(false)
const editId = ref<number | null>(null)
const formRef = ref<FormInstance>()

const queryParams = reactive({ keyword: '', page: 1, page_size: 10 })

const form = reactive({
  teacher_no: '', name: '', title: '', phone: '', email: '', department: '',
})

const rules: FormRules = {
  teacher_no: [{ required: true, message: '请输入工号', trigger: 'blur' }],
  name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
}

async function loadData() {
  loading.value = true
  try {
    const res = await request.get('/teachers', { params: queryParams })
    const data = res.data.data as PageResult<Teacher>
    tableData.value = data.items
    total.value = data.total
  } finally { loading.value = false }
}

function resetQuery() { queryParams.keyword = ''; queryParams.page = 1; loadData() }

function handleAdd() {
  isEdit.value = false; editId.value = null
  Object.assign(form, { teacher_no: '', name: '', title: '', phone: '', email: '', department: '' })
  dialogVisible.value = true
}

function handleEdit(row: Teacher) {
  isEdit.value = true; editId.value = row.id
  Object.assign(form, { teacher_no: row.teacher_no, name: row.name, title: row.title || '', phone: row.phone || '', email: row.email || '', department: row.department || '' })
  dialogVisible.value = true
}

async function handleSubmit() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (!valid) return
    submitLoading.value = true
    try {
      if (isEdit.value && editId.value) {
        await request.put(`/teachers/${editId.value}`, form)
        ElMessage.success('更新成功')
      } else {
        await request.post('/teachers', form)
        ElMessage.success('创建成功')
      }
      dialogVisible.value = false; loadData()
    } finally { submitLoading.value = false }
  })
}

async function handleDelete(id: number) {
  await request.delete(`/teachers/${id}`)
  ElMessage.success('删除成功'); loadData()
}

onMounted(() => loadData())
</script>

<style scoped>
.page-container { max-width: 1200px; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.page-header h2 { font-size: 20px; color: #333; margin: 0; }
.search-card { margin-bottom: 16px; }
.search-card :deep(.el-card__body) { padding-bottom: 2px; }
.pagination-wrap { display: flex; justify-content: flex-end; margin-top: 16px; }
</style>
