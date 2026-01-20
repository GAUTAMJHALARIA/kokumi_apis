<template>
	<div class="min-h-screen bg-gray-50 flex items-center justify-center">
		<div class="text-center p-8 bg-white rounded-lg shadow-lg max-w-md">
			<h1 class="text-3xl font-bold text-gray-900 mb-4">🚀 Kokumi Planning</h1>
			<p class="text-gray-600 mb-6">
				Welcome to the Kokumi Planning Portal. Your Vue.js + Frappe UI frontend is working!
			</p>
			<div class="space-y-4">
				<Button variant="solid" @click="$router.push('/test')">
					Go to Test Page
				</Button>
				<p class="text-sm text-gray-500">
					Site: {{ siteName || 'Unknown' }}
				</p>
			</div>
		</div>
	</div>
</template>

<script setup>
import { computed } from 'vue'

const siteName = computed(() => window.site_name || 'Development')
</script>
