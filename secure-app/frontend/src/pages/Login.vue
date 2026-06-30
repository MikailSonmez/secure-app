<script setup>
import { ref } from "vue"
import axios from "axios"

const username = ref("")
const password = ref("")

const login = async () => {
  try {
    const res = await axios.post("/api/token/", {
      username: username.value,
      password: password.value
    })

    localStorage.setItem("token", res.data.access)
    localStorage.setItem("refresh", res.data.refresh)

    window.location.href = "/dashboard"
  } catch (err) {
    alert("Login failed")
    console.log(err)
  }
}

const logout = () => {
  localStorage.removeItem("token")
  localStorage.removeItem("refresh")
  window.location.href = "/login"
}
</script>

<template>
  <div>
    <h2>Login</h2>

    <input v-model="username" placeholder="Username" />
    <input v-model="password" type="password" placeholder="Password" />

    <button @click="login">Login</button>
    <button @click="logout">Logout</button>
  </div>
</template>