<template>
  <div class="bg-base-100 border-b border-base-300 shadow-sm shrink-0 flex flex-col">
    <!-- Top Row: Filters & Tools -->
    <div class="flex items-center p-2 gap-4 min-h-[60px]">
      <!-- Filters Group -->
      <div class="flex gap-4 items-center flex-1">
        <!-- Item Group -->
        <div class="flex flex-col gap-1 min-w-[80px] ml-2">
          <span class="text-[10px] text-base-content/60 uppercase font-semibold tracking-wide"
            >Item Group</span
          >
          <select
            v-model="selectedItemGroup"
            class="select select-ghost select-xs w-full font-bold text-base-content -ml-2 h-6 min-h-0"
            @change="updateFilters"
          >
            <option disabled value="">Select Item Group</option>
            <option v-for="item in itemGroups" :key="item.name" :value="item.name">
              {{ item.name }}
            </option>
          </select>
        </div>
        <div class="divider divider-horizontal m-0 h-8 self-center"></div>

        <!-- Whs -->
        <div class="flex flex-col gap-1 min-w-[60px]">
          <span class="text-[10px] text-base-content/60 uppercase font-semibold tracking-wide"
            >Whs</span
          >
          <select
            class="select select-ghost select-xs w-full font-bold text-base-content -ml-2 h-6 min-h-0"
          >
            <option>Credit</option>
            <option>VIC</option>
            <option>COMO</option>
          </select>
        </div>

        <div class="divider divider-horizontal m-0 h-8 self-center"></div>

        <!-- PorMtd -->
        <div class="flex flex-col gap-1 min-w-[50px] cursor-pointer group" @click="togglePorMtd">
          <span
            class="text-[10px] text-base-content/60 uppercase font-semibold tracking-wide group-hover:text-primary transition-colors"
            >PorMtd</span
          >
          <div class="font-bold text-sm">{{ porMtd }}</div>
        </div>
        <div class="divider divider-horizontal m-0 h-8 self-center"></div>

        <!-- Status -->
        <div
          class="flex flex-col gap-1 min-w-[100px] cursor-pointer group"
          @click="toggleFreshStatus"
        >
          <span
            class="text-[10px] text-base-content/60 uppercase font-semibold tracking-wide group-hover:text-primary transition-colors"
            >Fresh/Stored</span
          >
          <div class="font-bold text-sm">{{ freshStatus }}</div>
        </div>
        <div class="divider divider-horizontal m-0 h-8 self-center"></div>

        <!-- Workbench -->
        <div class="flex flex-col gap-1 min-w-[70px]">
          <span class="text-[10px] text-base-content/60 uppercase font-semibold tracking-wide"
            >Workbench</span
          >
          <div class="font-bold text-sm">999</div>
        </div>
        <div class="divider divider-horizontal m-0 h-8 self-center"></div>

        <!-- UOM -->
        <div class="flex flex-col gap-1 min-w-[70px]">
          <span class="text-[10px] text-base-content/60 uppercase font-semibold tracking-wide"
            >UOM Display</span
          >
          <select
            v-model="selectedUOM"
            class="select select-ghost select-xs w-full font-bold text-base-content -ml-2 h-6 min-h-0"
            @change="updateFilters"
          >
            <option disabled value="">Select UOM</option>
            <option v-for="uom in uoms" :key="uom.name" :value="uom.name">
              {{ uom.name }}
            </option>
          </select>
        </div>

        <div class="divider divider-horizontal m-0 h-8 self-center"></div>
      </div>

      <!-- Toolbar Icons -->
      <div class="flex gap-4 items-center shrink-0 border-l border-base-200 pl-4">
        <!-- Planning Group -->
        <div
          class="relative flex flex-col items-center justify-end h-10 px-2 cursor-pointer group hover:bg-base-200/50 rounded transition-colors"
          @click="togglePlanningPopup"
        >
          <div class="flex gap-2 items-end mb-1 z-10">
            <!-- Icon 1: Box with Globe -->
            <div class="relative">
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
                  d="M21 7.5l-9-5.25L3 7.5m18 0l-9 5.25m9-5.25v9l-9 5.25M3 7.5l9 5.25M3 7.5v9l9 5.25m0-9v9"
                />
              </svg>
              <svg
                xmlns="http://www.w3.org/2000/svg"
                viewBox="0 0 20 20"
                fill="currentColor"
                class="w-3 h-3 absolute -top-1 -right-1 text-info"
              >
                <path
                  fill-rule="evenodd"
                  d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-5.5-2.5a2.5 2.5 0 11-5 0 2.5 2.5 0 015 0zM10 12a5.99 5.99 0 00-4.793 2.39A9.948 9.948 0 0110 15c1.126 0 2.2-.184 3.167-.52A6 6 0 0010 12z"
                  clip-rule="evenodd"
                />
              </svg>
            </div>

            <!-- Icon 2: Box -->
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
                d="M21 7.5l-9-5.25L3 7.5m18 0l-9 5.25m9-5.25v9l-9 5.25M3 7.5l9 5.25M3 7.5v9l9 5.25m0-9v9"
              />
            </svg>

            <!-- Icon 3: Calendar - Independently Clickable -->
            <div class="relative" @click.stop="openQuickAddPopup">
              <svg
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                stroke-width="1.5"
                stroke="currentColor"
                class="w-5 h-5 hover:text-warning transition-colors"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  d="M6.75 3v2.25M17.25 3v2.25M3 13.5h18M5.25 7.5h13.5a2.25 2.25 0 012.25 2.25v10.5a2.25 2.25 0 01-2.25 2.25H5.25a2.25 2.25 0 01-2.25-2.25V9.75A2.25 2.25 0 015.25 7.5z"
                />
              </svg>
              <!-- Pencil hint -->
              <svg
                xmlns="http://www.w3.org/2000/svg"
                viewBox="0 0 20 20"
                fill="currentColor"
                class="w-3 h-3 absolute -bottom-1 -right-1 text-warning"
              >
                <path
                  d="M5.433 13.917l1.262-3.155A4 4 0 017.58 9.42l6.92-6.918a2.121 2.121 0 013 3l-6.92 6.918c-.383.383-.84.685-1.343.886l-3.154 1.262a.5.5 0 01-.65-.65z"
                />
                <path
                  d="M3.5 5.75c0-.69.56-1.25 1.25-1.25H10A.75.75 0 0010 3H4.75A2.75 2.75 0 002 5.75v9.5A2.75 2.75 0 004.75 18h9.5A2.75 2.75 0 0017 15.25V10a.75.75 0 00-1.5 0v5.25c0 .69-.56 1.25-1.25 1.25h-9.5c-.69 0-1.25-.56-1.25-1.25v-9.5z"
                />
              </svg>
            </div>
          </div>

          <!-- Label -->
          <span
            class="text-[10px] font-bold text-base-content/80 group-hover:text-primary transition-colors"
            >Planning</span
          >

          <!-- Brackets -->
          <div
            class="absolute bottom-1 left-0 w-2 h-2 border-l border-b border-base-content/30"
          ></div>
          <div
            class="absolute bottom-1 right-0 w-2 h-2 border-r border-b border-base-content/30"
          ></div>
        </div>
        <button
          class="btn btn-ghost btn-sm btn-circle tooltip tooltip-bottom"
          data-tip="Timeline"
        >
          <svg
            xmlns="http://www.w3.org/2000/svg"
            class="h-5 w-5"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"
            />
          </svg>
        </button>
        <button
          class="btn btn-ghost btn-sm btn-circle tooltip tooltip-bottom"
          data-tip="Pivot Report"
        >
          <svg
            xmlns="http://www.w3.org/2000/svg"
            class="h-5 w-5"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M3 10h18M3 14h18m-9-4v8m-7 0h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z"
            />
          </svg>
        </button>
      </div>
    </div>

    <!-- Sub Header -->
    <div class="bg-primary px-4 py-1.5 flex justify-between items-center text-primary-content">
      <div class="font-mono font-bold text-sm tracking-tight opacity-90">
        # BWB6522 | Production View
      </div>
      <div class="text-xs font-bold uppercase tracking-wider opacity-75">Work Orders</div>
    </div>
  </div>

  <div class="border-b border-base-300 mt-2"></div>

  <header class="bg-base-100 border-b border-base-300 shadow-sm p-4 shrink-0 mt-3">
    <div class="flex flex-wrap gap-4 items-center">
      <!-- Search & Filter -->
      <div class="flex gap-2 flex-1 min-w-[300px]">
        <input
          v-model="searchText"
          type="text"
          class="input input-bordered w-full focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary/10 transition-all text-sm"
          placeholder="Search production plans..."
        />
        <button
          class="btn btn-ghost border border-base-300 bg-base-100 text-primary hover:bg-base-200"
          @click="searchText = ''"
        >
          Clear
        </button>
        <select
          v-model="filterMode"
          class="select select-bordered min-w-[160px] focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary/10 text-base-content"
        >
          <option value="all">All Items</option>
          <option value="open">Open Orders</option>
          <option value="highVariance">High Variance (50%+)</option>
          <option value="completed">Completed</option>
        </select>
      </div>

      <!-- Actions -->
      <div class="flex gap-2">
        <button class="btn btn-primary border-none gap-2" @click="toggleAI">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 2L13.09 8.26L19 9L13.09 9.74L12 16L10.91 9.74L5 9L10.91 8.26L12 2Z" />
          </svg>
          AI Insights
        </button>
        <button
          class="btn btn-ghost border border-base-300 bg-base-100 text-primary hover:bg-base-200"
          @click="exportData"
        >
          Export
        </button>
      </div>
    </div>
  </header>
</template>

<script setup>
import { inject } from 'vue'

const {
  searchText,
  filterMode,
  toggleAI,
  togglePlanningPopup,
  openQuickAddPopup,
  togglePorMtd,
  toggleFreshStatus,
  porMtd,
  freshStatus,
  exportData,
  selectedItemGroup,
  selectedUOM,
  fetchPlanningItems,
  itemGroups,
  uoms,
} = inject('productionPlanning')

const updateFilters = () => {
  fetchPlanningItems()
}
</script>
