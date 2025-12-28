<script setup>
import { inject, ref } from 'vue'

const {
  showPlanDetailPopup,
  selectedPlanForDetail,
  planDetailPopupRef,
  startPlanDetailDrag,
  closePlanDetailPopup,
} = inject('productionPlanning')

const activeTab = ref('Details')
</script>

<template>
  <Teleport to="body">
    <div
      v-if="showPlanDetailPopup"
      class="fixed inset-0 z-[10000] bg-black/50 text-base-content"
      @mousedown.self="closePlanDetailPopup"
    >
      <div
        ref="planDetailPopupRef"
        class="bg-base-200 rounded-lg shadow-2xl border border-primary overflow-hidden flex flex-col fixed"
        style="
          width: 1100px;
          height: 800px;
          resize: both;
          min-width: 900px;
          min-height: 700px;
          max-width: 95vw;
          max-height: 90vh;
          top: 50%;
          left: 50%;
          transform: translate(-50%, -50%);
        "
        @mousedown.stop
      >
        <!-- Header -->
        <div
          class="bg-base-300 text-base-content px-4 py-2 flex justify-between items-center shrink-0 cursor-grab active:cursor-grabbing select-none"
          @mousedown="startPlanDetailDrag"
        >
          <div class="flex items-center gap-3">
            <button
              class="w-6 h-6 rounded-full border-2 border-base-content flex items-center justify-center hover:bg-base-content/10 transition-colors"
              @click="closePlanDetailPopup"
            >
              <svg
                xmlns="http://www.w3.org/2000/svg"
                fill="none"
                viewBox="0 0 24 24"
                stroke-width="3"
                stroke="currentColor"
                class="w-3 h-3"
              >
                <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>

            <div class="flex items-center gap-1">
              <div
                class="bg-base-300 px-2 py-0.5 rounded text-[10px] font-bold border border-base-content"
              >
                03
              </div>
              <div
                class="bg-base-300 px-2 py-0.5 rounded text-[10px] font-bold border border-base-content"
              >
                122
              </div>
            </div>

            <div class="ml-2 flex flex-col leading-tight">
              <span class="text-[9px] font-bold opacity-60 uppercase tracking-wider"
                >PLA5104947</span
              >
              <span class="text-sm font-extrabold uppercase truncate max-w-[400px]">
                {{ selectedPlanForDetail?.description }}
              </span>
            </div>
          </div>

          <div class="flex items-center gap-6">
            <div class="flex items-center gap-4 border-r border-base-content pr-6">
              <button class="hover:text-warning transition-colors" title="Calculator">
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  class="w-5 h-5"
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                >
                  <path
                    stroke-linecap="round"
                    stroke-linejoin="round"
                    stroke-width="2"
                    d="M9 7h6m0 10v-3m-3 3h.01M9 17h.01M9 14h.01M12 14h.01M15 11h.01M12 11h.01M9 11h.01M7 21h10a2 2 0 002-2V5a2 2 0 00-2-2H7a2 2 0 00-2 2v14a2 2 0 002 2z"
                  />
                </svg>
              </button>
              <div class="flex items-center gap-1.5 opacity-80 cursor-pointer hover:opacity-100">
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  class="w-5 h-5"
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                >
                  <path
                    stroke-linecap="round"
                    stroke-linejoin="round"
                    stroke-width="2"
                    d="M4 6h16M4 10h16M4 14h16M4 18h16"
                  />
                </svg>
                <span class="text-[10px] font-bold uppercase">Batch View</span>
              </div>
              <button class="hover:text-success transition-colors">
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  class="w-5 h-5 text-success"
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                >
                  <path
                    stroke-linecap="round"
                    stroke-linejoin="round"
                    stroke-width="2"
                    d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
                  />
                </svg>
              </button>
              <button class="hover:text-info transition-colors">
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  class="w-5 h-5"
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                >
                  <path
                    stroke-linecap="round"
                    stroke-linejoin="round"
                    stroke-width="2"
                    d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
                  />
                </svg>
              </button>
              <button class="flex items-center gap-1 hover:text-warning transition-colors">
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  class="w-5 h-5"
                  fill="none"
                  viewBox="0 0 24 24"
                  stroke="currentColor"
                >
                  <path
                    stroke-linecap="round"
                    stroke-linejoin="round"
                    stroke-width="2"
                    d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z"
                  />
                </svg>
                <span class="text-[10px] font-bold uppercase">Print BOM</span>
              </button>
            </div>
          </div>
        </div>

        <!-- Scrollable Content -->
        <div class="flex-1 overflow-y-auto p-6 bg-base-200 space-y-8 no-scrollbar">
          <!-- Top Controls Row -->
          <div class="flex items-stretch gap-4 justify-between">
            <!-- Production Cycle -->
            <div
              class="flex-1 max-w-[140px] border rounded-xl p-3 flex flex-col items-center justify-between bg-base-200 shadow-sm"
            >
              <span
                class="text-[10px] font-extrabold text-base-content uppercase text-center leading-tight"
                >Production Cycle</span
              >
              <div class="relative w-full mt-2">
                <div
                  class="w-full bg-base-200 border rounded-lg py-3 text-center text-sm font-bold text-base-content"
                >
                  0h05
                </div>
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  class="w-4 h-4 text-primary absolute right-2 top-1/2 -translate-y-1/2"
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
              </div>
            </div>

            <!-- Mixer Size -->
            <div
              class="flex-1 max-w-[140px] border rounded-xl p-3 flex flex-col items-center justify-between bg-base-200 shadow-sm"
            >
              <span
                class="text-[10px] font-extrabold text-base-content uppercase text-center leading-tight"
                >Mixer Size</span
              >
              <input
                type="text"
                class="w-full mt-2 bg-base-200 border rounded-lg py-3 text-center text-sm font-bold text-base-content focus:border-primary outline-none"
                :value="selectedPlanForDetail?.mixerSize"
              />
            </div>

            <!-- UOM -->
            <div
              class="flex-1 max-w-[180px] border rounded-xl p-3 flex flex-col items-center justify-between bg-base-200 shadow-sm"
            >
              <span
                class="text-[10px] font-extrabold text-base-content uppercase text-center leading-tight"
                >UOM</span
              >
              <div class="flex flex-col items-center mt-2 gap-1 w-full">
                <span
                  class="bg-info text-base-content px-6 py-0.5 rounded text-[10px] font-black uppercase tracking-widest"
                  >Ctn</span
                >
                <div class="w-full bg-info/10 border border-info rounded-lg py-1 px-2 text-center">
                  <div class="text-[8px] font-bold text-info uppercase opacity-60">Per Box</div>
                  <div class="text-[11px] font-black text-info">60.000000</div>
                </div>
              </div>
            </div>

            <!-- Plan Date -->
            <div
              class="flex-1 max-w-[180px] border-primary border-2 rounded-xl p-3 flex flex-col items-center justify-between bg-base-100 shadow-sm relative"
            >
              <span
                class="text-[10px] font-extrabold text-base-content uppercase text-center leading-tight"
                >Plan Date</span
              >
              <div class="w-full mt-2 flex flex-col items-center">
                <div
                  class="bg-info text-base-content px-4 py-0.5 rounded-full text-[9px] font-black uppercase tracking-wider mb-1"
                >
                  Thursday
                </div>
                <div class="text-[14px] font-black text-base-content">
                  {{ selectedPlanForDetail?.plandate }}
                </div>
              </div>
            </div>

            <!-- Planned Qty -->
            <div
              class="flex-1 max-w-[140px] border-primary border-2 rounded-xl p-3 flex flex-col items-center justify-between bg-base-100 shadow-sm h-full"
            >
              <span
                class="text-[10px] font-extrabold text-base-content uppercase text-center leading-tight"
                >Planned Qty</span
              >
              <div class="text-[20px] font-black text-info mt-2">
                {{ selectedPlanForDetail?.estimate }}
              </div>
            </div>

            <!-- Final Qty Comparison -->
            <div
              class="flex-1 border border-base-300 rounded-xl p-4 bg-base-100 shadow-sm min-w-[250px] relative"
            >
              <div
                class="absolute top-2 left-1/2 -translate-x-1/2 text-[11px] font-black text-base-content uppercase tracking-wider"
              >
                Final Qty
              </div>
              <div class="flex justify-around items-end h-full mt-4 border-t border-base-300 pt-2">
                <div class="flex flex-col items-center">
                  <div class="text-[9px] font-bold text-base-content uppercase mb-1">Box</div>
                  <div class="w-16 h-0.5 bg-info rounded-full"></div>
                </div>
                <div class="flex flex-col items-center">
                  <div class="text-[9px] font-bold text-base-content uppercase mb-1">Unit</div>
                  <div class="w-16 h-0.5 bg-info rounded-full"></div>
                </div>
                <div class="flex flex-col items-center">
                  <div class="text-[9px] font-bold text-base-content uppercase mb-1">Wastage</div>
                  <div class="w-16 h-0.5 bg-info rounded-full"></div>
                </div>
              </div>
            </div>
          </div>

          <!-- Breadcrumb Step Bar / Tabs -->
          <div class="flex items-center w-full px-2">
            <div class="flex-1 flex items-center h-10 select-none cursor-pointer">
              <!-- 1. Details -->
              <div
                @click="activeTab = 'Details'"
                class="relative flex-1 flex items-center justify-center text-[9px] font-extrabold uppercase h-full rounded-l-lg clip-chevron-right pr-4 transition-colors duration-200"
                :class="
                  activeTab === 'Details'
                    ? 'bg-warning text-base-content border-b-4 border-warning'
                    : 'bg-info text-base-content hover:bg-info/80'
                "
              >
                <div class="flex items-center gap-2">
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    class="w-3 h-3"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path
                      stroke-linecap="round"
                      stroke-linejoin="round"
                      stroke-width="2"
                      d="M4 6h16M4 12h16M4 18h16"
                    />
                  </svg>
                  Details
                </div>
              </div>

              <!-- 2. Usage -->
              <div
                @click="activeTab = 'Usage'"
                class="relative flex-1 flex items-center justify-center text-[9px] font-extrabold uppercase h-full clip-chevron-both px-6 transition-colors duration-200"
                :class="
                  activeTab === 'Usage'
                    ? 'bg-warning text-base-content border-b-4 border-warning'
                    : 'bg-info text-base-content hover:bg-info/80'
                "
              >
                <div class="flex items-center gap-2">
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    class="w-3 h-3"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path
                      stroke-linecap="round"
                      stroke-linejoin="round"
                      stroke-width="2"
                      d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"
                    />
                  </svg>
                  Usage
                </div>
              </div>

              <!-- 3. Customers -->
              <div
                @click="activeTab = 'Customers'"
                class="relative flex-1 flex items-center justify-center text-[9px] font-extrabold uppercase h-full clip-chevron-both px-6 transition-colors duration-200"
                :class="
                  activeTab === 'Customers'
                    ? 'bg-warning text-base-content border-b-4 border-warning'
                    : 'bg-info text-base-content hover:bg-info/80'
                "
              >
                <div class="flex items-center gap-2">
                  <span
                    class="w-3 h-3 rounded-full border border-base-300 flex items-center justify-center text-[8px]"
                    >?</span
                  >
                  Customers
                </div>
              </div>

              <!-- 4. Run Bom -->
              <div
                @click="activeTab = 'Run Bom'"
                class="relative flex-1 flex items-center justify-center text-[9px] font-extrabold uppercase h-full clip-chevron-both px-6 transition-colors duration-200"
                :class="
                  activeTab === 'Run Bom'
                    ? 'bg-warning text-base-content border-b-4 border-warning'
                    : 'bg-info text-base-content hover:bg-info/80'
                "
              >
                Run Bom
              </div>

              <!-- 5. Add Final Quantity -->
              <div
                @click="activeTab = 'Add Final Quantity'"
                class="relative flex-1 flex items-center justify-center text-[9px] font-extrabold uppercase h-full clip-chevron-both px-6 text-center transition-colors duration-200"
                :class="
                  activeTab === 'Add Final Quantity'
                    ? 'bg-warning text-base-content border-b-4 border-warning'
                    : 'bg-info text-base-content hover:bg-info/80'
                "
              >
                Add Final Quantity
              </div>

              <!-- 6. Transaction -->
              <div
                @click="activeTab = 'Transaction'"
                class="relative flex-1 flex items-center justify-center text-[9px] font-extrabold uppercase h-full rounded-r-lg clip-chevron-left pl-6 transition-colors duration-200"
                :class="
                  activeTab === 'Transaction'
                    ? 'bg-warning text-base-content border-b-4 border-warning'
                    : 'bg-info text-base-content hover:bg-info/80'
                "
              >
                Transaction
              </div>
            </div>
          </div>

          <!-- Main Split Body -->
          <div class="flex gap-10" v-if="activeTab === 'Details'">
            <!-- Left Section: Production Data -->
            <div class="flex-1 space-y-4">
              <div class="bg-base-100 border border-base-300 rounded-2xl p-6 shadow-sm space-y-6">
                <div class="grid grid-cols-3 gap-6">
                  <!-- Time Start -->
                  <div>
                    <div
                      class="text-[10px] font-black text-info uppercase mb-2 tracking-widest text-center"
                    >
                      Time Start
                    </div>
                    <div class="flex items-center gap-2">
                      <div class="flex flex-col items-center">
                        <input
                          type="text"
                          class="w-12 h-10 border-2 rounded-lg text-center font-black text-lg focus:border-primary outline-none"
                          value="6"
                        />
                        <span class="text-[10px] font-bold text-base-content mt-1 uppercase"
                          >H</span
                        >
                      </div>
                      <div class="flex flex-col items-center">
                        <input
                          type="text"
                          class="w-12 h-10 border-2 rounded-lg text-center font-black text-lg focus:border-primary outline-none"
                          value="0"
                        />
                        <span class="text-[10px] font-bold text-base-content mt-1 uppercase"
                          >M</span
                        >
                      </div>
                      <div
                        class="w-10 h-10 bg-info/20 rounded-lg border-2 border-info/20 flex items-center justify-center"
                      >
                        <svg
                          xmlns="http://www.w3.org/2000/svg"
                          class="w-5 h-5 text-primary"
                          fill="none"
                          viewBox="0 0 24 24"
                          stroke="currentColor"
                        >
                          <path
                            stroke-linecap="round"
                            stroke-linejoin="round"
                            stroke-width="3"
                            d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"
                          />
                        </svg>
                      </div>
                    </div>
                  </div>

                  <!-- Prod Order -->
                  <div>
                    <div
                      class="text-[10px] font-black text-info uppercase mb-2 tracking-widest text-center"
                    >
                      Prod Order
                    </div>
                    <div
                      class="w-full h-10 border-2 border-base-300 rounded-lg bg-base-100 flex items-center justify-center overflow-hidden"
                    >
                      <input
                        type="text"
                        class="w-full h-full text-center font-bold text-base-content outline-none px-2"
                        value="PL202512"
                      />
                    </div>
                    <div
                      class="text-[8px] font-bold text-base-content mt-1 uppercase text-center flex justify-between px-2"
                    >
                      <span>Start</span>
                      <span>Finish</span>
                    </div>
                  </div>

                  <!-- Pcs Per Hour -->
                  <div>
                    <div
                      class="text-[10px] font-black text-info uppercase mb-2 tracking-widest text-center"
                    >
                      Pcs Per Hour
                    </div>
                    <div
                      class="w-full h-10 border-2 border-base-300 rounded-lg flex items-center justify-center font-black text-base-content bg-base-100"
                    >
                      209.3
                    </div>
                  </div>
                </div>
              </div>

              <!-- Comment Box -->
              <div
                class="bg-base-100 border border-base-300 rounded-2xl p-6 shadow-sm relative h-40 flex flex-col"
              >
                <div class="flex justify-between items-center mb-2">
                  <span class="text-xs font-black text-base-content uppercase tracking-widest"
                    >Comment:</span
                  >
                  <a
                    href="#"
                    class="text-[11px] font-black text-primary hover:underline flex items-center gap-1"
                  >
                    Document
                    <svg
                      xmlns="http://www.w3.org/2000/svg"
                      class="w-3 h-3"
                      fill="none"
                      viewBox="0 0 24 24"
                      stroke="currentColor"
                    >
                      <path
                        stroke-linecap="round"
                        stroke-linejoin="round"
                        stroke-width="2"
                        d="M15.172 7l-6.586 6.586a2 2 0 102.828 2.828l6.414-6.586a4 4 0 00-5.656-5.656l-6.415 6.585a6 6 0 108.486 8.486L20.5 13"
                      />
                    </svg>
                  </a>
                </div>
                <textarea
                  class="flex-1 w-full p-0 border-none outline-none resize-none text-xs text-base-content bg-transparent"
                  placeholder="Type comments here..."
                  >{{ selectedPlanForDetail?.printedComments }}</textarea
                >
              </div>

              <!-- Project Selection -->
              <div class="py-2 border-b border-base-300">
                <div class="flex items-center gap-4">
                  <span
                    class="text-[10px] font-extrabold text-primary uppercase tracking-widest min-w-fit"
                    >Project</span
                  >
                  <div class="flex-1 h-px bg-base-300"></div>
                  <div class="text-[10px] font-bold text-base-content italic">None selected</div>
                </div>
              </div>

              <!-- Bottom Action Buttons -->
              <div class="flex gap-4">
                <button
                  class="flex-1 h-14 bg-base-200 border rounded-xl flex items-center justify-center gap-2 hover:bg-base-300 transition-colors shadow-sm active:scale-95 duration-100"
                >
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    class="w-6 h-6 text-primary"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path
                      stroke-linecap="round"
                      stroke-linejoin="round"
                      stroke-width="2"
                      d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z"
                    />
                    <path
                      stroke-linecap="round"
                      stroke-linejoin="round"
                      stroke-width="2"
                      d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"
                    />
                  </svg>
                  <div class="flex flex-col items-start leading-none gap-0.5">
                    <span class="text-[9px] font-black text-info uppercase">Building</span>
                    <span class="text-[9px] font-black text-info uppercase">Graph</span>
                  </div>
                </button>
                <button
                  class="flex-1 h-14 bg-base-200 border rounded-xl flex items-center justify-center gap-2 hover:bg-base-300 transition-colors shadow-sm active:scale-95 duration-100"
                >
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    class="w-6 h-6 text-primary"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path
                      stroke-linecap="round"
                      stroke-linejoin="round"
                      stroke-width="2"
                      d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"
                    />
                  </svg>
                  <div class="flex flex-col items-start leading-none gap-0.5">
                    <span class="text-[9px] font-black text-info uppercase">Packing</span>
                    <span class="text-[9px] font-black text-info uppercase">Labels</span>
                  </div>
                </button>
                <button
                  class="flex-1 h-14 bg-base-200 border rounded-xl flex items-center justify-center gap-2 hover:bg-base-300 transition-colors shadow-sm active:scale-95 duration-100"
                >
                  <svg
                    xmlns="http://www.w3.org/2000/svg"
                    class="w-6 h-6 text-primary"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                  >
                    <path
                      stroke-linecap="round"
                      stroke-linejoin="round"
                      stroke-width="2"
                      d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"
                    />
                  </svg>
                  <div class="flex flex-col items-start leading-none gap-0.5">
                    <span class="text-[9px] font-black text-info uppercase">Night Packing</span>
                    <span class="text-[9px] font-black text-info uppercase opacity-70">Labels</span>
                  </div>
                </button>
              </div>
            </div>

            <!-- Right Section: Analysis & Summary -->
            <div class="w-[380px] space-y-10 pr-4">
              <!-- Metrics Table -->
              <div class="space-y-5 bg-base-100 p-4 border rounded-xl shadow-sm">
                <div
                  class="flex justify-between items-center text-[11px] font-bold text-base-content uppercase tracking-wider"
                >
                  <span>OnHand</span>
                  <span class="text-base-content font-mono">1231.000000</span>
                </div>
                <div
                  class="flex justify-between items-center text-[11px] font-bold text-base-content uppercase tracking-wider"
                >
                  <span>Recommended</span>
                  <span class="text-base-content/40 font-black">?</span>
                </div>
                <div
                  class="flex justify-between items-center text-[11px] font-bold text-base-content uppercase tracking-wider"
                >
                  <span>Forecast</span>
                  <span class="text-base-content">/ Week</span>
                </div>
                <div
                  class="flex justify-between items-center text-[11px] font-bold text-base-content uppercase tracking-wider border-b border-base-300 pb-2"
                >
                  <span>Weigh Up By</span>
                  <span class="text-base-content"></span>
                </div>
              </div>

              <!-- Consolidation Note -->
              <div
                class="text-center py-6 text-[13px] font-black text-info uppercase leading-tight opacity-90 tracking-tighter"
              >
                No Multi Items<br />Consolidation
              </div>

              <!-- Quantity Options -->
              <div class="bg-base-200 border border-base-300 rounded-3xl p-6 shadow-sm mt-auto">
                <div
                  class="text-[9px] font-black text-base-content uppercase text-center mb-5 tracking-widest opacity-70"
                >
                  Active Quantity Planning Option:
                </div>
                <div class="flex justify-center gap-2">
                  <button
                    class="bg-success text-base-content px-4 py-2 rounded-full text-[9px] font-black uppercase tracking-tight hover:bg-success/80 transition-colors shadow-sm"
                  >
                    Min Order
                  </button>
                  <button
                    class="bg-info text-base-content px-4 py-2 rounded-full text-[9px] font-black uppercase tracking-tight hover:bg-info/80 transition-colors shadow-sm"
                  >
                    Min Stock
                  </button>
                  <button
                    class="bg-warning text-base-content px-4 py-2 rounded-full text-[9px] font-black uppercase tracking-tight hover:bg-warning/80 transition-colors shadow-sm"
                  >
                    Max Stock
                  </button>
                </div>
              </div>

              <!-- Issues Tag -->
              <div class="flex justify-center">
                <div
                  class="border-2 border-base-300 rounded-xl px-6 py-3 flex flex-col items-center shadow-inner bg-base-200"
                >
                  <span class="text-[10px] font-black text-info uppercase leading-none opacity-60"
                    >Tagged As</span
                  >
                  <span
                    class="text-[10px] font-black text-info uppercase leading-none mt-1.5 tracking-tight"
                    >Potential Issues</span
                  >
                </div>
              </div>
            </div>

            <!-- Final Qty Display (Right Pillar) -->
            <div
              class="w-[100px] flex flex-col items-center justify-center border-4 border-base-300 rounded-3xl p-4 bg-base-200 shadow-xl h-52 self-center mr-2"
            >
              <div
                class="text-[11px] font-black text-base-content uppercase text-center leading-tight"
              >
                Final Qty
              </div>
              <div class="text-[32px] font-black text-info mt-4 leading-none">0</div>
            </div>
          </div>

          <!-- Other Tabs Placeholders -->
          <div v-else class="flex flex-col items-center justify-center p-20 opacity-50">
            <h2 class="text-3xl font-black uppercase tracking-widest text-base-content/50">
              {{ activeTab }}
            </h2>
            <p class="mt-4 text-xs font-bold uppercase tracking-wider">Page Under Construction</p>
          </div>
        </div>

        <!-- Sticky Footer / Metadata -->
        <div
          class="bg-base-200 border-t border-base-300 px-8 py-3 flex justify-between items-center shrink-0 shadow-inner"
        >
          <div class="flex items-center gap-8">
            <div
              class="flex flex-col items-center justify-center border-2 border-base-300 rounded-xl p-1.5 bg-base-100 min-w-[50px] shadow-sm"
            >
              <span class="text-[9px] font-black text-base-content/40 uppercase leading-none"
                >MRP Status</span
              >
              <span class="text-[18px] font-black text-base-content leading-none mt-1.5">3</span>
            </div>
            <div class="text-[10px] font-bold text-base-content/50 space-y-1">
              <div class="flex items-center gap-3">
                <span class="w-20 opacity-60 uppercase text-[9px] font-black">Created On</span>
                <span class="text-base-content font-mono">22/11/2025 2:14:25 PM</span>
              </div>
              <div class="flex items-center gap-3">
                <span class="w-20 opacity-60 uppercase text-[9px] font-black">Last Update</span>
                <span class="text-base-content font-mono">22/11/2025 10:47:15 PM</span>
              </div>
              <div class="flex items-center gap-3">
                <span class="w-20 opacity-60 uppercase text-[9px] font-black">Planned By</span>
                <span class="text-base-content font-black uppercase">{{
                  selectedPlanForDetail?.plannedBy || 'M'
                }}</span>
              </div>
            </div>
          </div>

          <div class="flex gap-4">
            <button
              class="btn btn-primary btn-outline font-black text-[11px] px-10 py-3 h-auto min-h-0 uppercase tracking-[0.2em] rounded-xl shadow-md transition-all active:scale-95"
              @click="closePlanDetailPopup"
            >
              Save and Close
            </button>
          </div>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.clip-chevron-right {
  clip-path: polygon(0% 0%, 90% 0%, 100% 50%, 90% 100%, 0% 100%);
}
.clip-chevron-both {
  clip-path: polygon(0% 0%, 90% 0%, 100% 50%, 90% 100%, 0% 100%, 10% 50%);
}
.clip-chevron-left {
  clip-path: polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%, 10% 50%);
}
</style>
