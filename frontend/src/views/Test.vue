<template>
	<div class="min-h-screen bg-blue-50 p-8">
		<div class="max-w-2xl mx-auto">
			<div class="bg-white rounded-xl shadow-lg p-6 mb-6">
				<h1 class="text-2xl font-bold text-blue-900 mb-4">✅ Test Page Working!</h1>
				<p class="text-gray-600 mb-4">
					This is a simple test page to verify that the Vue Router and Frappe UI integration is working correctly.
				</p>
				<div class="space-y-3">
					<div class="flex items-center gap-2">
						<span class="text-green-500">●</span>
						<span>Vue.js is loaded</span>
					</div>
					<div class="flex items-center gap-2">
						<span class="text-green-500">●</span>
						<span>Frappe UI components available</span>
					</div>
					<div class="flex items-center gap-2">
						<span class="text-green-500">●</span>
						<span>Router navigation working</span>
					</div>
					<div class="flex items-center gap-2">
						<span class="text-green-500">●</span>
						<span>Tailwind CSS styling applied</span>
					</div>
				</div>
			</div>
			
			<div class="bg-white rounded-xl shadow-lg p-6 mb-6">
				<h2 class="text-lg font-semibold text-gray-800 mb-3">API Test</h2>
				<Button 
					variant="solid" 
					@click="testPing"
					:loading="loading"
				>
					Test Ping API
				</Button>
				<p v-if="pingResult" class="mt-3 text-sm text-gray-600">
					Result: {{ pingResult }}
				</p>
			</div>
			
			<Button variant="outline" @click="$router.push('/')">
				← Back to Home
			</Button>
		</div>
	</div>
</template>

<script setup>
import { ref } from 'vue'
import { frappeRequest } from 'frappe-ui'

const loading = ref(false)
const pingResult = ref('')

async function testPing() {
	loading.value = true
	try {
		const result = await frappeRequest({
			url: '/api/method/ping'
		})
		pingResult.value = JSON.stringify(result)
	} catch (error) {
		pingResult.value = 'Error: ' + error.message
	} finally {
		loading.value = false
	}
}
</script>
