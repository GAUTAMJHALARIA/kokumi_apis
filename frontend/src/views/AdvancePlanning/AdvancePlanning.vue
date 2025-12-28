<template>
  <div class="flex flex-col h-screen overflow-hidden bg-base-200 relative" data-theme="light">
    <PlanningHeader />

    <!-- AI Panel -->
    <AIPanel />

    <!-- Main Content Area -->
    <main class="flex-1 relative overflow-hidden flex flex-col min-h-0 bg-base-100">
      <PlanningListView v-if="isListView" />
      <PlanningCalendarView v-else />
    </main>

    <!-- Popups -->
    <PlanningItemsPopup />
    <AddItemPopup />
    <QuickAddPopup />
    <PlanDetailPopup />
  </div>
</template>

<script setup>
import { provide } from 'vue'
import { useProductionPlanning } from '@/composables/useProductionPlanning'

// Components
import PlanningHeader from './components/PlanningHeader.vue'
import AIPanel from './components/AIPanel.vue'
import PlanningItemsPopup from './components/PlanningItemsPopup.vue'
import AddItemPopup from './components/AddItemPopup.vue'
import QuickAddPopup from './components/QuickAddPopup.vue'
import PlanDetailPopup from './components/PlanDetailPopup.vue'
import PlanningCalendarView from './components/PlanningCalendarView.vue'
import PlanningListView from './components/PlanningListView.vue'

// Initialize State
const planning = useProductionPlanning()

// Provide state to all child components
provide('productionPlanning', planning)

// Destructure reactive state for top-level use
const { isListView } = planning
</script>

<style>
/* Custom Scrollbar for horizontal scrolling */
.overflow-x-auto::-webkit-scrollbar {
  height: 8px;
}
.overflow-x-auto::-webkit-scrollbar-track {
  background: #f1f1f1;
}
.overflow-x-auto::-webkit-scrollbar-thumb {
  background: #c1c1c1;
  border-radius: 4px;
}
.overflow-x-auto::-webkit-scrollbar-thumb:hover {
  background: #a8a8a8;
}

/* Hide scrollbar utility */
.no-scrollbar::-webkit-scrollbar {
  display: none;
}
.no-scrollbar {
  -ms-overflow-style: none;
  scrollbar-width: none;
}
</style>
