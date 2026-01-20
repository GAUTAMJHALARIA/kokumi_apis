<script setup>
import { inject } from 'vue'

const {
  showPlanningPopup,
  onPlanningDrag,
  stopPlanningDrag,
  planningPopupRef,
  startPlanningDrag,
  togglePlanningPopup,
  planningItems,
  openAddItemPopup,
} = inject('productionPlanning')
</script>

<template>
  <div
    v-if="showPlanningPopup"
    class="fixed inset-0 z-50 flex items-center justify-center bg-black/50"
    @mousemove="onPlanningDrag"
    @mouseup="stopPlanningDrag"
    @mouseleave="stopPlanningDrag"
  >
    <div
      ref="planningPopupRef"
      class="bg-base-100 shadow-2xl border border-primary rounded-xl resize flex flex-col absolute"
      style="width: 70vw; height: 70vh; max-width: 100vw; overflow: auto; top: 10%; left: 15%"
      @mousedown.stop
    >
      <!-- Window Header -->
      <div
        class="bg-base-200 border-b border-base-300 flex justify-between items-center px-4 py-1 shrink-0 select-none cursor-grab active:cursor-grabbing"
        @mousedown="startPlanningDrag"
      >
        <div class="flex items-center gap-2 text-sm font-semibold text-base-content/70">
          <span class="text-xs">▼</span> FMP7_Planning - 3
        </div>
        <div class="flex gap-4 text-base-content/50">
          <button class="hover:text-base-content" @click="togglePlanningPopup">✕</button>
        </div>
      </div>

      <!-- Toolbar -->
      <div class="bg-base-100 border-b border-base-200 flex items-center px-4 py-3 shrink-0 gap-6">
        <button
          class="btn btn-ghost btn-xs text-primary font-normal hover:bg-primary/10 normal-case"
        >
          <span class="text-lg">✖</span>
        </button>
        <div class="h-8 border-r border-base-300"></div>

        <!-- Tool Items -->
        <div class="flex items-center gap-8">
          <div class="flex flex-col items-center gap-1 cursor-pointer group">
            <div class="w-6 h-6 border-2 border-primary rounded-sm"></div>
            <span class="text-[10px] text-primary font-medium group-hover:text-primary-focus"
              >Refresh Items View</span
            >
          </div>
          <div class="h-8 border-r border-base-300"></div>

          <div class="flex flex-col items-center gap-1 cursor-pointer group">
            <span class="text-sm font-semibold text-base-content/70 group-hover:text-primary"
              >View All</span
            >
          </div>
          <div class="h-8 border-r border-base-300"></div>

          <div class="flex flex-col items-center gap-1 cursor-pointer group">
            <span class="text-sm font-semibold text-base-content/70 group-hover:text-primary"
              >EOQ</span
            >
          </div>
          <div class="h-8 border-r border-base-300"></div>

          <div class="flex flex-col items-center gap-1 cursor-pointer group">
            <span class="text-sm font-semibold text-base-content/70 group-hover:text-primary"
              >Stock Left</span
            >
            <span class="text-[8px] text-info absolute ml-10 -mt-2">↺</span>
          </div>
          <div class="h-8 border-r border-base-300"></div>

          <div class="flex flex-col items-center gap-1 cursor-pointer group">
            <span class="text-sm font-semibold text-base-content/70 group-hover:text-primary"
              >To Produce</span
            >
            <span class="text-[8px] text-info absolute ml-12 -mt-2">↺</span>
          </div>
          <div class="h-8 border-r border-base-300"></div>

          <div class="flex flex-col items-center gap-1 cursor-pointer group">
            <span class="text-sm font-semibold text-base-content/70 group-hover:text-primary"
              >Wk Unit</span
            >
          </div>
        </div>
      </div>

      <!-- Search Bar -->
      <div class="bg-base-200/50 p-2 border-b border-base-200 shrink-0">
        <input
          type="text"
          placeholder="Search..."
          class="input input-sm w-full max-w-xs bg-base-100 border-base-300 focus:outline-none focus:border-primary placeholder-base-content/40 text-base-content"
        />
      </div>

      <!-- Table Content -->
      <div class="flex-1 overflow-auto bg-base-100">
        <table class="table table-xs table-pin-rows w-full">
          <thead>
            <tr class="bg-primary text-primary-content">
              <th class="w-8 rounded-none bg-primary text-primary-content"></th>
              <th
                class="font-bold text-[11px] uppercase tracking-wide bg-primary text-primary-content"
              >
                Item Code
              </th>
              <th
                class="font-bold text-[11px] uppercase tracking-wide bg-primary text-primary-content min-w-[400px]"
              >
                Description
              </th>
              <th
                class="font-bold text-[11px] uppercase tracking-wide w-12 text-center bg-primary text-primary-content"
              >
                Print
              </th>
              <th
                class="font-bold text-[11px] uppercase tracking-wide text-right bg-primary text-primary-content"
              >
                On Hand
              </th>
              <th
                class="font-bold text-[11px] uppercase tracking-wide text-right bg-primary text-primary-content"
              >
                Commited
              </th>
              <th
                class="font-bold text-[11px] uppercase tracking-wide text-right bg-primary text-primary-content"
              >
                On Order
              </th>
              <th
                class="bg-secondary text-secondary-content font-bold text-[11px] uppercase tracking-wide"
              >
                Interstates
              </th>
              <th
                class="bg-primary text-primary-content font-bold text-[11px] uppercase tracking-wide"
              >
                Week Left
              </th>
              <th
                class="bg-primary text-primary-content font-bold text-[11px] uppercase tracking-wide"
              >
                To Produce
              </th>
              <th
                class="bg-primary text-primary-content font-bold text-[11px] uppercase tracking-wide"
              >
                Weekly Average
              </th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="(item, index) in planningItems"
              :key="index"
              class="border-b border-base-200 hover:bg-base-200/50 text-base-content font-medium transition-colors"
            >
              <td class="p-1">
                <button
                  class="btn btn-xs btn-square btn-primary text-primary-content rounded-sm h-5 w-5 min-h-0 border-none"
                  @click.stop="openAddItemPopup(item)"
                >
                  ➜
                </button>
              </td>
              <td class="py-2">{{ item.item_code }}</td>
              <td class="py-2">{{ item.desc }} ({{ item.code }})</td>
              <td class="py-2 text-center">{{ item.print }}</td>
              <td class="py-2 text-right text-primary">{{ item.onHand }}</td>
              <td class="py-2 text-right text-primary">{{ item.committed }}</td>
              <td class="py-2 text-right text-primary">{{ item.onOrder }}</td>
              <td class="py-2 text-right"></td>
              <td class="py-2"></td>
              <td class="py-2"></td>
              <td class="py-2"></td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Footer status -->
      <div
        class="bg-base-200 border-t border-base-300 p-1 px-4 text-[10px] text-base-content/60 font-bold uppercase shrink-0"
      >
        AVERAGE STOCK ON HAND: WEEK
      </div>
    </div>
  </div>
</template>
