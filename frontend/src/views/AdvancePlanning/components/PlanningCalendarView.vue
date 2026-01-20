<script setup>
import { inject } from 'vue'

const {
  weekDays,
  today,
  getDayOpenOrders,
  switchToListView,
  getDayPlans,
  onDrop,
  onDragStart,
  openPlanDetailPopup,
  triggerTitle,
  calculateProgress,
  isAnomaly,
} = inject('productionPlanning')
</script>

<template>
  <div class="p-4 overflow-x-auto flex-1 h-full min-h-0">
    <!-- Calendar Grid -->
    <div
      class="grid gap-3 min-w-[100%] h-[92%]"
      style="grid-template-columns: repeat(7, minmax(180px, 1fr))"
    >
      <!-- Dynamic Days (Mocking a week view based on data or fixed range) -->
      <div
        v-for="day in weekDays"
        :key="day.dateStr"
        class="bg-base-100 border rounded-lg overflow-hidden shadow-sm flex flex-col min-w-[220px] transition-all hover:shadow-md group h-full max-h-full"
        :class="day.dateStr === today ? 'border-warning border-2' : 'border-base-300'"
      >
        <!-- Day Header -->
        <div
          class="p-4 text-center border-b border-base-200 cursor-pointer bg-base-300 transition-colors relative text-base-content shrink-0"
          @click="switchToListView(day)"
        >
          <div class="font-semibold text-sm mb-1">{{ day.weekday }}</div>
          <div class="text-lg font-bold">{{ day.dayNum }}</div>
          <span
            v-if="getDayOpenOrders(day.dateStr) > 0"
            class="absolute top-2 right-2 text-[9px] font-bold px-1.5 py-0.5 rounded-full"
          >
            {{ getDayOpenOrders(day.dateStr) }}
          </span>
        </div>

        <!-- Plans Container -->
        <div
          class="p-4 flex-1 bg-base-100 relative min-h-0 overflow-y-auto no-scrollbar"
          @dragover.prevent
          @drop="onDrop($event, day)"
        >
          <div
            v-if="getDayPlans(day.dateStr).length === 0"
            class="flex flex-col items-center h-full text-base-content/50 py-8"
          >
            <svg
              class="w-10 h-10 mb-2 opacity-50"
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
            <span class="text-xs">No production plans available</span>
          </div>

          <div
            v-for="plan in getDayPlans(day.dateStr)"
            :key="plan.idligne"
            class="bg-base-100 border border-base-300 rounded-lg p-3 mb-4 transition-all hover:shadow-md hover:-translate-y-0.5 relative"
            :class="{
              'bg-success/10 border-l-4 border-l-success border-t-success/20 border-r-success/20 border-b-success/20 opacity-90 cursor-default':
                plan.sapexport === 3,
              'border-l-4 border-l-base-300 cursor-move': plan.sapexport !== 3 && !isAnomaly(plan),
              'border-l-4 border-l-warning bg-base-200': isAnomaly(plan) && plan.sapexport !== 3,
            }"
            :draggable="plan.sapexport !== 3"
            @dragstart="onDragStart($event, plan)"
          >
            <!-- Plan Header -->
            <div class="flex justify-between items-start mb-3" @click="openPlanDetailPopup(plan)">
              <div
                class="font-black text-sm text-base-content leading-snug cursor-pointer line-clamp-3"
                @click="triggerTitle(plan)"
                :title="plan.description"
              >
                {{ plan.description }} ({{ plan.item_code }})
              </div>
            </div>

            <!-- PID/Meta -->
            <div class="flex justify-between items-center mb-3">
              <span class="font-mono text-xs text-base-content bg-base-300 px-2 py-1 rounded">
                {{ plan.itemid }}
              </span>
              <span
                v-if="plan.sapexport === 3"
                class="bg-success text-base-content text-[10px] uppercase font-bold px-1.5 py-0.5 rounded"
              >
                DONE
              </span>
            </div>

            <!-- Progress Section -->
            <div class="flex items-center gap-3">
              <!-- EST -->
              <div
                class="flex flex-col items-center min-w-[50px]"
                @click="openPlanDetailPopup(plan)"
              >
                <span class="text-[10px] font-medium text-base-content uppercase mb-1">EST.</span>
                <div
                  class="w-full text-center p-2 bg-base-300 border rounded text-sm font-bold text-base-content hover:bg-base-300 border-base-300 hover:border-primary transition-colors cursor-pointer"
                >
                  {{ plan.estimate }}
                </div>
              </div>

              <!-- Bar -->
              <div class="flex-1 h-2 bg-base-200 rounded-full overflow-hidden relative">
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

              <!-- ACT -->
              <div
                class="flex flex-col items-center min-w-[50px]"
                @click="openPlanDetailPopup(plan)"
              >
                <span class="text-[10px] font-medium text-base-content uppercase mb-1">ACTUAL</span>
                <div
                  class="w-full text-center p-2 border rounded text-sm font-bold text-base-content cursor-pointer border-base-300 hover:border-primary transition-colors"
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

            <!-- Variance Pill (Optional enhancement) -->
            <div v-if="plan.actual > 0" class="mt-2 text-right"></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
