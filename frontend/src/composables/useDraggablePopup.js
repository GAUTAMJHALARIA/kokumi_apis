import { ref } from 'vue'

export const useDraggablePopup = () => {
    const popupRef = ref(null)
    const isDragging = ref(false)
    const dragOffset = ref({ x: 0, y: 0 })

    const onDrag = (event) => {
        if (!isDragging.value || !popupRef.value) return
        popupRef.value.style.position = 'fixed'
        popupRef.value.style.top = `${event.clientY - dragOffset.value.y}px`
        popupRef.value.style.left = `${event.clientX - dragOffset.value.x}px`
        popupRef.value.style.margin = '0'
        popupRef.value.style.cursor = 'grabbing'
    }

    const stopDrag = () => {
        isDragging.value = false
        window.removeEventListener('mousemove', onDrag)
        window.removeEventListener('mouseup', stopDrag)
        if (popupRef.value) {
            popupRef.value.style.cursor = 'auto'
        }
    }

    const startDrag = (event) => {
        if (!popupRef.value) return
        // Only drag with left click
        if (event.button !== 0) return

        isDragging.value = true
        const rect = popupRef.value.getBoundingClientRect()

        // Lock to current visual position and remove transform/centering conflicts
        popupRef.value.style.position = 'fixed'
        popupRef.value.style.top = `${rect.top}px`
        popupRef.value.style.left = `${rect.left}px`
        popupRef.value.style.transform = 'none'
        popupRef.value.style.margin = '0'

        dragOffset.value = {
            x: event.clientX - rect.left,
            y: event.clientY - rect.top,
        }

        window.addEventListener('mousemove', onDrag)
        window.addEventListener('mouseup', stopDrag)
    }

    return {
        popupRef,
        isDragging,
        dragOffset,
        onDrag,
        stopDrag,
        startDrag,
    }
}
