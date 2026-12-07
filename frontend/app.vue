<!-- app.vue -->
<template>
  <UApp>
    <NuxtLayout>
      <NuxtPage />
    </NuxtLayout>
    <!-- Diálogo de confirmación propio (ver composables/useConfirmar.ts). -->
    <AppConfirmDialog />
  </UApp>
</template>