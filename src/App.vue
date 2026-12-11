
<template>
  <div class="app">
    <aside class="sidebar">
      <h2 class="brand">Attrition<span>Predict</span></h2>

      <nav>
        <RouterLink to="/" exact-active-class="active">
          Dashboard
        </RouterLink>

        <RouterLink to="/prediction" active-class="active">
          Prediksi Karyawan
        </RouterLink>

        <RouterLink to="/about-model" active-class="active">
          Tentang Model
        </RouterLink>
      </nav>

      <div class="sidebar-footer">
        Employee Attrition Prediction
      </div>
    </aside>

    <main class="main-content">
      <header class="topbar">
        <span>{{ pageTitle }}</span>
        <span class="admin">Administrator</span>
      </header>

      <RouterView />
    </main>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, RouterLink, RouterView } from 'vue-router'

const route = useRoute()

const pageTitle = computed(() => {
  if (route.name === 'prediction') {
    return 'Prediksi Karyawan'
  }

  if (route.name === 'about-model') {
    return 'Tentang Model'
  }

  return 'Dashboard'
})
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: Arial, sans-serif;
  background: #F4F6F2;
  color: #26352F;
}

.app {
  min-height: 100vh;
  display: flex;
}

.sidebar {
  width: 245px;
  background: #FFFFFF;
  border-right: 1px solid #E1E7E3;
  padding: 30px 20px;
  display: flex;
  flex-direction: column;
  flex-shrink: 0;
}

.brand {
  color: #24594C;
  font-size: 21px;
  margin-bottom: 45px;
}

.brand span {
  font-weight: 400;
}

.sidebar nav {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.sidebar nav a {
  text-decoration: none;
  color: #858A86;
  padding: 13px 15px;
  border-radius: 8px;
  font-size: 14px;
}

.sidebar nav a.active {
  background: #EAF1ED;
  color: #24594C;
  font-weight: 600;
}

.sidebar-footer {
  margin-top: auto;
  font-size: 11px;
  color: #858A86;
}

.main-content {
  flex: 1;
  min-width: 0;
}

.topbar {
  height: 75px;
  background: #FFFFFF;
  border-bottom: 1px solid #E1E7E3;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 40px;
  font-size: 14px;
}

.admin {
  color: #24594C;
  font-weight: 600;
}

@media (max-width: 800px) {
  .sidebar {
    width: 190px;
  }
}
</style>
