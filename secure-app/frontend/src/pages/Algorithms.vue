<script setup>
import { ref } from "vue"
import api from "../api"

const algorithm = ref("bubble_sort")
const inputData = ref("64, 34, 25, 12, 22, 11, 90")
const target = ref(25)
const n = ref(10)
const result = ref(null)
const loading = ref(false)

const run = async () => {
  loading.value = true
  result.value = null

  const arr = inputData.value.split(",").map(s => parseInt(s.trim()))

  let params = {}
  if (["bubble_sort", "quick_sort"].includes(algorithm.value)) {
    params = { arr }
  } else if (["binary_search", "linear_search"].includes(algorithm.value)) {
    params = { arr: arr.sort((a, b) => a - b), target: target.value }
  } else if (algorithm.value === "stack") {
    params = { ops: arr.map(v => ({ action: "push", value: v })).concat([{ action: "pop" }]) }
  } else if (algorithm.value === "queue") {
    params = { ops: arr.map(v => ({ action: "enqueue", value: v })).concat([{ action: "dequeue" }]) }
  } else if (algorithm.value === "fibonacci") {
    params = { n: n.value }
  } else if (algorithm.value === "factorial") {
    params = { n: n.value }
  }

  try {
    const res = await api.post("algorithms/", { algorithm: algorithm.value, params })
    result.value = res.data.result
  } catch (err) {
    result.value = { error: err.message }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div>
    <h1>DS Algorithms</h1>

    <label>Algorithm:</label>
    <select v-model="algorithm">
      <option value="bubble_sort">Bubble Sort</option>
      <option value="quick_sort">Quick Sort</option>
      <option value="binary_search">Binary Search</option>
      <option value="linear_search">Linear Search</option>
      <option value="stack">Stack Demo</option>
      <option value="queue">Queue Demo</option>
      <option value="fibonacci">Fibonacci</option>
      <option value="factorial">Factorial</option>
    </select>

    <br /><br />

    <label>Input (comma separated):</label>
    <input v-model="inputData" style="width: 300px;" />

    <div v-if="['binary_search','linear_search'].includes(algorithm)">
      <label>Target:</label>
      <input v-model.number="target" type="number" />
    </div>

    <div v-if="['fibonacci','factorial'].includes(algorithm)">
      <label>N:</label>
      <input v-model.number="n" type="number" />
    </div>

    <br />
    <button @click="run">Run</button>

    <p v-if="loading">Running...</p>

    <pre v-if="result">{{ JSON.stringify(result, null, 2) }}</pre>
  </div>
</template>