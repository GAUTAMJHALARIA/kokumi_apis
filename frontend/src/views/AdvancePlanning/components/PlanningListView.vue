<script setup>
import { inject } from 'vue'

const {
  isListView,
  listDateDisplay,
  navigateList,
  currentListPlans,
  triggerTitle,
  calculateProgress,
  openPlanDetailPopup,
} = inject('productionPlanning')
</script>

<template>
  <div class="p-6 max-w-4xl mx-auto">
    <div
      class="bg-base-100 border border-base-300 rounded-lg p-4 mb-4 flex justify-between items-center shadow-sm"
    >
      <h2 class="text-xl font-bold text-base-content mr-3">{{ listDateDisplay }}</h2>
      <div class="flex gap-2">
        <button class="btn btn-sm btn-ghost border border-base-300" @click="navigateList(-1)">
          ← Prev
        </button>
        <button class="btn btn-sm btn-ghost border border-base-300" @click="navigateList(1)">
          Next →
        </button>
        <button class="btn btn-sm btn-primary border-none" @click="isListView = false">
          Calendar View
        </button>
      </div>
    </div>

    <div v-if="currentListPlans.length === 0" class="text-center py-12 text-base-content/50">
      <svg
        class="w-16 h-16 mx-auto mb-4 opacity-30"
        fill="none"
        stroke="currentColor"
        viewBox="0 0 24 24"
      >
        <path
          stroke-linecap="round"
          stroke-linejoin="round"
          stroke-width="2"
          d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
        ></path>
      </svg>
      No production plans available
    </div>

    <!-- Reuse Plan Design for List View but wider -->
    <div
      v-for="plan in currentListPlans"
      :key="plan.idligne"
      class="bg-base-100 border border-base-200 rounded-lg p-5 mb-4 shadow-sm hover:shadow-md transition-all relative cursor-move"
      :class="{
        'bg-success/10 border-l-4 border-l-success': plan.sapexport === 3,
        'border-l-4 border-l-transparent': plan.sapexport !== 3,
      }"
    >
      <!-- Reuse layout logic nicely suited for linear list -->
      <div class="flex gap-6 items-start">
        <div class="flex-1">
          <div class="flex items-center gap-3 mb-2" @click="openPlanDetailPopup(plan)">
            <div
              class="font-black text-lg text-base-content cursor-pointer"
              @click="triggerTitle(plan)"
            >
              {{ plan.description }} ({{ plan.item_code }})
            </div>
            <span
              v-if="plan.sapexport === 3"
              class="badge badge-success text-base-content font-bold text-xs"
              >DONE</span
            >
          </div>
          <div class="mb-4">
            <span class="font-mono text-sm text-base-content bg-base-300 px-2 py-1 rounded">{{
              plan.itemid
            }}</span>
          </div>
        </div>

        <div class="min-w-[300px]">
          <div class="flex items-end gap-3">
            <div class="flex flex-col items-center min-w-[60px]">
              <span class="text-[10px] font-bold text-base-content uppercase mb-1">EST.</span>
              <div
                class="w-full text-center p-2 bg-base-300 border rounded text-lg font-bold text-base-content border-base-300 hover:border-primary hover:bg-base-300 cursor-pointer transition-colors"
                @click="openPlanDetailPopup(plan)"
              >
                {{ plan.estimate }}
              </div>
            </div>
            <div
              class="flex-1 h-3 bg-base-200 rounded-full overflow-hidden relative mb-3 self-center"
            >
              <div
                class="h-full rounded-full transition-all duration-300"
                :class="
                  plan.actual > plan.estimate
                    ? 'bg-gradient-to-r from-warning to-error'
                    : 'bg-gradient-to-r from-success to-primary'
                "
                :style="{ width: calculateProgress(plan) + '%' }"
              ></div>
            </div>
            <div class="flex flex-col items-center min-w-[60px]">
              <span class="text-[10px] font-bold text-base-content uppercase mb-1">ACTUAL</span>
              <div
                @click="openPlanDetailPopup(plan)"
                class="w-full text-center p-2 border rounded text-lg font-bold cursor-pointer border-base-300 hover:border-primary transition-colors"
                :class="{
                  'text-error bg-error hover:bg-error border-error': plan.actual > plan.estimate,
                  'text-base-content bg-base-300 hover:bg-base-300 border-base-300':
                    plan.actual <= plan.estimate,
                }"
              >
                {{ plan.actual }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
