<template>
  <div class="lab-container">
    <!-- Header -->
    <div class="page-header">
      <div class="header-left">
        <div class="header-icon" style="background: var(--teal-soft)">
          <UIcon name="i-heroicons-photo" class="w-5 h-5" style="color: var(--teal)" />
        </div>
        <h1 class="page-title">{{ titles[mode] }}</h1>
      </div>
      <div class="header-actions">
        <button class="btn-secondary btn-sm" @click="load">
          <UIcon name="i-heroicons-arrow-path" class="w-4 h-4" />
          Actualizar
        </button>
        <button class="btn-secondary btn-sm" @click="download('/reportes/movimientos.csv', 'imagenologia.csv')">
          <UIcon name="i-heroicons-document-arrow-down" class="w-4 h-4" />
          Exportar CSV
        </button>
        <button v-if="mode==='atenciones' || mode==='hospitalizados'" class="btn-primary" @click="newRecord">
          <UIcon name="i-heroicons-plus" class="w-4 h-4" />
          Agregar
        </button>
      </div>
    </div>

    <!-- Messages -->
    <div v-if="error" class="error-banner">
      <UIcon name="i-heroicons-exclamation-triangle" class="w-4 h-4 shrink-0" />
      {{ error }}
    </div>
    <div v-if="notice" class="success-banner">
      <UIcon name="i-heroicons-check-circle" class="w-4 h-4 shrink-0" />
      {{ notice }}
    </div>

    <!-- Indicadores del flujo -->
    <div v-if="mode==='atenciones'" class="kpi-strip">
      <button type="button" class="kpi kpi--pendiente" @click="scrollToWorklist">
        <UIcon name="i-heroicons-inbox-arrow-down" class="kpi-icon" />
        <span class="kpi-value">{{ stats.pendiente }}</span>
        <span class="kpi-label">Órdenes por atender</span>
      </button>
      <button v-for="s in states.filter(x => x !== 'anulado')" :key="s" type="button" class="kpi" :class="'kpi--' + s" @click="quickState(s)">
        <UIcon :name="stateMeta[s].icon" class="kpi-icon" />
        <span class="kpi-value">{{ stats[s] }}</span>
        <span class="kpi-label">{{ stateMeta[s].plural }}</span>
      </button>
    </div>

    <!-- Bandeja de trabajo: órdenes que llegan de Consulta Externa / Emergencia / Hospitalización -->
    <section v-if="mode==='atenciones'" ref="worklistRef" class="panel worklist-panel">
      <div class="results-header">
        <div>
          <h2 class="results-title">Órdenes por atender · {{ pendingTotal }}</h2>
          <p class="field-hint">Solicitudes de estudio aún sin agendar. Al agendar se crea el movimiento de imagenología.</p>
        </div>
        <button class="btn-secondary btn-sm" :disabled="worklistLoading" @click="loadWorklist">
          <UIcon name="i-heroicons-arrow-path" class="w-4 h-4" :class="{ 'animate-spin': worklistLoading }" />
          Actualizar
        </button>
      </div>
      <div v-if="!pendingOrders.length && !worklistLoading" class="worklist-empty">
        <UIcon name="i-heroicons-check-circle" class="w-6 h-6" />
        No hay órdenes pendientes.
      </div>
      <div v-else class="worklist-grid">
        <article v-for="o in pendingOrders" :key="o.id" class="order-card">
          <header class="order-card-head">
            <div class="patient-avatar" :style="{ background: getColorPaciente(o.paciente) }">
              <span>{{ getInitials(o.paciente) }}</span>
            </div>
            <div class="order-card-who">
              <strong>{{ o.paciente }}</strong>
              <span>DNI {{ o.dni || '—' }} · HC {{ o.historia || '—' }}</span>
            </div>
            <span class="order-origin">{{ serviceLabel(o.tipo_servicio) }}</span>
          </header>
          <div class="order-studies">
            <span v-for="e in o.estudios" :key="e.nombre" class="study-chip">
              <span class="study-modality">{{ e.modalidad }}</span>{{ e.nombre }}
            </span>
          </div>
          <p v-if="o.indicacion_clinica" class="order-indication">{{ o.indicacion_clinica }}</p>
          <footer class="order-card-foot">
            <div class="order-meta">
              <span><UIcon name="i-heroicons-user" class="w-3.5 h-3.5" /> {{ o.medico || '—' }}</span>
              <span><UIcon name="i-heroicons-calendar" class="w-3.5 h-3.5" /> {{ fmtDateTime(o.created_at) }} · {{ o.numero_orden }}</span>
            </div>
            <button class="btn-primary btn-sm" :disabled="busy" @click="attend(o)">
              <UIcon name="i-heroicons-calendar-days" class="w-4 h-4" />
              Agendar
            </button>
          </footer>
        </article>
      </div>
      <button v-if="pendingOrders.length < pendingTotal" class="btn-secondary btn-sm worklist-more" :disabled="worklistLoading" @click="loadWorklist(true)">
        Ver más órdenes
      </button>
    </section>

    <!-- Barra rápida de estados + filtros plegables -->
    <div class="quick-bar">
      <div class="state-chips">
        <button type="button" class="state-chip" :class="{ 'state-chip--active': !filter.estado }" @click="quickState('')">Todos</button>
        <button v-for="s in states" :key="s" type="button" class="state-chip" :class="['state-chip--' + s, { 'state-chip--active': filter.estado === s }]" @click="quickState(s)">
          {{ stateMeta[s].label }}
        </button>
      </div>
      <button type="button" class="btn-secondary btn-sm" @click="showFilters = !showFilters">
        <UIcon name="i-heroicons-adjustments-horizontal" class="w-4 h-4" />
        {{ showFilters ? 'Ocultar filtros' : 'Más filtros' }}
        <span v-if="activeFilterCount" class="filter-count">{{ activeFilterCount }}</span>
      </button>
    </div>

    <!-- Search Panel -->
    <section v-show="showFilters" class="panel search-panel">
      <form class="search-form" @submit.prevent="search">
        <div class="search-grid">
          <div class="search-field" v-for="f in searchFields" :key="f.key">
            <label class="form-label">{{ f.label }}</label>
            <input
              v-model="filter[f.key]"
              :type="f.key === 'fecha' ? 'date' : 'text'"
              class="input-clinical"
              maxlength="100"
            />
          </div>
          <div class="search-field">
            <label class="form-label">Estado</label>
            <select v-model="filter.estado" class="input-clinical">
              <option value="">Todos</option>
              <option v-for="s in states" :key="s" :value="s">{{ stateMeta[s].label }}</option>
            </select>
          </div>
          <div class="search-field search-types">
            <label class="form-label">Tipo de servicio</label>
            <div class="types-group">
              <label v-for="t in serviceTypes" :key="t.value" class="type-label">
                <input v-model="filter.tipos" type="checkbox" :value="t.value" />
                {{ t.label }}
              </label>
            </div>
          </div>
        </div>
        <div class="search-actions">
          <button type="button" class="btn-secondary" @click="clearFilter">
            <UIcon name="i-heroicons-x-mark" class="w-4 h-4" />
            Limpiar
          </button>
          <button class="btn-primary" :disabled="loading" @click="search">
            <UIcon name="i-heroicons-magnifying-glass" class="w-4 h-4" />
            Buscar
          </button>
        </div>
      </form>
    </section>

    <!-- Results Panel -->
    <section class="panel results-panel">
      <div class="results-header">
        <h2 class="results-title">{{ titles[mode] }} · {{ total }} registros</h2>
        <div class="results-controls">
          <label class="form-label">Mostrar</label>
          <select v-model.number="pageSize" class="input-clinical input-sm" @change="search">
            <option :value="10">10</option>
            <option :value="20">20</option>
            <option :value="50">50</option>
          </select>
        </div>
      </div>

      <div v-if="loading" class="loading-state">
        <div class="loading-spinner">
          <UIcon name="i-heroicons-arrow-path" class="w-6 h-6 animate-spin" style="color: var(--teal)" />
        </div>
        <p style="color: var(--ink-soft)">Cargando...</p>
      </div>

      <div v-else class="table-responsive">
        <table class="lab-table">
          <thead>
            <tr>
              <th v-for="c in tableColumns" :key="c.key">{{ c.label }}</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="row in rows" :key="row.id" class="row-clickable" @click="view(row)">
              <td v-for="c in tableColumns" :key="c.key">
                <span v-if="c.key === 'estado'" class="state-badge" :class="'state-badge--' + row.estado">{{ stateMeta[row.estado]?.label || row.estado }}</span>
                <template v-else-if="c.key === 'fecha'">{{ fmtDate(row.fecha) }}</template>
                <template v-else>{{ row[c.key] ?? '—' }}</template>
              </td>
              <td @click.stop>
                <div class="action-buttons">
                  <button class="action-btn action-view" @click="view(row)">
                    <UIcon name="i-heroicons-eye" class="w-4 h-4" />
                  </button>
                  <button v-if="mode==='tickets'" class="action-btn action-pdf" @click="download('/movimientos/'+row.id+'/ticket.pdf', 'ticket-imagenologia.pdf')">
                    <UIcon name="i-heroicons-ticket" class="w-4 h-4" />
                  </button>
                  <button v-if="mode==='reimpresiones' && row.estado==='atendido'" class="action-btn action-pdf" @click="download('/movimientos/'+row.id+'/informe.pdf', 'informe-imagenologia.pdf')">
                    <UIcon name="i-heroicons-document-arrow-down" class="w-4 h-4" />
                  </button>
                </div>
              </td>
            </tr>
            <tr v-if="!rows.length">
              <td :colspan="tableColumns.length + 1" class="empty-cell">
                No hay estudios agendados con estos filtros.
                <template v-if="mode==='atenciones' && pendingTotal"> Las órdenes nuevas están arriba, en «Órdenes por atender».</template>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <nav class="pagination">
        <button class="btn-secondary btn-sm" :disabled="page<=1 || loading" @click="loadPage(page-1)">
          <UIcon name="i-heroicons-chevron-left" class="w-4 h-4" />
          Anterior
        </button>
        <span class="page-info">{{ page }} / {{ pages }}</span>
        <button class="btn-secondary btn-sm" :disabled="page>=pages || loading" @click="loadPage(page+1)">
          Siguiente
          <UIcon name="i-heroicons-chevron-right" class="w-4 h-4" />
        </button>
      </nav>
    </section>

    <!-- Panel lateral: agendar/editar y detalle del estudio -->
    <Transition name="drawer">
    <div v-if="formKind || detail" class="drawer-overlay" @click.self="closeDrawer">
    <aside class="drawer" role="dialog" aria-modal="true">
    <section v-if="formKind" class="editor-panel">
      <div class="editor-header">
        <h2 class="editor-title">Agendar / editar estudio</h2>
        <button class="btn-secondary" :disabled="busy" @click="closeEditor">
          <UIcon name="i-heroicons-x-mark" class="w-4 h-4" />
          Cerrar
        </button>
      </div>

      <!-- Buscar / crear orden -->
      <form v-if="!editingId" class="editor-form" @submit.prevent="findOrders">
        <div class="form-grid">
          <div class="form-group">
            <label class="form-label">Registrar por</label>
            <div class="input-wrapper">
              <UIcon name="i-heroicons-list-bullet" class="input-icon" />
              <select v-model="movementForm.registrar_por" class="input-clinical">
                <option value="ORDEN">N.° orden</option>
                <option value="CUENTA">N.° cuenta</option>
                <option value="HISTORIA">Historia clínica</option>
              </select>
            </div>
          </div>
          <div class="form-group">
            <label class="form-label">Número</label>
            <div class="input-wrapper">
              <UIcon name="i-heroicons-identification" class="input-icon" />
              <input v-model="orderQuery" class="input-clinical" required maxlength="50" />
            </div>
          </div>
        </div>
        <div class="form-actions" style="gap: 0.75rem;">
          <button class="btn-primary" :disabled="busy">
            <UIcon name="i-heroicons-magnifying-glass" class="w-4 h-4" />
            Buscar
          </button>
          <button type="button" class="btn-secondary" @click="startOrder">
            <UIcon name="i-heroicons-plus" class="w-4 h-4" />
            Crear orden
          </button>
        </div>
      </form>

      <div class="choices">
        <button v-for="o in foundOrders" :key="o.id" class="choice-btn" @click="chooseOrder(o.id)">
          {{ o.numero_orden }} · {{ o.paciente }}
        </button>
      </div>

      <!-- Formulario de orden nueva -->
      <template v-if="formKind==='orden'">
        <form class="editor-form" @submit.prevent="findPatients">
          <div class="form-grid">
            <div class="form-group full-width">
              <label class="form-label">Buscar paciente por DNI, HC o apellidos</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-magnifying-glass" class="input-icon" />
                <input v-model="patientQuery" class="input-clinical" minlength="2" maxlength="200" required />
              </div>
            </div>
          </div>
          <div class="form-actions">
            <button class="btn-primary" :disabled="busy">
              <UIcon name="i-heroicons-magnifying-glass" class="w-4 h-4" />
              Buscar paciente
            </button>
          </div>
        </form>

        <div class="choices">
          <button v-for="p in foundPatients" :key="p.id" class="choice-btn" @click="choosePatient(p)">
            {{ p.nombre }} · {{ p.dni }} · HC {{ p.historia }}
          </button>
        </div>

        <div v-if="patient" class="patient-info-card">
          <div class="patient-info-header">
            <div class="patient-avatar" :style="{ background: getColorPaciente(patient.nombre) }">
              <span>{{ getInitials(patient.nombre) }}</span>
            </div>
            <div class="patient-info">
              <span class="patient-name">{{ patient.nombre }}</span>
              <div class="patient-details">
                <span class="patient-dni">HC {{ patient.historia }}</span>
                <span class="patient-separator">•</span>
                <span>{{ patient.sexo }}</span>
                <span class="patient-separator">•</span>
                <span>Nacimiento {{ patient.fecha_nacimiento }}</span>
                <span class="patient-separator">•</span>
                <span>Tel. {{ patient.telefono || '—' }}</span>
              </div>
            </div>
          </div>
        </div>

        <form class="editor-form" @submit.prevent="saveOrder">
          <div class="form-grid">
            <div class="form-group">
              <label class="form-label">Tipo de servicio</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-list-bullet" class="input-icon" />
                <select v-model="orderForm.tipo_servicio" class="input-clinical">
                  <option v-for="t in serviceTypes" :key="t.value" :value="t.value">{{ t.label }}</option>
                </select>
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">N.° cuenta</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-identification" class="input-icon" />
                <input v-model="orderForm.numero_cuenta" class="input-clinical" maxlength="50" />
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">Fuente financiamiento</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-currency-dollar" class="input-icon" />
                <input v-model="orderForm.fuente_financiamiento" class="input-clinical" maxlength="100" list="img-seguros" required />
                <datalist id="img-seguros">
                  <option v-for="s in catalogs.seguros" :key="s.id" :value="s.nombre" />
                </datalist>
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">Servicio</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-building-office-2" class="input-icon" />
                <select v-model="orderForm.servicio_id" class="input-clinical" required>
                  <option value="">Seleccionar</option>
                  <option v-for="s in catalogs.servicios" :key="s.id" :value="s.id">{{ s.nombre }}</option>
                </select>
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">Especialidad</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-star" class="input-icon" />
                <select v-model="orderForm.especialidad_id" class="input-clinical">
                  <option value="">Sin especialidad</option>
                  <option v-for="s in catalogs.especialidades" :key="s.id" :value="s.id">{{ s.nombre }}</option>
                </select>
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">Médico orden</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-user" class="input-icon" />
                <select v-model="orderForm.medico_id" class="input-clinical" required>
                  <option value="">Seleccionar</option>
                  <option v-for="s in catalogs.empleados" :key="s.id" :value="s.id">{{ s.nombre }}</option>
                </select>
              </div>
            </div>
            <div class="form-group full-width">
              <label class="form-label">Indicación clínica</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-document-text" class="input-icon" style="top: 0.75rem; transform: none;" />
                <textarea v-model="orderForm.indicacion_clinica" class="input-clinical" maxlength="4000" rows="2"></textarea>
              </div>
            </div>
          </div>

          <!-- Estudios -->
          <div class="exam-section">
            <div class="exam-search">
              <div class="form-group" style="flex: 2;">
                <label class="form-label">Buscar estudios</label>
                <div class="input-wrapper">
                  <UIcon name="i-heroicons-magnifying-glass" class="input-icon" />
                  <input v-model="examQuery" class="input-clinical" />
                </div>
              </div>
              <button type="button" class="btn-secondary" @click="findExams" style="margin-top: 1.5rem;">
                <UIcon name="i-heroicons-magnifying-glass" class="w-4 h-4" />
                Buscar
              </button>
            </div>
            <div class="exam-add">
              <div class="form-group" style="flex: 2;">
                <label class="form-label">Estudio</label>
                <div class="input-wrapper">
                  <UIcon name="i-heroicons-list-bullet" class="input-icon" />
                  <select v-model="examId" class="input-clinical">
                    <option value="">Seleccionar</option>
                    <option v-for="e in catalogs.examenes" :key="e.id" :value="e.id">{{ e.codigo }} · {{ e.nombre }}</option>
                  </select>
                </div>
              </div>
              <button type="button" class="btn-primary" @click="addExam" style="margin-top: 1.5rem;">
                <UIcon name="i-heroicons-plus" class="w-4 h-4" />
                Agregar
              </button>
            </div>
          </div>

          <div v-if="chosenExams.length" class="exam-list">
            <div v-for="(e, i) in chosenExams" :key="e.id" class="exam-item">
              <span class="exam-code">{{ e.codigo }}</span>
              <span class="exam-name">{{ e.nombre }}</span>
              <button type="button" class="btn-remove" @click="chosenExams.splice(i, 1)">
                <UIcon name="i-heroicons-x-mark" class="w-4 h-4" />
              </button>
            </div>
          </div>

          <div class="form-actions">
            <button class="btn-primary" :disabled="busy || !patient || !chosenExams.length">
              <UIcon name="i-heroicons-check" class="w-4 h-4" />
              Guardar orden
            </button>
          </div>
        </form>
      </template>

      <!-- Formulario de agendamiento -->
      <template v-if="selectedOrder">
        <div class="patient-info-card">
          <div class="patient-info-header">
            <div class="patient-avatar" :style="{ background: getColorPaciente(selectedOrder.paciente) }">
              <span>{{ getInitials(selectedOrder.paciente) }}</span>
            </div>
            <div class="patient-info">
              <span class="patient-name"><strong>{{ selectedOrder.paciente }}</strong></span>
              <div class="patient-details">
                <span>HC {{ selectedOrder.historia }}</span>
                <span class="patient-separator">•</span>
                <span>Sexo {{ selectedOrder.sexo }}</span>
                <span class="patient-separator">•</span>
                <span>Nacimiento {{ selectedOrder.fecha_nacimiento }}</span>
                <span class="patient-separator">•</span>
                <span>Tel. {{ selectedOrder.telefono || '—' }}</span>
              </div>
              <div class="patient-details" style="font-size: 0.75rem; color: var(--ink-soft);">
                <span>Cuenta {{ selectedOrder.numero_cuenta || '—' }}</span>
                <span class="patient-separator">•</span>
                <span>Orden {{ selectedOrder.numero_orden }}</span>
                <span class="patient-separator">•</span>
                <span>{{ selectedOrder.especialidad }}</span>
                <span class="patient-separator">•</span>
                <span>{{ selectedOrder.tipo_servicio }}</span>
                <span class="patient-separator">•</span>
                <span>{{ selectedOrder.servicio }}</span>
                <span class="patient-separator">•</span>
                <span>{{ selectedOrder.fuente_financiamiento }}</span>
              </div>
              <div class="patient-details" style="font-size: 0.75rem; color: var(--ink-soft);">
                <span>Médico orden: {{ selectedOrder.medico }}</span>
              </div>
            </div>
          </div>
        </div>

        <form class="editor-form" @submit.prevent="saveMovement">
          <div class="form-grid">
            <div class="form-group">
              <label class="form-label">Fecha realiza</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-calendar" class="input-icon" />
                <input v-model="movementForm.fecha" type="date" class="input-clinical" required />
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">Agendamiento por</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-list-bullet" class="input-icon" />
                <select v-model="movementForm.agendamiento_por" class="input-clinical">
                  <option value="PACIENTE">Paciente (N.° cuenta - orden)</option>
                  <option value="ORDEN">Orden</option>
                </select>
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">Cuenta nueva</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-list-bullet" class="input-icon" />
                <select v-model="movementForm.cuenta_nueva" class="input-clinical">
                  <option :value="false">No</option>
                  <option :value="true">Sí</option>
                </select>
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">Médico orden</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-user" class="input-icon" />
                <select v-model="movementForm.medico_id" class="input-clinical" required>
                  <option value="">Seleccionar médico</option>
                  <option v-for="s in catalogs.empleados" :key="s.id" :value="s.id">{{ s.nombre }}</option>
                </select>
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">Técnico responsable</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-user" class="input-icon" />
                <select v-model="movementForm.tecnico_id" class="input-clinical" required>
                  <option value="">Seleccionar responsable</option>
                  <option v-for="s in catalogs.empleados" :key="s.id" :value="s.id">{{ s.nombre }}</option>
                </select>
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">Comprobante</label>
              <div class="input-wrapper">
                <UIcon name="i-heroicons-document-text" class="input-icon" />
                <input v-model="movementForm.comprobante" class="input-clinical" maxlength="100" />
              </div>
            </div>
          </div>
          <p class="field-hint">La cuenta nueva es una referencia de imagenología; no genera un cobro en Caja.</p>

          <!-- Estudios -->
          <div class="exam-section">
            <div class="exam-search">
              <div class="form-group" style="flex: 2;">
                <label class="form-label">Buscar estudios</label>
                <div class="input-wrapper">
                  <UIcon name="i-heroicons-magnifying-glass" class="input-icon" />
                  <input v-model="examQuery" class="input-clinical" />
                </div>
              </div>
              <button type="button" class="btn-secondary" @click="findExams" style="margin-top: 1.5rem;">
                <UIcon name="i-heroicons-magnifying-glass" class="w-4 h-4" />
                Buscar
              </button>
            </div>
            <div class="exam-add">
              <div class="form-group" style="flex: 2;">
                <label class="form-label">Estudio</label>
                <div class="input-wrapper">
                  <UIcon name="i-heroicons-list-bullet" class="input-icon" />
                  <select v-model="examId" class="input-clinical">
                    <option value="">Seleccionar</option>
                    <option v-for="e in catalogs.examenes" :key="e.id" :value="e.id">{{ e.codigo }} · {{ e.nombre }}</option>
                  </select>
                </div>
              </div>
              <button type="button" class="btn-primary" @click="addMovementExam" style="margin-top: 1.5rem;">
                <UIcon name="i-heroicons-plus" class="w-4 h-4" />
                Agregar
              </button>
            </div>
          </div>

          <div v-if="movementItems.length" class="table-responsive">
            <table class="lab-table">
              <thead>
                <tr>
                  <th>Código</th>
                  <th>Descripción</th>
                  <th>Cantidad</th>
                  <th>Precio unitario S/</th>
                  <th>Subtotal S/</th>
                  <th>Acción</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(i, index) in movementItems" :key="i.examen_id">
                  <td>{{ i.codigo }}</td>
                  <td>{{ i.nombre }}</td>
                  <td>
                    <input v-model.number="i.cantidad" type="number" class="input-clinical input-sm" min="1" max="1000" required />
                  </td>
                  <td>
                    <input v-model="i.precio" type="number" class="input-clinical input-sm" min="0" max="999999" step="0.0001" required />
                  </td>
                  <td>{{ money(Number(i.precio) * i.cantidad) }}</td>
                  <td>
                    <button type="button" class="btn-remove" :disabled="requestedIds.includes(i.examen_id)" @click="movementItems.splice(index, 1)">
                      <UIcon name="i-heroicons-x-mark" class="w-4 h-4" />
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <p class="total">Total S/ {{ money(movementTotal) }}</p>

          <div class="form-group full-width">
            <label class="form-label">Observaciones</label>
            <div class="input-wrapper">
              <UIcon name="i-heroicons-document-text" class="input-icon" style="top: 0.75rem; transform: none;" />
              <textarea v-model="movementForm.observaciones" class="input-clinical" maxlength="4000" rows="2"></textarea>
            </div>
          </div>

          <div class="form-actions">
            <button class="btn-primary" :disabled="busy || !movementItems.length">
              <UIcon name="i-heroicons-check" class="w-4 h-4" />
              {{ editingId ? 'Actualizar' : 'Guardar movimiento' }}
            </button>
          </div>
        </form>

        <!-- Historial -->
        <div v-if="history.length" class="history-section">
          <h4 class="section-title">Estudios históricos del paciente</h4>
          <div class="table-responsive">
            <table class="lab-table">
              <thead>
                <tr>
                  <th>Fecha</th>
                  <th>Movimiento</th>
                  <th>Estudio</th>
                  <th>Cuenta</th>
                  <th>Comprobante</th>
                  <th>Orden</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(h, i) in history" :key="i">
                  <td>{{ h.fecha }}</td>
                  <td>{{ h.movimiento }}</td>
                  <td>{{ h.codigo }} · {{ h.examen }}</td>
                  <td>{{ h.cuenta }}</td>
                  <td>{{ h.comprobante }}</td>
                  <td>{{ h.orden }}</td>
                </tr>
                <tr v-if="!history.length">
                  <td colspan="6" style="text-align: center; color: var(--ink-soft);">Sin estudios históricos.</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </template>
    </section>

    <!-- Detail Panel -->
    <section v-if="detail && !formKind" class="detail-panel">
      <div class="detail-header">
        <div>
          <h2 class="detail-title">{{ detail.orden?.paciente }}</h2>
          <p class="detail-subtitle">{{ detail.numero }} · Orden {{ detail.orden?.numero_orden }} · {{ fmtDate(detail.fecha) }}</p>
        </div>
        <button class="btn-secondary" @click="detail = null">
          <UIcon name="i-heroicons-x-mark" class="w-4 h-4" />
          Cerrar
        </button>
      </div>

      <ol v-if="detail.estado !== 'anulado'" class="stepper">
        <li v-for="(s, i) in flowSteps" :key="s.key" class="step" :class="{ 'step--done': stepIndex > i, 'step--current': stepIndex === i }">
          <span class="step-dot"><UIcon :name="stepIndex > i ? 'i-heroicons-check' : s.icon" class="w-3.5 h-3.5" /></span>
          <span class="step-label">{{ s.label }}</span>
        </li>
      </ol>
      <div v-else class="error-banner">
        <UIcon name="i-heroicons-no-symbol" class="w-4 h-4 shrink-0" />
        Movimiento anulado{{ detail.motivo_anulacion ? ': ' + detail.motivo_anulacion : '' }}
      </div>

      <dl class="detail-grid">
        <div><dt>DNI / HC</dt><dd>{{ detail.orden.dni || '—' }} · {{ detail.orden.historia || '—' }}</dd></div>
        <div><dt>Médico solicitante</dt><dd>{{ detail.orden.medico || '—' }}</dd></div>
        <div><dt>Servicio</dt><dd>{{ detail.orden.servicio || '—' }}</dd></div>
        <div><dt>Técnico responsable</dt><dd>{{ detail.tecnico }}</dd></div>
        <div><dt>Cuenta</dt><dd>{{ detail.orden.numero_cuenta || '—' }}</dd></div>
        <div><dt>Financiamiento</dt><dd>{{ detail.orden.fuente_financiamiento || '—' }}</dd></div>
        <div v-if="detail.orden.indicacion_clinica" class="detail-grid-full"><dt>Indicación clínica</dt><dd>{{ detail.orden.indicacion_clinica }}</dd></div>
      </dl>

      <div class="form-actions">
        <button v-if="detail.estado==='agendado'" class="btn-secondary" @click="editMovement">
          <UIcon name="i-heroicons-pencil-square" class="w-4 h-4" />
          Editar
        </button>
        <button class="btn-secondary" @click="download('/movimientos/'+detail.id+'/ticket.pdf', 'ticket-imagenologia.pdf')">
          <UIcon name="i-heroicons-document-arrow-down" class="w-4 h-4" />
          Ticket PDF
        </button>
        <button class="btn-secondary" @click="loadAudit">
          <UIcon name="i-heroicons-document-text" class="w-4 h-4" />
          Auditoría
        </button>
        <button v-if="detail.estado==='agendado'" class="btn-primary" :disabled="busy" @click="action('tomar-estudio')">
          <UIcon name="i-heroicons-check" class="w-4 h-4" />
          Registrar toma del estudio
        </button>
        <button v-if="detail.estado==='atendido'" class="btn-primary" @click="download('/movimientos/'+detail.id+'/informe.pdf', 'informe-imagenologia.pdf')">
          <UIcon name="i-heroicons-document-arrow-down" class="w-4 h-4" />
          Informe PDF
        </button>
      </div>

      <!-- Informe -->
      <div v-for="i in detail.items" :key="i.id" class="result-section">
        <h4 class="result-title">{{ i.codigo }} · {{ i.nombre }}</h4>
        <p class="field-hint">{{ i.modalidad }}{{ i.parte_cuerpo ? ' · ' + i.parte_cuerpo : '' }} · Cantidad {{ i.cantidad }} · Subtotal S/ {{ money(i.subtotal) }}</p>
        <div class="form-grid">
          <div class="form-group full-width">
            <label class="form-label">Técnica</label>
            <textarea v-model="informeForms[i.id].tecnica" class="input-clinical" :disabled="detail.estado!=='en_proceso'" maxlength="4000" rows="2"></textarea>
          </div>
          <div class="form-group full-width">
            <label class="form-label">Hallazgos <span class="required">*</span></label>
            <textarea v-model="informeForms[i.id].hallazgos" class="input-clinical" :disabled="detail.estado!=='en_proceso'" maxlength="8000" rows="3"></textarea>
          </div>
          <div class="form-group full-width">
            <label class="form-label">Impresión diagnóstica <span class="required">*</span></label>
            <textarea v-model="informeForms[i.id].impresion_diagnostica" class="input-clinical" :disabled="detail.estado!=='en_proceso'" maxlength="4000" rows="2"></textarea>
          </div>
        </div>
      </div>

      <div v-if="detail.estado==='en_proceso'" class="form-actions">
        <button class="btn-secondary" :disabled="busy" @click="saveInforme">
          <UIcon name="i-heroicons-check" class="w-4 h-4" />
          Guardar informe
        </button>
        <button class="btn-primary" :disabled="busy" @click="validateInforme">
          <UIcon name="i-heroicons-check-badge" class="w-4 h-4" />
          Guardar y validar informe
        </button>
      </div>

      <!-- Anulación -->
      <form v-if="['agendado','en_proceso'].includes(detail.estado)" class="cancel-form" @submit.prevent="action('anular')">
        <div class="form-group">
          <label class="form-label">Motivo de anulación</label>
          <div class="input-wrapper">
            <UIcon name="i-heroicons-document-text" class="input-icon" style="top: 0.75rem; transform: none;" />
            <textarea v-model="cancelReason" class="input-clinical" maxlength="2000" required rows="2"></textarea>
          </div>
        </div>
        <button class="btn-danger" :disabled="busy">
          <UIcon name="i-heroicons-x-mark" class="w-4 h-4" />
          Anular movimiento
        </button>
      </form>

      <p v-if="detail.motivo_anulacion" class="field-hint">Motivo: {{ detail.motivo_anulacion }}</p>
      <p v-if="detail.validado_por" class="field-hint">Validado por {{ detail.validado_por }} · {{ detail.validado_at }} UTC</p>

      <!-- Auditoría -->
      <div v-if="auditRows" class="audit-section">
        <h4 class="section-title">Auditoría</h4>
        <div class="table-responsive">
          <table class="lab-table">
            <thead>
              <tr>
                <th>Fecha UTC</th>
                <th>Acción</th>
                <th>Usuario</th>
                <th>Detalle</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="a in auditRows" :key="a.id">
                <td>{{ a.created_at }}</td>
                <td>{{ a.action }}</td>
                <td>{{ a.user_name }}</td>
                <td>
                  <details>
                    <summary>Ver cambios</summary>
                    <pre>{{ JSON.stringify({ antes: a.old_values, despues: a.new_values }, null, 2) }}</pre>
                  </details>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
    </aside>
    </div>
    </Transition>
  </div>
</template>

<script setup lang="ts">
type Mode = 'atenciones' | 'tickets' | 'hospitalizados' | 'reimpresiones'

const props = defineProps<{
  mode: Mode
  initialId?: string
  create?: boolean
}>()

const { api } = useApi()
const endpoint = '/app/imagenes'

// Configuración
const titles = {
  atenciones: 'Atenciones',
  tickets: 'Tickets',
  hospitalizados: 'Hospitalizados',
  reimpresiones: 'Reimpresiones'
}

// Filtros por defecto según la pestaña, sin bloquear al usuario para que los cambie.
const modeDefaults: Record<Mode, Record<string, any>> = {
  atenciones: {},
  tickets: {},
  hospitalizados: { tipos: ['HOSPITALIZACION'] },
  reimpresiones: { estado: 'atendido' }
}

const serviceTypes = [
  { value: 'CONSULTA_EXTERNA', label: 'Consulta externa' },
  { value: 'APOYO_DIAGNOSTICO', label: 'Apoyo al diagnóstico' },
  { value: 'HOSPITALIZACION', label: 'Hospitalización' },
  { value: 'EMERGENCIA', label: 'Emergencia' }
]

const states = ['agendado', 'en_proceso', 'atendido', 'anulado']

const stateMeta: Record<string, { label: string, plural: string, icon: string }> = {
  agendado: { label: 'Agendado', plural: 'Agendados', icon: 'i-heroicons-calendar-days' },
  en_proceso: { label: 'En proceso', plural: 'En proceso', icon: 'i-heroicons-camera' },
  atendido: { label: 'Atendido', plural: 'Informados', icon: 'i-heroicons-document-check' },
  anulado: { label: 'Anulado', plural: 'Anulados', icon: 'i-heroicons-no-symbol' }
}

const flowSteps = [
  { key: 'agendado', label: 'Agendado', icon: 'i-heroicons-calendar-days' },
  { key: 'en_proceso', label: 'Toma del estudio', icon: 'i-heroicons-camera' },
  { key: 'atendido', label: 'Informe validado', icon: 'i-heroicons-document-check' }
]

const searchFields = [
  { key: 'numero', label: 'N.° movimiento' },
  { key: 'historia', label: 'N.° historia clínica' },
  { key: 'cuenta', label: 'N.° cuenta' },
  { key: 'apellido', label: 'Apellido paterno' },
  { key: 'fecha', label: 'Fecha' }
]

const tableColumns = [
  { key: 'numero', label: 'Número' },
  { key: 'numero_cuenta', label: 'N.° cuenta' },
  { key: 'historia', label: 'HC' },
  { key: 'paciente', label: 'Paciente' },
  { key: 'estado', label: 'Estado' },
  { key: 'fecha', label: 'Fecha' },
  { key: 'medico', label: 'Ordena estudio' },
  { key: 'servicio', label: 'Servicio' },
  { key: 'fuente_financiamiento', label: 'Fuente financ.' },
  { key: 'registrado_por', label: 'Registrado por' }
]

// State
const today = () => {
  return new Intl.DateTimeFormat('en-CA', {
    timeZone: 'America/Lima',
    year: 'numeric',
    month: '2-digit',
    day: '2-digit'
  }).format(new Date())
}

const blankFilter = () => ({
  numero: '',
  historia: '',
  cuenta: '',
  apellido: '',
  fecha: '',
  estado: '',
  tipos: [] as string[],
  ...modeDefaults[props.mode]
})

const filter = reactive<Record<string, any>>(blankFilter())
let applied: Record<string, any> = { ...modeDefaults[props.mode] }

const rows = ref<any[]>([])
const total = ref(0)
const page = ref(1)
const pageSize = ref(20)
const pages = computed(() => Math.max(1, Math.ceil(total.value / pageSize.value)))

const error = ref('')
const notice = ref('')
const loading = ref(false)
const busy = ref(false)
const formKind = ref('')
const editingId = ref('')
const detail = ref<any>(null)

const catalogs = reactive<Record<string, any[]>>({
  examenes: [],
  empleados: [],
  servicios: [],
  especialidades: [],
  seguros: []
})

const patient = ref<any>(null)
const foundPatients = ref<any[]>([])
const patientQuery = ref('')

const orderForm = reactive({
  tipo_servicio: 'APOYO_DIAGNOSTICO',
  numero_cuenta: '',
  fuente_financiamiento: '',
  servicio_id: '',
  especialidad_id: '',
  medico_id: '',
  indicacion_clinica: ''
})

const chosenExams = ref<any[]>([])
const examQuery = ref('')
const examId = ref('')

const movementForm = reactive({
  fecha: today(),
  tecnico_id: '',
  medico_id: '',
  agendamiento_por: 'PACIENTE',
  registrar_por: 'ORDEN',
  cuenta_nueva: false,
  comprobante: '',
  observaciones: ''
})

const orderQuery = ref('')
const foundOrders = ref<any[]>([])
const selectedOrder = ref<any>(null)
const movementItems = ref<any[]>([])
const requestedIds = computed(() => selectedOrder.value?.items?.map((i: any) => i.examen_id) || [])
const movementTotal = computed(() => movementItems.value.reduce((sum, i) => sum + Number(i.precio) * i.cantidad, 0))
const movementVersion = ref(1)
const history = ref<any[]>([])
const auditRows = ref<any[] | null>(null)
const cancelReason = ref('')
const informeForms = reactive<Record<string, any>>({})
let loadId = 0

const authStore = useAuthStore()
const showFilters = ref(false)
const worklistRef = ref<HTMLElement | null>(null)
const pendingOrders = ref<any[]>([])
const pendingTotal = ref(0)
const worklistLoading = ref(false)
const stats = reactive<Record<string, number>>({ pendiente: 0, agendado: 0, en_proceso: 0, atendido: 0 })
const stepIndex = computed(() => flowSteps.findIndex(s => s.key === detail.value?.estado) + (detail.value?.estado === 'atendido' ? 1 : 0))
const activeFilterCount = computed(() => ['numero', 'historia', 'cuenta', 'apellido', 'fecha'].filter(k => filter[k]).length + (filter.tipos?.length ? 1 : 0))

// Utils
const money = (n: any) => Number(n || 0).toFixed(4)

const fmtDate = (v: string | null | undefined) => {
  if (!v) return '—'
  const [y, m, d] = String(v).slice(0, 10).split('-')
  return d && m && y ? `${d}/${m}/${y}` : v
}

// Las fechas del backend son UTC sin zona; se muestran en hora de Lima.
const fmtDateTime = (v: string | null | undefined) => {
  if (!v) return '—'
  const date = new Date(String(v).endsWith('Z') ? v : v + 'Z')
  if (Number.isNaN(date.getTime())) return v
  return new Intl.DateTimeFormat('es-PE', { timeZone: 'America/Lima', day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' }).format(date)
}

const serviceLabel = (v: string) => serviceTypes.find(t => t.value === v)?.label || v

function err(e: any) {
  return apiErr(e, 'No se pudo completar la operación.')
}

const getInitials = (name: string) => {
  if (!name) return '??'
  return name
    .split(' ')
    .map(word => word[0])
    .join('')
    .toUpperCase()
    .slice(0, 2)
}

const getColorPaciente = (name: string) => {
  const colors = [
    'var(--teal-soft)',
    'var(--purple-soft)',
    'var(--navy-soft)',
    'var(--amber-soft)',
    'var(--green-soft)',
    'var(--pink-soft)',
    'var(--blue-soft)',
    'var(--orange-soft)'
  ]
  if (!name) return colors[0]
  let hash = 0
  for (let i = 0; i < name.length; i++) {
    hash = name.charCodeAt(i) + ((hash << 5) - hash)
  }
  return colors[Math.abs(hash) % colors.length]
}

// API Methods
async function run(fn: () => Promise<void>) {
  if (busy.value) return
  busy.value = true
  error.value = ''
  notice.value = ''
  try {
    await fn()
  } catch (e) {
    error.value = err(e)
  } finally {
    busy.value = false
  }
}

async function loadPage(p: number) {
  page.value = p
  await load()
}

async function load() {
  const request = ++loadId
  loading.value = true
  error.value = ''
  try {
    const data = await api<any>(endpoint + '/movimientos', {
      query: { ...applied, page: page.value, page_size: pageSize.value }
    })
    if (request !== loadId) return
    rows.value = data.items
    total.value = data.total
    if (page.value > pages.value) {
      page.value = pages.value
      await load()
    }
  } catch (e) {
    if (request === loadId) {
      error.value = err(e)
      rows.value = []
      total.value = 0
    }
  } finally {
    if (request === loadId) loading.value = false
  }
}

async function loadWorklist(more = false) {
  if (props.mode !== 'atenciones') return
  worklistLoading.value = true
  try {
    const data = await api<any>(endpoint + '/ordenes', {
      query: { estado: 'pendiente', page: 1, page_size: more ? Math.min(100, pendingOrders.value.length + 12) : 12 }
    })
    pendingOrders.value = data.items
    pendingTotal.value = data.total
    stats.pendiente = data.total
  } catch (e) {
    error.value = err(e)
  } finally {
    worklistLoading.value = false
  }
}

async function loadStats() {
  if (props.mode !== 'atenciones') return
  await Promise.all(['agendado', 'en_proceso', 'atendido'].map(async s => {
    try {
      stats[s] = (await api<any>(endpoint + '/movimientos', { query: { estado: s, page: 1, page_size: 1 } })).total
    } catch { /* el indicador es informativo; el error real lo muestra la tabla */ }
  }))
}

function refreshBoard() {
  void loadWorklist()
  void loadStats()
}

function quickState(s: string) {
  filter.estado = s
  search()
}

function scrollToWorklist() {
  worklistRef.value?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

function closeDrawer() {
  if (busy.value) return
  closeEditor()
  detail.value = null
}

// Abre el agendamiento con la orden ya elegida desde la bandeja.
async function attend(o: any) {
  await run(async () => {
    closeEditor()
    detail.value = null
    await getCatalogs()
    Object.assign(movementForm, { fecha: today(), tecnico_id: '', medico_id: '', agendamiento_por: 'ORDEN', registrar_por: 'ORDEN', cuenta_nueva: false, comprobante: '', observaciones: '' })
    const propio = authStore.user?.empleado_id
    if (propio && catalogs.empleados.some(e => e.id === propio)) movementForm.tecnico_id = propio
    formKind.value = 'movimiento'
    await chooseOrderInternal(o.id)
  })
}

function search() {
  applied = Object.fromEntries(
    Object.entries(filter).filter(([, v]) => Array.isArray(v) ? v.length : v !== '')
  )
  page.value = 1
  void load()
}

function clearFilter() {
  Object.assign(filter, blankFilter())
  search()
}

async function getCatalogs() {
  const keys = ['examenes', 'empleados', 'servicios', 'especialidades', 'seguros']
  await Promise.all(keys.map(async k => {
    catalogs[k] = await api<any[]>(endpoint + '/catalogos/' + k)
  }))
}

function closeEditor() {
  formKind.value = ''
  editingId.value = ''
  selectedOrder.value = null
  foundOrders.value = []
  foundPatients.value = []
  patient.value = null
}

async function newRecord() {
  await run(async () => {
    closeEditor()
    detail.value = null
    await getCatalogs()
    formKind.value = 'movimiento'
    chosenExams.value = []
    movementItems.value = []
    Object.assign(orderForm, { tipo_servicio: props.mode === 'hospitalizados' ? 'HOSPITALIZACION' : 'APOYO_DIAGNOSTICO', numero_cuenta: '', fuente_financiamiento: '', servicio_id: '', especialidad_id: '', medico_id: '', indicacion_clinica: '' })
    Object.assign(movementForm, { fecha: today(), tecnico_id: '', medico_id: '', agendamiento_por: 'PACIENTE', registrar_por: 'ORDEN', cuenta_nueva: false, comprobante: '', observaciones: '' })
  })
}

function startOrder() {
  formKind.value = 'orden'
  selectedOrder.value = null
  patient.value = null
  chosenExams.value = []
}

async function findPatients() {
  await run(async () => {
    foundPatients.value = await api<any[]>(endpoint + '/pacientes', { query: { q: patientQuery.value } })
    if (!foundPatients.value.length) notice.value = 'No se encontraron pacientes. Regístrelo primero en Gestión de Pacientes.'
  })
}

function choosePatient(p: any) {
  patient.value = p
  foundPatients.value = []
}

async function findExams() {
  await run(async () => {
    catalogs.examenes = await api<any[]>(endpoint + '/catalogos/examenes', { query: { q: examQuery.value } })
  })
}

function addExam() {
  const e = catalogs.examenes.find(x => x.id === examId.value)
  if (e && !chosenExams.value.some(x => x.id === e.id)) {
    chosenExams.value.push(e)
  }
}

function addMovementExam() {
  const e = catalogs.examenes.find(x => x.id === examId.value)
  if (e && !movementItems.value.some(x => x.examen_id === e.id)) {
    movementItems.value.push({
      examen_id: e.id,
      codigo: e.codigo,
      nombre: e.nombre,
      cantidad: 1,
      precio: money(e.precio)
    })
  }
}

async function saveOrder() {
  await run(async () => {
    const o = await api<any>(endpoint + '/ordenes', {
      method: 'POST',
      body: {
        ...orderForm,
        patient_id: patient.value.id,
        examen_ids: chosenExams.value.map(e => e.id)
      }
    })
    notice.value = 'Orden registrada.'
    formKind.value = 'movimiento'
    await chooseOrderInternal(o.id)
  })
}

async function findOrders() {
  await run(async () => {
    const key = movementForm.registrar_por === 'CUENTA' ? 'cuenta' : movementForm.registrar_por === 'HISTORIA' ? 'historia' : 'numero'
    const data = await api<any>(endpoint + '/ordenes', {
      query: { [key]: orderQuery.value, estado: 'pendiente' }
    })
    foundOrders.value = data.items
    if (!data.items.length) notice.value = 'No se encontraron órdenes pendientes.'
  })
}

async function chooseOrderInternal(id: string) {
  selectedOrder.value = await api<any>(endpoint + '/ordenes/' + id)
  movementForm.medico_id = selectedOrder.value.medico_id || ''
  movementItems.value = selectedOrder.value.items.map((e: any) => ({
    examen_id: e.examen_id,
    codigo: e.codigo,
    nombre: e.nombre,
    cantidad: 1,
    precio: money(e.precio)
  }))
  foundOrders.value = []
  history.value = await api<any[]>(endpoint + '/pacientes/' + selectedOrder.value.patient_id + '/historial')
}

async function chooseOrder(id: string) {
  await run(() => chooseOrderInternal(id))
}

async function saveMovement() {
  await run(async () => {
    const data = await api<any>(endpoint + '/movimientos' + (editingId.value ? '/' + editingId.value : ''), {
      method: editingId.value ? 'PATCH' : 'POST',
      body: {
        ...movementForm,
        orden_id: selectedOrder.value.id,
        ...(editingId.value ? { version: movementVersion.value } : {}),
        items: movementItems.value.map(i => ({
          examen_id: i.examen_id,
          cantidad: i.cantidad,
          precio: i.precio
        }))
      }
    })
    notice.value = 'Movimiento guardado.'
    closeEditor()
    await load()
    refreshBoard()
    setDetail(data)
  })
}

function emptyInforme() {
  return { tecnica: '', hallazgos: '', impresion_diagnostica: '' }
}

function setDetail(d: any) {
  detail.value = d
  auditRows.value = null
  cancelReason.value = ''
  for (const i of d.items) {
    informeForms[i.id] = { tecnica: i.tecnica || '', hallazgos: i.hallazgos || '', impresion_diagnostica: i.impresion_diagnostica || '' }
  }
}

async function view(row: any) {
  await run(async () => {
    closeEditor()
    setDetail(await api(endpoint + '/movimientos/' + row.id))
  })
}

async function editMovement() {
  await run(async () => {
    const d = detail.value
    await getCatalogs()
    await chooseOrderInternal(d.orden_id)
    editingId.value = d.id
    movementVersion.value = d.version
    for (const k of Object.keys(movementForm)) {
      (movementForm as any)[k] = k === 'medico_id' ? d.orden.medico_id : d[k] ?? ''
    }
    movementItems.value = d.items.map((i: any) => ({ ...i }))
    formKind.value = 'movimiento'
  })
}

async function action(kind: string) {
  await run(async () => {
    const d = await api(endpoint + '/movimientos/' + detail.value.id + '/' + kind, {
      method: 'POST',
      body: {
        version: detail.value.version,
        motivo: kind === 'anular' ? cancelReason.value : null
      }
    })
    setDetail(d)
    notice.value = 'Operación registrada.'
    await load()
    refreshBoard()
  })
}

async function informeInternal() {
  const items = detail.value.items.map((i: any) => ({
    item_id: i.id,
    tecnica: informeForms[i.id]?.tecnica || null,
    hallazgos: informeForms[i.id]?.hallazgos || '',
    impresion_diagnostica: informeForms[i.id]?.impresion_diagnostica || ''
  }))
  if (items.some((i: any) => !i.hallazgos.trim() || !i.impresion_diagnostica.trim())) {
    throw { data: { detail: 'Registre hallazgos e impresión diagnóstica de todos los estudios.' } }
  }
  const d = await api(endpoint + '/movimientos/' + detail.value.id + '/informe', {
    method: 'PUT',
    body: { version: detail.value.version, items }
  })
  setDetail(d)
}

async function saveInforme() {
  await run(async () => {
    await informeInternal()
    notice.value = 'Informe guardado como borrador.'
  })
}

async function validateInforme() {
  await run(async () => {
    await informeInternal()
    const d = await api(endpoint + '/movimientos/' + detail.value.id + '/validar', {
      method: 'POST',
      body: { version: detail.value.version }
    })
    setDetail(d)
    notice.value = 'Informe validado. El reporte queda cerrado.'
    await load()
    refreshBoard()
  })
}

async function loadAudit() {
  await run(async () => {
    auditRows.value = await api<any[]>(endpoint + '/movimientos/' + detail.value.id + '/auditoria')
  })
}

async function download(path: string, name: string) {
  await run(async () => {
    const blob = await api<Blob>(endpoint + path, {
      responseType: 'blob',
      query: path.endsWith('.csv') ? applied : undefined
    })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = name
    a.click()
    setTimeout(() => URL.revokeObjectURL(url), 1000)
  })
}

function onKey(e: KeyboardEvent) {
  if (e.key === 'Escape') closeDrawer()
}

onMounted(async () => {
  window.addEventListener('keydown', onKey)
  refreshBoard()
  await load()
  if (props.initialId) await view({ id: props.initialId })
  else if (props.create) await newRecord()
})

onBeforeUnmount(() => {
  ++loadId
  window.removeEventListener('keydown', onKey)
})
</script>

<style scoped>
.lab-container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 1.5rem 2rem;
}

/* Header */
.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1.5rem;
  flex-wrap: wrap;
  gap: 1rem;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.header-icon {
  width: 48px;
  height: 48px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.page-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: var(--ink);
  margin: 0;
  line-height: 1.2;
}

.breadcrumb {
  display: flex;
  flex-direction: column;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  flex-wrap: wrap;
}

.btn-primary {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.625rem 1.5rem;
  border-radius: 8px;
  font-size: 0.875rem;
  font-weight: 500;
  background: var(--teal);
  color: white;
  border: none;
  cursor: pointer;
  transition: all 0.2s ease;
  text-decoration: none;
}

.btn-primary:hover:not(:disabled) {
  background: var(--teal-dark);
  transform: translateY(-1px);
  box-shadow: var(--shadow-md);
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-secondary {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  font-size: 0.8125rem;
  font-weight: 500;
  border: 1px solid var(--line);
  background: var(--paper);
  color: var(--ink);
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-secondary:hover {
  background: var(--mist);
}

.btn-danger {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.625rem 1.5rem;
  border-radius: 8px;
  font-size: 0.875rem;
  font-weight: 500;
  background: var(--alert);
  color: white;
  border: none;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-danger:hover {
  background: var(--alert-dark);
}

.btn-sm {
  padding: 0.375rem 0.75rem;
  font-size: 0.75rem;
}

.btn-remove {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0.25rem 0.5rem;
  border-radius: 4px;
  border: none;
  background: transparent;
  color: var(--alert);
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-remove:hover {
  background: var(--alert-soft);
}

/* Tabs */
.lab-tabs {
  display: flex;
  gap: 0.25rem;
  border-bottom: 2px solid var(--line);
  margin-bottom: 1.5rem;
  flex-wrap: wrap;
}

.tab-link {
  padding: 0.625rem 1.25rem;
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--ink-soft);
  text-decoration: none;
  border-bottom: 2px solid transparent;
  transition: all 0.2s ease;
  margin-bottom: -2px;
}

.tab-link:hover {
  color: var(--ink);
}

.tab-link--active {
  color: var(--teal);
  border-bottom-color: var(--teal);
}

/* Messages */
.error-banner {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 1rem;
  border-radius: 8px;
  background: var(--alert-soft);
  color: var(--alert);
  font-size: 0.875rem;
  margin-bottom: 1.5rem;
}

.success-banner {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 1rem;
  border-radius: 8px;
  background: var(--green-soft);
  color: var(--green);
  font-size: 0.875rem;
  margin-bottom: 1.5rem;
}

/* Panels */
.panel {
  background: var(--paper);
  border-radius: var(--radius-lg);
  border: 1px solid var(--line);
  padding: 1.25rem;
  margin-bottom: 1.5rem;
  box-shadow: var(--shadow-sm);
}

/* Search */
.search-form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.search-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 1rem;
}

.search-field {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.search-types {
  grid-column: 1 / -1;
}

.types-group {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.type-label {
  display: flex;
  align-items: center;
  gap: 0.375rem;
  font-size: 0.8125rem;
  color: var(--ink);
  cursor: pointer;
}

.type-label input {
  width: auto;
}

.search-actions {
  display: flex;
  gap: 0.75rem;
  justify-content: flex-end;
}

/* Results */
.results-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 1rem;
  margin-bottom: 1rem;
}

.results-title {
  font-size: 1rem;
  font-weight: 600;
  color: var(--ink);
  margin: 0;
}

.results-controls {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.input-sm {
  padding: 0.375rem 0.625rem;
  font-size: 0.8125rem;
  width: auto;
  min-width: 60px;
}

/* Loading */
.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 2rem;
  gap: 0.5rem;
}

.loading-spinner {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.animate-spin {
  animation: spin 1s linear infinite;
}

/* Table */
.table-responsive {
  overflow-x: auto;
}

.lab-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.8125rem;
}

.lab-table thead {
  background: var(--mist);
}

.lab-table th {
  padding: 0.625rem 0.75rem;
  text-align: left;
  font-weight: 600;
  color: var(--ink-soft);
  font-size: 0.6875rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  border-bottom: 1px solid var(--line);
}

.lab-table td {
  padding: 0.625rem 0.75rem;
  border-bottom: 1px solid var(--line);
  vertical-align: middle;
}

.lab-table tr:hover {
  background: var(--mist);
}

/* Action Buttons in Table */
.action-buttons {
  display: flex;
  gap: 0.25rem;
}

.action-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 4px;
  border: 1px solid transparent;
  background: transparent;
  color: var(--ink-soft);
  cursor: pointer;
  transition: all 0.2s ease;
}

.action-btn:hover {
  background: var(--mist);
}

.action-view:hover {
  color: var(--teal);
  border-color: var(--teal-soft);
  background: var(--teal-soft);
}

.action-pdf:hover {
  color: var(--alert);
  border-color: var(--alert-soft);
  background: var(--alert-soft);
}

/* Pagination */
.pagination {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  justify-content: center;
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid var(--line);
}

.page-info {
  font-size: 0.8125rem;
  color: var(--ink-soft);
}

/* Editor */
.editor-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.25rem;
}

.editor-title {
  font-size: 1rem;
  font-weight: 600;
  color: var(--ink);
  margin: 0;
}

.editor-form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.form-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

.form-group.full-width {
  grid-column: 1 / -1;
}

.form-label {
  display: block;
  font-size: 0.8125rem;
  font-weight: 500;
  color: var(--ink);
  margin-bottom: 0.25rem;
}

.required {
  color: var(--alert);
}

.input-wrapper {
  position: relative;
}

.input-icon {
  position: absolute;
  left: 0.75rem;
  top: 50%;
  transform: translateY(-50%);
  width: 1rem;
  height: 1rem;
  color: var(--ink-soft);
}

.input-wrapper textarea + .input-icon {
  top: 0.75rem;
  transform: none;
}

.input-clinical {
  width: 100%;
  padding: 0.5rem 0.75rem;
  border-radius: 6px;
  border: 1px solid var(--line);
  background: var(--paper);
  color: var(--ink);
  font-size: 0.875rem;
  transition: all 0.2s ease;
}

.input-wrapper .input-clinical {
  padding-left: 2.25rem;
}

.input-clinical:focus {
  outline: none;
  border-color: var(--teal);
  box-shadow: 0 0 0 3px var(--teal-soft);
}

.input-clinical:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.input-clinical::placeholder {
  color: var(--ink-soft);
  opacity: 0.6;
}

.field-hint {
  font-size: 0.75rem;
  color: var(--ink-soft);
  margin-top: 0.25rem;
}

.form-actions {
  display: flex;
  gap: 0.75rem;
  flex-wrap: wrap;
  margin-top: 0.5rem;
}

/* Choices */
.choices {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
  margin: 0.75rem 0;
}

.choice-btn {
  padding: 0.375rem 0.75rem;
  border-radius: 6px;
  border: 1px solid var(--line);
  background: var(--paper);
  color: var(--ink);
  font-size: 0.8125rem;
  cursor: pointer;
  transition: all 0.2s ease;
}

.choice-btn:hover {
  background: var(--teal-soft);
  border-color: var(--teal);
}

/* Patient Info Card */
.patient-info-card {
  background: var(--paper);
  border-radius: var(--radius);
  border: 1px solid var(--line);
  padding: 0.75rem 1rem;
  margin: 0.75rem 0;
}

.patient-info-header {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.patient-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--ink);
  flex-shrink: 0;
}

.patient-info {
  display: flex;
  flex-direction: column;
}

.patient-name {
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--ink);
}

.patient-details {
  display: flex;
  flex-wrap: wrap;
  gap: 0.25rem;
  font-size: 0.75rem;
  color: var(--ink-soft);
}

.patient-separator {
  color: var(--line);
}

/* Exam Section */
.exam-section {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  padding: 0.75rem;
  background: var(--mist);
  border-radius: var(--radius);
  margin: 0.5rem 0;
}

.exam-search,
.exam-add {
  display: flex;
  gap: 0.75rem;
  align-items: flex-end;
}

.exam-search .form-group,
.exam-add .form-group {
  flex: 2;
}

.exam-list {
  display: flex;
  flex-direction: column;
  gap: 0.375rem;
  margin: 0.5rem 0;
}

.exam-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.375rem 0.75rem;
  background: var(--teal-soft);
  border-radius: 6px;
  font-size: 0.8125rem;
}

.exam-code {
  font-weight: 600;
  color: var(--teal);
  font-family: monospace;
}

.exam-name {
  flex: 1;
  color: var(--ink);
}

/* Total */
.total {
  text-align: right;
  font-weight: 600;
  font-size: 1rem;
  color: var(--ink);
  margin: 0.5rem 0;
}

/* Detail */
.detail-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 1rem;
}

.detail-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: var(--ink);
  margin: 0;
}

.detail-subtitle {
  font-size: 0.875rem;
  color: var(--ink-soft);
  margin: 0.125rem 0 0 0;
}

.detail-info {
  font-size: 0.875rem;
  color: var(--ink);
  padding: 0.5rem 0;
}

/* Result Section */
.result-section {
  border-top: 1px solid var(--line);
  padding: 0.75rem 0;
}

.result-title {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--ink);
  margin: 0 0 0.25rem 0;
}

/* Cancel Form */
.cancel-form {
  border-top: 1px solid var(--alert-soft);
  padding-top: 1rem;
  margin-top: 0.5rem;
}

/* Audit */
.audit-section {
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid var(--line);
}

.section-title {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--ink);
  margin: 0 0 0.5rem 0;
}

details summary {
  cursor: pointer;
  color: var(--teal);
}

details pre {
  white-space: pre-wrap;
  max-width: 600px;
  overflow-wrap: anywhere;
  font-size: 0.75rem;
  background: var(--mist);
  padding: 0.5rem;
  border-radius: 4px;
}

/* History */
.history-section {
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid var(--line);
}

/* Responsive */
@media (max-width: 1024px) {
  .lab-container {
    padding: 1rem 1.5rem;
  }

  .search-grid {
    grid-template-columns: 1fr 1fr;
  }
}

@media (max-width: 768px) {
  .lab-container {
    padding: 0.75rem;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .header-actions {
    width: 100%;
    justify-content: flex-start;
  }

  .search-grid {
    grid-template-columns: 1fr;
  }

  .form-grid {
    grid-template-columns: 1fr;
  }

  .exam-search,
  .exam-add {
    flex-direction: column;
    align-items: stretch;
  }

  .results-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .lab-tabs {
    gap: 0;
  }

  .tab-link {
    padding: 0.5rem 0.75rem;
    font-size: 0.75rem;
  }

  .types-group {
    flex-direction: column;
    gap: 0.25rem;
  }
}

@media (max-width: 480px) {
  .panel {
    padding: 0.75rem;
  }

  .lab-table th,
  .lab-table td {
    padding: 0.375rem 0.5rem;
    font-size: 0.75rem;
  }

  .detail-header {
    flex-direction: column;
    gap: 0.5rem;
  }

  .form-actions {
    flex-direction: column;
  }

  .form-actions > * {
    width: 100%;
    justify-content: center;
  }

  .pagination {
    flex-wrap: wrap;
  }

  .patient-info-header {
    flex-direction: column;
    align-items: flex-start;
  }
}

/* ---- Indicadores del flujo ---- */
.kpi-strip {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: 0.75rem;
  margin-bottom: 1.25rem;
}
.kpi {
  display: grid;
  grid-template-columns: auto 1fr;
  grid-template-rows: auto auto;
  column-gap: 0.75rem;
  align-items: center;
  text-align: left;
  padding: 0.875rem 1rem;
  background: var(--paper);
  border: 1px solid var(--line);
  border-left: 4px solid var(--kpi-color, var(--teal));
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  cursor: pointer;
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.kpi:hover { transform: translateY(-1px); box-shadow: var(--shadow-card); }
.kpi-icon { grid-row: span 2; width: 1.5rem; height: 1.5rem; color: var(--kpi-color, var(--teal)); }
.kpi-value { font-size: 1.5rem; font-weight: 600; line-height: 1.1; color: var(--ink); }
.kpi-label { font-size: 0.75rem; color: var(--ink-soft); }
.kpi--pendiente { --kpi-color: var(--orange); }
.kpi--agendado { --kpi-color: var(--teal); }
.kpi--en_proceso { --kpi-color: var(--purple); }
.kpi--atendido { --kpi-color: var(--green); }

/* ---- Bandeja de órdenes por atender ---- */
.worklist-panel { border-top: 3px solid var(--orange); }
.worklist-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 0.875rem;
}
.worklist-empty {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 1rem;
  color: var(--green);
  background: var(--green-soft);
  border-radius: 8px;
  font-size: 0.875rem;
}
.worklist-more { margin-top: 0.875rem; }
.order-card {
  display: flex;
  flex-direction: column;
  gap: 0.625rem;
  padding: 0.875rem 1rem;
  border: 1px solid var(--line);
  border-radius: 12px;
  background: var(--paper);
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
.order-card:hover { border-color: var(--teal); box-shadow: var(--shadow-card); }
.order-card-head { display: flex; align-items: center; gap: 0.625rem; }
.order-card-who { display: flex; flex-direction: column; min-width: 0; flex: 1; }
.order-card-who strong { color: var(--ink); font-size: 0.9375rem; }
.order-card-who span { color: var(--ink-soft); font-size: 0.75rem; }
.order-origin {
  font-size: 0.6875rem;
  padding: 0.125rem 0.5rem;
  border-radius: 999px;
  background: var(--navy-soft, var(--mist));
  color: var(--ink);
  white-space: nowrap;
}
.order-studies { display: flex; flex-wrap: wrap; gap: 0.375rem; }
.study-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.375rem;
  padding: 0.25rem 0.625rem 0.25rem 0.25rem;
  border-radius: 999px;
  background: var(--teal-soft);
  color: var(--ink);
  font-size: 0.8125rem;
  font-weight: 500;
}
.study-modality {
  padding: 0.0625rem 0.4375rem;
  border-radius: 999px;
  background: var(--teal);
  color: #fff;
  font-size: 0.625rem;
  letter-spacing: 0.02em;
}
.order-indication {
  margin: 0;
  font-size: 0.8125rem;
  color: var(--ink-soft);
  border-left: 2px solid var(--line);
  padding-left: 0.5rem;
}
.order-card-foot { display: flex; align-items: flex-end; justify-content: space-between; gap: 0.75rem; margin-top: auto; }
.order-meta { display: flex; flex-direction: column; gap: 0.125rem; font-size: 0.75rem; color: var(--ink-soft); min-width: 0; }
.order-meta span { display: inline-flex; align-items: center; gap: 0.25rem; }

/* ---- Barra rápida de estados ---- */
.quick-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  flex-wrap: wrap;
  margin-bottom: 1rem;
}
.state-chips { display: flex; flex-wrap: wrap; gap: 0.375rem; }
.state-chip {
  padding: 0.375rem 0.875rem;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--paper);
  color: var(--ink-soft);
  font-size: 0.8125rem;
  cursor: pointer;
  transition: all 0.15s ease;
}
.state-chip:hover { border-color: var(--teal); color: var(--ink); }
.state-chip--active { background: var(--teal); border-color: var(--teal); color: #fff; }
.filter-count {
  min-width: 1.125rem;
  height: 1.125rem;
  border-radius: 999px;
  background: var(--teal);
  color: #fff;
  font-size: 0.6875rem;
  display: inline-grid;
  place-items: center;
}

/* ---- Estados en tabla ---- */
.row-clickable { cursor: pointer; }
.row-clickable:hover td { background: var(--teal-soft); }
.empty-cell { text-align: center; color: var(--ink-soft); padding: 1.5rem 1rem; }
.state-badge {
  display: inline-block;
  padding: 0.125rem 0.625rem;
  border-radius: 999px;
  font-size: 0.75rem;
  font-weight: 500;
  white-space: nowrap;
}
.state-badge--agendado { background: var(--teal-soft); color: var(--teal-dark, var(--teal)); }
.state-badge--en_proceso { background: var(--purple-soft); color: var(--purple); }
.state-badge--atendido { background: var(--green-soft); color: var(--green); }
.state-badge--anulado { background: var(--alert-soft); color: var(--alert); }

/* ---- Panel lateral ---- */
.drawer-overlay {
  position: fixed;
  inset: 0;
  z-index: 60;
  background: rgba(8, 27, 61, 0.35);
  display: flex;
  justify-content: flex-end;
}
.drawer {
  width: min(820px, 100%);
  height: 100%;
  overflow-y: auto;
  background: var(--mist, #f5f7fa);
  box-shadow: var(--shadow-lg);
  padding: 1.5rem;
}
.drawer > section {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: var(--radius-lg);
  padding: 1.25rem;
}
.drawer-enter-active, .drawer-leave-active { transition: opacity 0.2s ease; }
.drawer-enter-active .drawer, .drawer-leave-active .drawer { transition: transform 0.25s ease; }
.drawer-enter-from, .drawer-leave-to { opacity: 0; }
.drawer-enter-from .drawer, .drawer-leave-to .drawer { transform: translateX(100%); }

/* ---- Stepper del flujo ---- */
.stepper {
  display: flex;
  list-style: none;
  padding: 0;
  margin: 0 0 1.25rem;
}
.step {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.375rem;
  position: relative;
  font-size: 0.75rem;
  color: var(--ink-soft);
}
.step:not(:first-child)::before {
  content: '';
  position: absolute;
  top: 0.8125rem;
  right: 50%;
  width: 100%;
  height: 2px;
  background: var(--line);
  z-index: 0;
}
.step--done:not(:first-child)::before, .step--current:not(:first-child)::before { background: var(--teal); }
.step-dot {
  width: 1.625rem;
  height: 1.625rem;
  border-radius: 50%;
  display: grid;
  place-items: center;
  background: var(--paper);
  border: 2px solid var(--line);
  position: relative;
  z-index: 1;
}
.step--done .step-dot { background: var(--teal); border-color: var(--teal); color: #fff; }
.step--current .step-dot { border-color: var(--teal); color: var(--teal); box-shadow: 0 0 0 4px var(--teal-soft); }
.step--current .step-label { color: var(--ink); font-weight: 600; }

.detail-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.75rem 1.25rem;
  margin: 0 0 1.25rem;
}
.detail-grid dt { font-size: 0.6875rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--ink-soft); }
.detail-grid dd { margin: 0.125rem 0 0; font-size: 0.875rem; color: var(--ink); }
.detail-grid-full { grid-column: 1 / -1; }

@media (max-width: 640px) {
  .drawer { padding: 1rem; }
  .detail-grid { grid-template-columns: 1fr; }
  .worklist-grid { grid-template-columns: 1fr; }
}
</style>
