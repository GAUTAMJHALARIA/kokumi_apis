<script setup>
import { inject } from 'vue'

const { showAI, runAIAnalysis } = inject('productionPlanning')
</script>

<template>
  <transition
    enter-active-class="transition ease-out duration-200"
    enter-from-class="opacity-0 translate-y-2"
    enter-to-class="opacity-100 translate-y-0"
    leave-active-class="transition ease-in duration-150"
    leave-from-class="opacity-100 translate-y-0"
    leave-to-class="opacity-0 translate-y-2"
  >
    <div
      v-if="showAI"
      class="absolute right-4 z-[60] w-80 bg-base-100 border border-base-300 rounded-xl shadow-xl flex flex-col max-h-[60vh]"
      style="top: 180px"
    >
      <div class="p-4 border-b border-base-300 bg-gradient-to-br from-warning/20 to-warning/5">
        <h3 class="font-semibold text-lg text-base-content">Production AI Analysis</h3>
      </div>
      <div class="p-4 overflow-y-auto flex-1">
        <button class="btn btn-primary w-full mb-4" @click="runAIAnalysis">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
            <path d="M12 2L13.09 8.26L19 9L13.09 9.74L12 16L10.91 9.74L5 9L10.91 8.26L12 2Z" />
          </svg>
          Analyze with Gemma 3
        </button>

        <div class="space-y-4">
          <div>
            <div class="font-semibold mb-2">Quick Analysis</div>
            <div class="text-sm opacity-80 leading-relaxed">
              Click "Analyze with Gemma 3" to get intelligent insights about your production
              schedule, bottlenecks, and optimization opportunities.
            </div>
          </div>
          <div>
            <div class="font-semibold mb-2">What AI Can Help With</div>
            <ul class="text-sm opacity-80 leading-relaxed list-disc list-inside">
              <li>Identify production patterns</li>
              <li>Predict potential delays</li>
              <li>Suggest optimal scheduling</li>
              <li>Analyze variance trends</li>
              <li>Resource optimization</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  </transition>
</template>
