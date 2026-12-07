<script setup lang="ts">
const items = [
  { name: 'Inicio', icon: 'i-heroicons-home' }, { name: 'Hospitales', icon: 'i-heroicons-building-office-2' },
  { name: 'Módulos', icon: 'i-heroicons-cube' }, { name: 'Usuarios', icon: 'i-heroicons-user' },
  { name: 'Permisos', icon: 'i-heroicons-shield-check' }, { name: 'Reportes', icon: 'i-heroicons-chart-bar' },
]
const metrics = [{name:'Hospitales', value:'12', icon:'i-heroicons-building-office-2'}, {name:'Módulos', value:'28', icon:'i-heroicons-cube'}, {name:'Usuarios', value:'156', icon:'i-heroicons-users'}, {name:'Permisos', value:'24', icon:'i-heroicons-shield-check'}]
</script>
<template>
  <section class="central-identity" aria-labelledby="central-heading">
    <div class="brand"><span class="medical-cross" aria-hidden="true" /><div>ERP Hospitalario<small>Administración central</small></div></div>
    <div class="dots" aria-hidden="true" />
    <div class="dashboard-art" role="img" aria-label="Ilustración del panel de administración hospitalaria con datos de ejemplo">
      <div class="dashboard" aria-hidden="true">
        <div class="dashboard-header"><span class="mini-cross">✚</span><b>ERP Hospitalario</b><span class="avatar"><UIcon name="i-heroicons-user" /></span><div class="user-lines"><i /><i /></div></div>
        <div class="dashboard-body"><aside><div v-for="(item,index) in items" :key="item.name" :class="{selected:index===0}"><UIcon :name="item.icon" /><span>{{ item.name }}</span></div></aside><div class="dashboard-main"><h3>Red hospitalaria</h3><div class="metrics"><div v-for="metric in metrics" :key="metric.name"><UIcon :name="metric.icon" /><b>{{ metric.value }}</b><span>{{ metric.name }}</span></div></div><div class="activity"><div class="activity-list"><b>Actividad reciente</b><div v-for="n in 3" :key="n" class="activity-row"><em /><span><i /><i /></span></div></div><div class="chart"><i v-for="height in [32,45,61,48,73]" :key="height" :style="{height:height+'%'}" /></div></div></div></div>
      </div>
    </div>
    <div class="identity-copy"><h1 id="central-heading">Administra tu red<br />hospitalaria en un solo lugar</h1><span class="accent-line" /><p>Gestiona hospitales, módulos, usuarios<br class="desktop-break" /> y permisos desde el panel central.</p></div>
  </section>
</template>
<style scoped>
.central-identity { position:relative; isolation:isolate; display:flex; flex-direction:column; justify-content:space-between; gap:24px; min-width:0; min-height:0; overflow:hidden; padding:clamp(28px,5vh,56px) 8% clamp(28px,5vh,56px) 10.5%; background:linear-gradient(150deg,#00b8c9 0%,#00a8bc 62%,#00adbf 100%); color:#fff; }
.central-identity::before,.central-identity::after { content:''; position:absolute; z-index:-1; border:60px solid #ffffff13; border-radius:50%; width:390px; height:510px; top:20%; left:-260px; }
.central-identity::after { width:380px; height:400px; left:auto; top:auto; right:-230px; bottom:-270px; border-width:70px; }
.brand { display:flex; align-items:center; gap:20px; font-size:clamp(22px,1.8vw,32px); font-weight:600; line-height:1.25; letter-spacing:-.02em; white-space:nowrap; }
.brand small { display:block; color:#8ce4ea; font-weight:400; font-size:clamp(13px,1vw,17px); letter-spacing:0; margin-top:4px; }
.medical-cross { position:relative; width:56px; height:56px; flex:none; }
.medical-cross::before,.medical-cross::after { content:''; position:absolute; background:#fff; border-radius:13px; width:19px; height:56px; left:18.5px; }
.medical-cross::after { transform:rotate(90deg); opacity:.9; }
.dots { position:absolute; top:12%; right:6%; width:100px; height:100px; opacity:.35; background:radial-gradient(circle,#e0ffff 2px,transparent 3px) 0 0/21px 21px; z-index:-1; }
.dashboard-art { width:100%; max-width:560px; margin:0 auto; padding:17px; border:1px solid #d8ffff; border-radius:22px; background:linear-gradient(130deg,#ffffff88,#c2f8fc66); transform:perspective(1400px) rotateY(9deg) rotateZ(.1deg); box-shadow:0 35px 45px #00738a26; }
.dashboard { background:linear-gradient(120deg,#fff,#f3f9fc); border-radius:6px; color:#11315a; padding:15px 11px 18px; overflow:hidden; }
.dashboard-header { display:flex; align-items:center; gap:9px; height:36px; padding:0 6px 12px; font-size:10px; }
.mini-cross { font-size:27px; color:#00b2c7; line-height:1; }.avatar { margin-left:auto; display:grid; place-items:center; background:#d4e5ef; color:#678fa9; width:23px; height:23px; border-radius:50%; }.avatar .iconify { width:15px; height:15px; }
.user-lines { width:54px; }.user-lines i { display:block; height:4px; margin:4px 0; background:#cedfea; border-radius:3px; }.user-lines i:last-child { width:65%; }
.dashboard-body { display:flex; gap:10px; } aside { width:25%; flex:none; padding-top:10px; } aside > div { display:flex; align-items:center; gap:10px; padding:9px; color:#6d89a7; font-size:8px; border-radius:4px; } aside .iconify { width:15px; height:15px; flex:none; } aside .selected { color:#00a6bf; background:#dff8fb; }
.dashboard-main { flex:1; min-width:0; padding:14px 10px 7px; background:white; border-radius:7px; } h3 { font-size:13px; margin:0 0 16px; font-weight:600; }
.metrics { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:9px; }.metrics > div { padding:12px 10px; border:1px solid #e9f0f5; border-radius:7px; box-shadow:0 2px 4px #17395405; }.metrics .iconify { display:block; width:23px; height:23px; color:#00adc3; margin-bottom:8px; }.metrics b { display:block; font-size:16px; line-height:1.2; }.metrics span:not(.iconify) { display:block; font-size:7px; color:#6b85a5; margin-top:5px; }
.activity { display:grid; grid-template-columns:1.5fr 1fr; gap:12px; margin-top:13px; }.activity-list,.chart { border:1px solid #e7eff4; border-radius:7px; padding:12px; }.activity-list > b { display:block; font-size:8px; margin-bottom:12px; }.activity-row { display:flex; gap:8px; margin-top:9px; align-items:start; }.activity-row em { width:8px; height:8px; background:#00b4c8; border-radius:50%; flex:none; }.activity-row:last-child em { background:#4dd9a5; }.activity-row > span { flex:1; }.activity-row i { display:block; height:4px; border-radius:3px; background:#d2e3ee; margin:0 0 4px; }.activity-row i:last-child { width:65%; }.activity-row:nth-child(3) i:first-child { width:90%; }
.chart { display:flex; gap:8px; align-items:end; padding:14px 12px; background:linear-gradient(#f5f9fc,white); min-height:104px; }.chart i { flex:1; background:#b6edf8; border-radius:3px; }.chart i:nth-last-child(-n+2) { background:#43c5d7; }
.identity-copy h1 { font-size:clamp(22px,1.9vw,32px); line-height:1.2; font-weight:600; letter-spacing:-.025em; margin:0; }.accent-line { display:block; width:40px; height:4px; border-radius:4px; background:#29d7df; margin:16px 0 11px; }.identity-copy p { font-size:clamp(14px,1.1vw,17px); line-height:1.5; font-weight:400; margin:0; }
@media(min-width:1025px) and (max-width:1200px) { .brand { gap:16px; font-size:25px; }.medical-cross { transform:scale(.8); margin-left:-7px; margin-right:-7px; }.dashboard-art { padding:10px; }.dashboard { padding:10px 6px; }.metrics { gap:5px; }.metrics > div { padding:9px 5px; }.dashboard-main { padding:10px 5px; } aside > div { gap:5px; padding:8px 3px; font-size:6px; }.activity { gap:6px; }.activity-list,.chart { padding:8px; }.brand small { font-size:14px; } }
@media(max-width:1024px) { .central-identity { min-height:0; padding:24px; gap:0; flex:none; }.brand { font-size:25px; gap:14px; }.brand small { font-size:13px; }.medical-cross { width:42px; height:42px; }.medical-cross::before,.medical-cross::after { width:15px; height:42px; left:14px; border-radius:8px; }.dashboard-art,.identity-copy { display:none; }.identity-copy h1 { font-size:24px; }.identity-copy p { font-size:13px; }.accent-line { margin:14px 0 10px; height:3px; }.desktop-break { display:none; } }
@media (min-width:1025px) and (max-height:800px) {
  .central-identity { gap:20px; padding-top:28px; padding-bottom:28px; }
  .dashboard-art { max-width:480px; padding:12px; }
  .identity-copy h1 { font-size:clamp(25px,2.1vw,34px); }
  .identity-copy p { font-size:clamp(15px,1.2vw,19px); }
  .accent-line { margin:14px 0 10px; }
}
@media (max-width:480px) {
  .central-identity { padding:20px 24px; }
  .brand { font-size:22px; white-space:normal; }
}
</style>
