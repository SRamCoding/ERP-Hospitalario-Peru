<script setup lang="ts">
definePageMeta({ layout: 'sigarh', title: 'Editar Tarifa' })
const route = useRoute()
</script>
<template>
  <TarifaForm :id="String(route.params.id)" />
</template>
