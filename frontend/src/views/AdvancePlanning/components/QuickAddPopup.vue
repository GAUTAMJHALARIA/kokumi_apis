<template>
  <Teleport to="body">
    <div
      v-if="showQuickAddPopup"
      class="fixed inset-0 z-[9999] bg-black/40"
      @mousedown.self="closeQuickAddPopup"
    >
      <div
        ref="quickAddPopupRef"
        class="bg-base-100 rounded-lg shadow-2xl border border-primary overflow-hidden flex flex-col fixed"
        style="
          width: 1000px;
          height: 700px;
          resize: both;
          min-width: 500px;
          min-height: 400px;
          max-width: 95vw;
          max-height: 90vh;
          top: 50%;
          left: 50%;
          transform: translate(-50%, -50%);
        "
      >
        <div
          class="bg-primary text-primary-content px-4 py-2 flex justify-between items-center shrink-0 cursor-grab active:cursor-grabbing select-none"
          @mousedown="startQuickAddDrag"
        >
          <div class="flex items-center gap-4">
            <button
              class="btn btn-square btn-sm btn-ghost hover:bg-primary-content/10"
              @click="closeQuickAddPopup"
            >
              <svg
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                stroke-width="2"
                stroke="currentColor"
                class="w-5 h-5"
              >
                <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
            <div class="flex items-center gap-2">
              <svg
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                stroke-width="1.5"
                stroke="currentColor"
                class="w-5 h-5"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  d="M2.25 15a4.5 4.5 0 004.5 4.5H18a3.75 3.75 0 001.332-7.257 3 3 0 00-3.758-3.848 5.25 5.25 0 00-10.233 2.33A4.502 4.502 0 002.25 15z"
                />
              </svg>
              <span class="text-sm font-bold uppercase tracking-wider"
                >FMP7_Planning - Generate PO</span
              >
            </div>
          </div>

          <div class="flex items-center gap-6 text-[10px] font-semibold opacity-80">
            <span>Date Number: 739593</span>
            <span>Week Start: 8/12/2025</span>
          </div>
        </div>

        <!-- Toolbar / Filter Bar -->
        <div class="bg-base-100 border-b border-base-300 px-6 py-4 flex flex-col gap-4 shrink-0">
          <div class="flex justify-between items-center">
            <!-- Planned By Section -->
            <div class="flex items-center gap-3">
              <div class="relative">
                <div
                  class="absolute -top-3 left-3 bg-base-100 px-2 text-[8px] font-bold text-primary z-10"
                >
                  Planned By
                </div>
                <div
                  class="flex items-center gap-2 border border-primary rounded px-3 py-1.5 min-w-[200px] bg-warning/5"
                >
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    viewBox="0 0 20 20"
                    fill="currentColor"
                    class="w-3.5 h-3.5 text-warning"
                  >
                    <path
                      fill-rule="evenodd"
                      d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a.75.75 0 000 1.5h.253a.25.25 0 01.244.304l-.459 2.066A1.75 1.75 0 0010.747 15H11a.75.75 0 000-1.5h-.253a.25.25 0 01-.244-.304l.459-2.066A1.75 1.75 0 009.253 9H9z"
                      clip-rule="evenodd"
                    />
                  </svg>
                  <span class="text-xs font-semibold text-warning">Enter Your Name...</span>
                </div>
              </div>

              <div class="flex items-center gap-2 ml-4">
                <div
                  class="w-5 h-5 rounded-full border-2 border-primary flex items-center justify-center"
                >
                  <div class="w-2 h-2 rounded-full bg-primary/40 animate-pulse"></div>
                </div>
                <span class="text-xs font-bold text-base-content/60 uppercase"
                  >{{ filteredQuickAddItems.length }} Found Product</span
                >
              </div>
            </div>

            <!-- Tabs & Search -->
            <div class="flex items-center gap-6">
              <div class="flex border-b border-base-300">
                <button class="px-5 py-2 text-xs font-bold text-primary border-b-2 border-primary">
                  All
                </button>
                <button class="px-5 py-2 text-xs font-bold text-base-content/40 hover:text-primary">
                  Favorites
                </button>
              </div>
              <div class="relative">
                <input
                  v-model="quickAddSearchText"
                  type="text"
                  placeholder="Search Name..."
                  class="input input-sm input-bordered w-64 bg-base-200/50 border-base-300 focus:bg-base-100 transition-all font-semibold text-xs"
                />
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  viewBox="0 0 20 20"
                  fill="currentColor"
                  class="w-3.5 h-3.5 absolute right-3 top-1/2 -translate-y-1/2 text-base-content/40"
                >
                  <path
                    fill-rule="evenodd"
                    d="M9 3.5a5.5 5.5 0 100 11 5.5 5.5 0 000-11zM2 9a7 7 0 1112.452 4.391l3.328 3.329a.75.75 0 11-1.06 1.06l-3.329-3.328A7 7 0 012 9z"
                    clip-rule="evenodd"
                  />
                </svg>
              </div>
            </div>
          </div>
        </div>

        <!-- Main Content Area -->
        <div class="flex-1 overflow-hidden flex flex-col bg-base-100">
          <!-- Day Headers (Aligned with grid) -->
          <div class="bg-base-100 px-6 py-2 shrink-0 border-b border-base-300">
            <div class="flex h-10 items-stretch">
              <div class="w-[350px] shrink-0"></div>
              <div class="w-[1px] bg-base-200"></div>
              <div class="w-24 shrink-0"></div>
              <div class="flex-1 flex gap-1 ml-2">
                <div
                  v-for="day in weekDays"
                  :key="day.dateStr"
                  class="flex-1 flex flex-col items-center justify-center bg-base-300 text-base-content py-1 rounded-sm"
                >
                  <div class="text-[8px] font-bold uppercase opacity-80 leading-none mb-1">
                    {{ day.weekday }}
                  </div>
                  <div class="text-[10px] font-extrabold leading-none">
                    {{ day.dayNum.split(' ')[0] }} {{ day.dayNum.split(' ')[1] }}
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Item Cards List -->
          <div class="flex-1 overflow-y-auto px-6 py-6 space-y-8 bg-base-100">
            <div
              v-for="(item, index) in filteredQuickAddItems"
              :key="index"
              class="bg-base-100 rounded border border-base-300 shadow-sm flex overflow-hidden relative min-h-[250px]"
            >
              <!-- Left: Item Info Section -->
              <div
                class="w-[350px] shrink-0 p-5 border-r border-base-200 flex flex-col justify-between"
              >
                <div>
                  <div class="flex items-center gap-2 mb-3">
                    <div
                      class="px-2 py-0.5 bg-info text-info-content text-[8px] font-extrabold rounded uppercase tracking-wider"
                    >
                      Trending
                    </div>
                    <span class="text-[10px] font-mono text-primary/60 font-bold">{{
                      item.code
                    }}</span>
                  </div>
                  <h4 class="font-extrabold text-[15px] text-primary leading-tight mb-6">
                    {{ item.desc }} ({{ item.item_code }})
                  </h4>
                </div>

                <!-- Metrics Grid -->
                <div class="border-t border-base-200 pt-5">
                  <div
                    class="grid grid-cols-4 gap-2 text-center text-[7px] font-extrabold text-base-content/40 uppercase tracking-tight"
                  >
                    <div class="border-b border-base-100 pb-1">ON HAND</div>
                    <div class="border-b border-base-100 pb-1">TO PRODUCE</div>
                    <div class="border-b border-base-100 pb-1">WK UNIT AVG</div>
                    <div class="border-b border-base-100 pb-1">INTERSTATE</div>
                  </div>
                  <div class="grid grid-cols-4 gap-2 text-center mt-2 items-center">
                    <div
                      class="text-xs font-bold"
                      :class="parseFloat(item.onHand) < 0 ? 'text-error' : 'text-base-content'"
                    >
                      {{ item.onHand || '0.0' }}
                    </div>
                    <div class="text-sm font-bold text-base-content/40">?</div>
                    <div class="text-[10px] font-bold text-base-content"></div>
                    <div class="text-[10px] font-bold text-base-content"></div>
                  </div>
                </div>
              </div>

              <!-- Right: Data Grid Section -->
              <div class="flex-1 bg-base-100 relative">
                <div class="flex h-full">
                  <!-- Row Labels -->
                  <div
                    class="w-24 bg-base-100 flex flex-col text-[8px] font-extrabold text-base-content/40 py-2 border-r border-base-200 uppercase tracking-tighter select-none shrink-0"
                  >
                    <div class="h-8 flex items-center px-4">Forecast</div>
                    <div class="h-8 flex items-center px-4">Fresh BC</div>
                    <div class="h-8 flex items-center px-4">SO</div>
                    <div class="h-8 flex items-center px-4">Planning</div>
                    <div class="h-10 flex items-center px-4 mt-auto">Export Status</div>
                    <div class="h-10 flex items-center px-4">Total Plan</div>
                  </div>

                  <!-- Day Grid -->
                  <div class="flex-1 flex gap-1 p-2 bg-base-100 relative">
                    <div
                      v-for="day in weekDays"
                      :key="day.dateStr"
                      class="flex-1 flex flex-col gap-0.5 group/day relative"
                    >
                      <!-- Today Indicator Line -->
                      <div
                        v-if="day.dateStr === today"
                        class="absolute inset-y-0 -left-[1px] w-[2px] border-l border-dashed border-primary z-20 pointer-events-none"
                      ></div>
                      <!-- Vertical Grid Lines -->
                      <div class="absolute inset-y-0 -right-[2px] w-[1px] bg-base-100 z-0"></div>
                      <!-- Data Cells -->
                      <div
                        class="h-8 bg-base-200/20 rounded-xs flex items-center justify-center text-[9px] font-bold text-base-content/60 border border-transparent hover:border-base-300 transition-colors"
                      >
                        {{ getForecastValue(item.code, day.dateStr) }}
                      </div>
                      <div
                        class="h-8 bg-base-200/10 rounded-xs border border-transparent flex items-center justify-center text-[9px] font-bold text-base-content/40"
                      >
                        {{ getFreshBCValue(item.code, day.dateStr) }}
                      </div>
                      <div class="h-8 flex items-center px-0.5 relative group/bar">
                        <div
                          v-if="getSOValue(item.code, day.dateStr)"
                          class="w-full h-5 bg-info/60 rounded-sm flex items-center justify-center text-[8px] font-bold text-info-content"
                        >
                          {{ getSOValue(item.code, day.dateStr) }}
                        </div>
                      </div>
                      <div class="h-8 flex items-center px-0.5 relative group/bar">
                        <div
                          v-if="getExistingPlanValue(item.code, day.dateStr)"
                          class="w-full h-5 bg-primary/90 rounded-sm flex items-center justify-center text-[8px] font-bold text-primary-content"
                        >
                          {{ getExistingPlanValue(item.code, day.dateStr) }}
                        </div>
                      </div>
                      <!-- Total Plan Checkbox -->
                      <div class="h-10 flex items-center justify-center">
                        <input
                          type="checkbox"
                          :checked="isItemDaySelected(item.code, day.dateStr)"
                          @change="toggleItemDay(item, day.dateStr)"
                          class="checkbox checkbox-xs checkbox-primary rounded-full border-base-400"
                        />
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Footer Area -->
        <div
          class="bg-base-100 border-t border-base-300 px-8 py-3 flex justify-between items-center text-[9px] font-extrabold text-base-content/40 shrink-0 uppercase tracking-widest"
        >
          <div>AVERAGE STOCK ON HAND: WEEK</div>
          <div class="flex items-center gap-8">
            <div class="flex items-center gap-3">
              <div class="w-5 h-3 bg-info/60 rounded-xs"></div>
              <span>Sales Order (SO)</span>
            </div>
            <div class="flex items-center gap-3">
              <div class="w-5 h-3 bg-primary/90 rounded-xs"></div>
              <span>Production Plan</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<script setup>
import { inject } from 'vue'

const {
  showQuickAddPopup,
  closeQuickAddPopup,
  quickAddPopupRef,
  startQuickAddDrag,
  filteredQuickAddItems,
  quickAddSearchText,
  weekDays,
  today,
  getForecastValue,
  getFreshBCValue,
  getSOValue,
  getExistingPlanValue,
  isItemDaySelected,
  toggleItemDay,
} = inject('productionPlanning')
</script>
