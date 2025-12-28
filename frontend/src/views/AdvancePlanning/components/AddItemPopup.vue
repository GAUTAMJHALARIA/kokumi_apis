<template>
  <Teleport to="body">
    <div
      v-if="showAddItemPopup"
      class="fixed inset-0 z-[9999] bg-black/40"
      @click.self="closeAddItemPopup"
      @mousemove="onAddItemDrag"
      @mouseup="stopAddItemDrag"
      @mouseleave="stopAddItemDrag"
    >
      <div
        ref="addItemPopupRef"
        class="bg-base-100 p-0 rounded-lg shadow-2xl border border-primary overflow-hidden resize absolute flex flex-col"
        style="width: 800px; height: auto; top: 20%; left: 30%"
        @mousedown.stop
      >
        <!-- Header -->
        <div
          class="bg-neutral text-neutral-content px-4 py-2 flex justify-between items-center cursor-grab active:cursor-grabbing select-none"
          @mousedown="startAddItemDrag"
        >
          <div class="flex items-center gap-2">
            <button
              class="btn btn-circle btn-xs btn-ghost text-neutral-content"
              @click="closeAddItemPopup"
            >
              ✕
            </button>
            <div class="text-sm font-bold">
              <span class="opacity-70">Description</span>
              <span class="ml-2 text-neutral-content">{{ selectedItem?.desc }}</span>
            </div>
          </div>
          <div class="text-xs font-mono">
            On Hand: <span class="font-bold">{{ selectedItem?.onHand }}</span>
          </div>
        </div>

        <!-- Body -->
        <div class="p-6 bg-base-200">
          <div class="grid grid-cols-2 gap-4 mb-4">
            <!-- Left Col -->
            <div class="space-y-4">
              <!-- Production Time -->
              <div class="bg-base-100 p-3 rounded border border-base-300">
                <h3 class="font-bold text-base-content/50 mb-2">Production Time</h3>
                <div class="flex items-center gap-2">
                  <span class="text-xs text-base-content/50">Time Start</span>
                  <input
                    type="text"
                    class="input input-sm input-bordered w-16 text-center"
                    placeholder="06"
                  />
                  <input type="text" class="input input-sm input-bordered w-16 text-center" />
                  <button class="btn btn-xs btn-square">D</button>
                  <span class="text-xs text-info cursor-pointer"
                    >&lt;&lt;q TimeStampStart&gt;&gt;</span
                  >
                </div>
                <div class="flex justify-center gap-8 mt-1 text-xs text-base-content/50">
                  <span>H</span><span>M</span>
                </div>
              </div>

              <!-- Additional Notes -->
              <div class="bg-base-100 p-3 rounded border border-base-300 h-32 flex flex-col">
                <h3 class="font-bold text-base-content/50 mb-2">Additional Planning Notes</h3>
                <textarea
                  class="textarea textarea-ghost resize-none flex-1 p-1 text-sm"
                  placeholder="Add comment..."
                ></textarea>
              </div>
            </div>

            <!-- Right Col -->
            <div class="space-y-4">
              <div class="grid grid-cols-2 gap-2">
                <!-- Plan Date -->
                <div class="bg-base-100 p-3 rounded border border-base-300">
                  <div class="relative">
                    <flat-pickr
                      v-model="planDate"
                      :config="flatpickrConfig"
                      :class="[
                        'w-full border rounded px-3 pt-5 pb-2 text-base-content focus:outline-none',
                        'border-primary-content focus:border-primary',
                      ]"
                      placeholder=" "
                      @on-open="isFocusedDate = true"
                      @on-close="isFocusedDate = false"
                    />
                    <label
                      :class="[
                        'absolute left-3 text-base-content transition-all pointer-events-none',
                        planDate || isFocusedDate
                          ? 'top-2 text-[12px] font-normal text-base-content/50'
                          : 'top-3.5 text-[16px] font-bold text-base-content/50',
                      ]"
                    >
                      Plan Date
                    </label>
                    <span class="text-info text-xs cursor-pointer absolute right-3 top-3">↺</span>
                  </div>
                </div>

                <!-- Qty Planned -->
                <div class="bg-base-100 p-3 rounded border border-base-300 col-span-2">
                  <div class="flex justify-between mb-2 text-base-content/50">
                    <h3 class="font-bold text-base-content/50">Qty Planned</h3>
                    <span class="text-info text-xs cursor-pointer">↺</span>
                  </div>
                  <div class="flex gap-2">
                    <div class="flex-1">
                      <label class="label-text text-xs text-base-content/50 block text-center mb-1"
                        >Unit</label
                      >
                      <input
                        v-model="qtyPlannedUnit"
                        type="text"
                        class="input input-bordered input-sm w-full text-right"
                      />
                    </div>
                    <div class="flex-1">
                      <label class="label-text text-xs text-base-content/50 block text-center mb-1"
                        >Box</label
                      >
                      <input
                        v-model="qtyPlannedBox"
                        type="text"
                        class="input input-bordered input-sm w-full text-right font-bold"
                      />
                    </div>
                    <div class="flex-1">
                      <label class="label-text text-xs text-base-content/50 block text-center mb-1"
                        >Mix</label
                      >
                      <input
                        v-model="qtyPlannedMix"
                        type="text"
                        class="input input-bordered input-sm w-full text-right"
                      />
                    </div>
                    <div class="flex-1">
                      <label class="label-text text-xs text-base-content/50 block text-center mb-1"
                        >Block</label
                      >
                      <input
                        v-model="qtyPlannedBlock"
                        type="text"
                        class="input input-bordered input-sm w-full text-right"
                      />
                    </div>
                  </div>
                </div>
              </div>

              <div class="grid grid-cols-3 gap-2">
                <!-- Mixer Size -->
                <div class="bg-base-100 p-3 rounded border border-base-300">
                  <h3 class="font-bold text-base-content/50 mb-2 text-xs">Mixer Size</h3>
                  <input
                    v-model="mixerSize"
                    type="text"
                    class="input input-ghost input-sm w-full font-bold p-0"
                  />
                </div>

                <!-- Printed Comments -->
                <div class="bg-base-100 p-3 rounded border border-base-300 col-span-2">
                  <h3 class="font-bold text-base-content/50 mb-1 text-xs">Printed Comments</h3>
                  <textarea
                    v-model="printedComments"
                    class="textarea textarea-bordered textarea-xs w-full h-12"
                  ></textarea>
                </div>
              </div>
            </div>
          </div>

          <!-- Action Buttons -->
          <div class="flex justify-between items-center mt-6">
            <div></div>
            <div class="flex gap-2 items-center">
              <div class="mr-4 flex flex-col gap-1">
                <label class="text-xs text-base-content/50 font-semibold">Planned By</label>
                <input
                  v-model="plannedBy"
                  type="text"
                  class="input input-bordered input-sm w-48"
                  placeholder="Enter name"
                />
              </div>
              <button class="btn btn-neutral btn-sm" @click="closeAddItemPopup">Cancel</button>
              <button class="btn btn-primary btn-sm text-base-content" @click="addItemToPlan">
                Add to Plan
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<script setup>
import { inject, watch, ref, nextTick } from 'vue'
import flatPickr from 'vue-flatpickr-component'
import 'flatpickr/dist/flatpickr.css'

const {
  showAddItemPopup,
  selectedItem,
  addItemPopupRef,
  onAddItemDrag,
  stopAddItemDrag,
  startAddItemDrag,
  closeAddItemPopup,
  planDate,
  qtyPlannedUnit,
  qtyPlannedBox,
  qtyPlannedMix,
  qtyPlannedBlock,
  mixerSize,
  printedComments,
  plannedBy,
  flatpickrConfig,
  isFocusedDate,
  addItemToPlan,
} = inject('productionPlanning')

const updatingFromMix = ref(false)
const updatingFromUnit = ref(false)

watch(qtyPlannedMix, (newVal) => {
  if (updatingFromUnit.value) return

  if (newVal === '' || newVal === null || newVal === undefined) {
    updatingFromMix.value = true
    qtyPlannedUnit.value = ''
    qtyPlannedBox.value = '0.0'
    nextTick(() => {
      updatingFromMix.value = false
    })
    return
  }

  const mixVal = parseFloat(newVal)
  if (!isNaN(mixVal) && mixVal >= 0) {
    updatingFromMix.value = true
    qtyPlannedUnit.value = String(mixVal * 50)
    qtyPlannedBox.value = String(mixVal)
    nextTick(() => {
      updatingFromMix.value = false
    })
  }
})

watch(qtyPlannedUnit, (newVal) => {
  if (updatingFromMix.value) return

  if (newVal === '' || newVal === null || newVal === undefined) {
    updatingFromUnit.value = true
    qtyPlannedMix.value = '0'
    qtyPlannedBox.value = '0.0'
    nextTick(() => {
      updatingFromUnit.value = false
    })
    return
  }

  const unitVal = parseFloat(newVal)
  if (!isNaN(unitVal) && unitVal >= 0) {
    updatingFromUnit.value = true
    const calculatedMix = Math.ceil(unitVal / 50)
    qtyPlannedMix.value = String(calculatedMix)
    qtyPlannedBox.value = String(calculatedMix)
    nextTick(() => {
      updatingFromUnit.value = false
    })
  }
})
</script>
