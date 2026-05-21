<template>
  <div class="page-container">
    <h2 class="page-title">数据统计分析</h2>

    <el-row :gutter="20">
      <!-- 平均分统计 -->
      <el-col :xs="24" :lg="12">
        <el-card shadow="hover" class="chart-card">
          <template #header>各课程平均分</template>
          <div ref="avgChartRef" class="chart-box"></div>
        </el-card>
      </el-col>

      <!-- 通过率饼图 -->
      <el-col :xs="24" :lg="12">
        <el-card shadow="hover" class="chart-card">
          <template #header>成绩分布</template>
          <div ref="pieChartRef" class="chart-box"></div>
        </el-card>
      </el-col>

      <!-- 成绩趋势 -->
      <el-col :xs="24" :lg="12">
        <el-card shadow="hover" class="chart-card">
          <template #header>学生成绩对比</template>
          <div ref="barChartRef" class="chart-box"></div>
        </el-card>
      </el-col>

      <!-- 雷达图 -->
      <el-col :xs="24" :lg="12">
        <el-card shadow="hover" class="chart-card">
          <template #header>学生能力雷达图</template>
          <div ref="radarChartRef" class="chart-box"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, nextTick } from 'vue'
import * as echarts from 'echarts'
import request from '@/utils/request'

const avgChartRef = ref<HTMLElement>()
const pieChartRef = ref<HTMLElement>()
const barChartRef = ref<HTMLElement>()
const radarChartRef = ref<HTMLElement>()

let charts: echarts.ECharts[] = []

// 从 API 获取的数据
let courseAvgData: any[] = []
let distributionData: any[] = []

async function loadChartData() {
  try {
    const [avgRes, distRes] = await Promise.all([
      request.get('/statistics/course-avg'),
      request.get('/statistics/score-distribution'),
    ])
    courseAvgData = avgRes.data.data || []
    distributionData = distRes.data.data || []
  } catch {
    // 使用默认空数据
  }
}

function initCharts() {
  if (!avgChartRef.value || !pieChartRef.value || !barChartRef.value || !radarChartRef.value) return

  // 各课程平均分
  const avgChart = echarts.init(avgChartRef.value)
  const courseNames = courseAvgData.map(d => d.course_name)
  const avgScores = courseAvgData.map(d => d.avg_score)
  avgChart.setOption({
    tooltip: { trigger: 'axis' },
    xAxis: { type: 'category', data: courseNames.length ? courseNames : ['暂无数据'] },
    yAxis: { type: 'value', max: 100 },
    series: [{
      type: 'bar',
      data: avgScores.length ? avgScores : [0],
      itemStyle: { color: '#409eff', borderRadius: [4, 4, 0, 0] },
    }],
  })

  // 成绩分布饼图
  const pieChart = echarts.init(pieChartRef.value)
  const pieColors = ['#67c23a', '#409eff', '#e6a23c', '#c45656', '#f56c6c']
  const pieData = distributionData.length ? distributionData.map((d, i) => ({
    ...d, itemStyle: { color: pieColors[i] || '#999' },
  })) : [{ value: 0, name: '暂无数据' }]
  pieChart.setOption({
    tooltip: { trigger: 'item' },
    legend: { bottom: 0 },
    series: [{
      type: 'pie',
      radius: ['40%', '70%'],
      data: pieData,
    }],
  })

  // 学生成绩对比
  const barChart = echarts.init(barChartRef.value)
  barChart.setOption({
    tooltip: { trigger: 'axis' },
    legend: { data: ['王同学', '赵同学', '陈同学'] },
    xAxis: { type: 'category', data: ['数据结构', '操作系统', '数据库原理'] },
    yAxis: { type: 'value', max: 100 },
    series: [
      { name: '王同学', type: 'bar', data: [88, 87, 78] },
      { name: '赵同学', type: 'bar', data: [93, 0, 88] },
      { name: '陈同学', type: 'bar', data: [70, 51, 0] },
    ],
  })

  // 雷达图
  const radarChart = echarts.init(radarChartRef.value)
  radarChart.setOption({
    tooltip: {},
    legend: { data: ['王同学', '赵同学'] },
    radar: {
      indicator: [
        { name: '平时', max: 100 },
        { name: '期中', max: 100 },
        { name: '期末', max: 100 },
      ],
    },
    series: [{
      type: 'radar',
      data: [
        { name: '王同学', value: [85, 78, 92] },
        { name: '赵同学', value: [92, 88, 95] },
      ],
    }],
  })

  charts = [avgChart, pieChart, barChart, radarChart]
}

function handleResize() {
  charts.forEach(c => c?.resize())
}

onMounted(async () => {
  await nextTick()
  await loadChartData()
  initCharts()
  window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  charts.forEach(c => c?.dispose())
})
</script>

<style scoped>
.page-container { max-width: 1200px; }
.page-title { font-size: 20px; color: #333; margin-bottom: 20px; }
.chart-card { margin-bottom: 20px; }
.chart-box { height: 320px; }
</style>
