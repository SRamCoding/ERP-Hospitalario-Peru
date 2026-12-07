<!-- frontend/pages/app/index.vue -->
<template>
  <SMedicoPanel v-if="authStore.user?.role === 'medico'" />
  <SEnfermeriaPanel v-else-if="authStore.user?.role === 'enfermera'" />
  <SCajaPanel v-else-if="authStore.user?.role === 'cajero'" />
  <SFarmaciaPanel v-else-if="authStore.user?.role === 'farmaceutico'" />
  <SLaboratorioPanel v-else-if="authStore.user?.role === 'laboratorista'" />
  <SArchivoPanel v-else-if="authStore.user?.role === 'archivo'" />
  <SImagenologiaPanel v-else-if="authStore.user?.role === 'imagenologo'" />
  <DashboardGeneral v-else />
</template>

<script setup lang="ts">
definePageMeta({ layout: 'app', middleware: ['auth'] })

const authStore = useAuthStore()
</script>
