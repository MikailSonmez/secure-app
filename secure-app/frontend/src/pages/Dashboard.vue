<script setup>
import { onMounted, ref } from "vue"
import api from "../api"

const docs = ref([])
const title = ref("")
const editId = ref(null)
const editTitle = ref("")
const loading = ref(false)

const fetchData = async () => {
  loading.value = true
  try {
    const res = await api.get("documents/")
    docs.value = res.data
  } catch (err) {
    console.log("GET ERROR:", err)
  } finally {
    loading.value = false
  }
}

const addDoc = async () => {
  if (!title.value) return
  await api.post("documents/", { title: title.value })
  title.value = ""
  fetchData()
}

const deleteDoc = async (id) => {
  await api.delete(`documents/${id}/`)
  docs.value = docs.value.filter(d => d.id !== id)
}

const startEdit = (doc) => {
  editId.value = doc.id
  editTitle.value = doc.title
}

const updateDoc = async () => {
  await api.put(`documents/${editId.value}/`, { title: editTitle.value })
  editId.value = null
  editTitle.value = ""
  fetchData()
}

onMounted(fetchData)
</script>

<template>
  <div>
    <h1>Full Stack System</h1>

    <button @click="$router.push('/algorithms')" style="margin-bottom:10px; background:green; color:white; padding:5px 10px;">Go to Algorithms</button>

    <input v-model="title" placeholder="New document" />
    <button @click="addDoc">Add</button>

    <hr />

    <p v-if="loading">Loading...</p>
    <p v-if="!loading && docs.length === 0">No data</p>

    <div v-if="editId">
      <input v-model="editTitle" />
      <button @click="updateDoc">Save</button>
    </div>

    <ul>
      <li v-for="d in docs" :key="d.id">
        {{ d.title }}
        <button @click="startEdit(d)">Edit</button>
        <button @click="deleteDoc(d.id)">Delete</button>
      </li>
    </ul>
  </div>
</template>