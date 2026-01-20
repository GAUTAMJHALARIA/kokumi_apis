import { ref, computed, onMounted } from 'vue'
import { useDraggablePopup } from '@/composables/useDraggablePopup'
import { frappeRequest } from 'frappe-ui'

export const useProductionPlanning = () => {
    /* ---------------- STATE ---------------- */
    const searchText = ref('')
    const filterMode = ref('all')
    const showAI = ref(false)
    const showPlanningPopup = ref(false)
    const isListView = ref(false)
    const listDate = ref(null)
    const draggedPlan = ref(null)
    const today = new Date().toISOString().split('T')[0]
    const porMtd = ref('M')
    const freshStatus = ref('Fresh')

    // Add Item Popup State
    const showAddItemPopup = ref(false)
    const selectedItem = ref(null)

    // Quick Add Popup State (from calendar icon)
    const showQuickAddPopup = ref(false)
    const selectedDayForAdd = ref(null)
    const quickAddSearchText = ref('')
    const selectedQuickAddItem = ref(null)
    // Track selected days per item: { itemCode: [dateStr1, dateStr2, ...] }
    const itemDaySelections = ref({})
    // Track export status per item/day: { itemCode: [dateStr1, dateStr2, ...] }
    const itemExportSelections = ref({})

    // Plan Detail Popup State (detailed edit view)
    const showPlanDetailPopup = ref(false)
    const selectedPlanForDetail = ref(null)

    // Mock Data for Popup Grid
    const forecastData = ref({
        BWB6521: { '2025-12-17': 450, '2025-12-18': 420 },
    })
    const salesOrderData = ref({
        BWB6521: { '2025-12-17': 380, '2025-12-18': 400 },
    })
    const freshBCData = ref({
        BWB6521: { '2025-12-17': 0, '2025-12-18': 0 },
    })

    // Flatpickr state
    const planDate = ref('')
    const isFocusedDate = ref(false)

    // Add Item Form State
    const qtyPlannedUnit = ref('')
    const qtyPlannedBox = ref('0.0')
    const qtyPlannedMix = ref('0')
    const qtyPlannedBlock = ref('')
    const mixerSize = ref('171.2')
    const printedComments = ref('')
    const plannedBy = ref('')

    const flatpickrConfig = {
        dateFormat: 'Y-m-d',
        allowInput: true,
        clickOpens: true,
    }

    // Filter Selections (Lifted State from Header)
    const selectedItemGroup = ref('')
    const selectedUOM = ref('')

    // Mock Data for Planning Items - replaced by API fetch
    const planningItems = ref([])

    // Item Groups and UOMs for dropdowns
    const itemGroups = ref([])
    const uoms = ref([])

    // Fetch Logic - Using Frappe Request
    const fetchPlanningItems = async () => {
        try {
            const filters = {}
            if (selectedItemGroup.value) filters.item_group = selectedItemGroup.value
            if (selectedUOM.value) filters.uom = selectedUOM.value

            const res = await frappeRequest({
                url: '/api/method/kokumi_apis.api.manufacturing.bom.get_bom_creators',
                params: { filters: JSON.stringify(filters) },
            })

            if (res?.data) {
                planningItems.value = res.data.map((item) => ({
                    code: item.name,
                    desc: item.item_name,
                    print: 'N', // Default
                    onHand: item.stock_qty || '0',
                    committed: '0', // Not in API response yet
                    onOrder: '0', // Not in API response yet
                    item_code: item.item_code,
                }))
            }
        } catch (e) {
            console.error('Error fetching planning items', e)
        }
    }

    // Fetch Item Groups dropdown
    const fetchItemGroups = async () => {
        try {
            const res = await frappeRequest({
                url: '/api/method/kokumi_apis.api.setup.item_group.item_group_dropdown',
                params: { start: 0, page_length: 99999 },
            })
            if (res?.data) {
                itemGroups.value = res.data
            }
        } catch (e) {
            console.error('Error fetching item groups', e)
        }
    }

    // Fetch UOMs dropdown
    const fetchUOMs = async () => {
        try {
            const res = await frappeRequest({
                url: '/api/method/kokumi_apis.api.setup.uom.uom_dropdown',
                params: { start: 0, page_length: 99999 },
            })
            if (res?.data) {
                uoms.value = res.data
            }
        } catch (e) {
            console.error('Error fetching UOMs', e)
        }
    }

    // Initial fetch
    onMounted(() => {
        fetchPlanningItems()
        fetchItemGroups()
        fetchUOMs()
    })

    const plans = ref([])

    /* ---------------- DRAGGABLE POPUPS ---------------- */
    const {
        popupRef: planningPopupRef,
        startDrag: startPlanningDrag,
        onDrag: onPlanningDrag,
        stopDrag: stopPlanningDrag,
    } = useDraggablePopup()

    const {
        popupRef: addItemPopupRef,
        startDrag: startAddItemDrag,
        onDrag: onAddItemDrag,
        stopDrag: stopAddItemDrag,
    } = useDraggablePopup()

    const {
        popupRef: quickAddPopupRef,
        startDrag: startQuickAddDrag,
        onDrag: onQuickAddDrag,
        stopDrag: stopQuickAddDrag,
    } = useDraggablePopup()

    const {
        popupRef: planDetailPopupRef,
        startDrag: startPlanDetailDrag,
        onDrag: onPlanDetailDrag,
        stopDrag: stopPlanDetailDrag,
    } = useDraggablePopup()

    /* ---------------- COMPUTED ---------------- */
    const filteredPlans = computed(() => {
        return plans.value.filter((p) => {
            if (filterMode.value === 'open' && p.sapexport === 3) return false
            if (filterMode.value === 'completed' && p.sapexport !== 3) return false
            if (filterMode.value === 'highVariance') {
                if (!isAnomaly(p)) return false
            }
            if (searchText.value) {
                const q = searchText.value.toLowerCase()
                return p.description.toLowerCase().includes(q) || p.itemid.toLowerCase().includes(q)
            }
            return true
        })
    })

    const weekDays = computed(() => {
        const current = new Date()
        const day = current.getDay() || 7
        const start = new Date(current)
        start.setDate(current.getDate() - day + 1)
        const days = []
        const d = new Date(start)
        for (let i = 0; i < 7; i++) {
            const dStr = d.toISOString().split('T')[0]
            days.push({
                dateStr: dStr,
                weekday: d.toLocaleDateString('en-US', { weekday: 'long' }),
                dayNum: d.getDate() + ' ' + d.toLocaleDateString('en-US', { month: 'short' }),
            })
            d.setDate(d.getDate() + 1)
        }
        return days
    })

    const currentListPlans = computed(() => {
        if (!listDate.value) return []
        return filteredPlans.value.filter((p) => p.plandate === listDate.value)
    })

    const listDateDisplay = computed(() => {
        if (!listDate.value) return ''
        const d = new Date(listDate.value)
        return d.toLocaleDateString('en-GB', {
            weekday: 'long',
            day: 'numeric',
            month: 'long',
            year: 'numeric',
        })
    })

    const filteredQuickAddItems = computed(() => {
        if (!quickAddSearchText.value) return planningItems.value
        const query = quickAddSearchText.value.toLowerCase()
        return planningItems.value.filter(
            (item) => item.code.toLowerCase().includes(query) || item.desc.toLowerCase().includes(query),
        )
    })

    /* ---------------- METHODS ---------------- */
    const openAddItemPopup = (item) => {
        selectedItem.value = item
        showAddItemPopup.value = true
        if (selectedDayForAdd.value) {
            planDate.value = selectedDayForAdd.value.dateStr
        }
    }

    const closeAddItemPopup = () => {
        showAddItemPopup.value = false
        selectedItem.value = null
        // Reset form
        planDate.value = ''
        qtyPlannedUnit.value = ''
        qtyPlannedBox.value = '0.0'
        qtyPlannedMix.value = '0'
        qtyPlannedBlock.value = ''
        mixerSize.value = '171.2'
        printedComments.value = ''
        plannedBy.value = ''
    }

    const openPlanDetailPopup = (plan) => {
        selectedPlanForDetail.value = { ...plan }
        showPlanDetailPopup.value = true
    }

    const closePlanDetailPopup = () => {
        showPlanDetailPopup.value = false
        selectedPlanForDetail.value = null
    }

    const openQuickAddPopup = () => {
        showQuickAddPopup.value = true
    }

    const closeQuickAddPopup = () => {
        showQuickAddPopup.value = false
        selectedDayForAdd.value = null
        quickAddSearchText.value = ''
        selectedQuickAddItem.value = null
        itemDaySelections.value = {}
    }

    const isItemDaySelected = (itemCode, dateStr) => {
        return itemDaySelections.value[itemCode]?.includes(dateStr) || false
    }

    const toggleItemDay = (item, dateStr) => {
        const itemCode = item.code
        if (!itemDaySelections.value[itemCode]) {
            itemDaySelections.value[itemCode] = []
        }
        const index = itemDaySelections.value[itemCode].indexOf(dateStr)
        if (index > -1) {
            itemDaySelections.value[itemCode].splice(index, 1)
            const planIndex = plans.value.findIndex(
                (p) => p.itemid === itemCode && p.plandate === dateStr,
            )
            if (planIndex > -1) {
                plans.value.splice(planIndex, 1)
            }
        } else {
            itemDaySelections.value[itemCode].push(dateStr)
            const exists = plans.value.some((p) => p.itemid === itemCode && p.plandate === dateStr)
            if (!exists) {
                plans.value.push({
                    idligne: Date.now() + Math.random(),
                    itemid: item.code,
                    item_code: item.item_code || '',
                    description: item.desc,
                    plandate: dateStr,
                    estimate: 0,
                    actual: 0,
                    sapexport: 0,
                    percentchange: 0,
                })
            }
        }
    }

    const isItemExportSelected = (itemCode, dateStr) => {
        return itemExportSelections.value[itemCode]?.includes(dateStr) || false
    }

    const toggleItemExport = (itemCode, dateStr) => {
        if (!itemExportSelections.value[itemCode]) {
            itemExportSelections.value[itemCode] = []
        }
        const index = itemExportSelections.value[itemCode].indexOf(dateStr)
        if (index > -1) {
            itemExportSelections.value[itemCode].splice(index, 1)
        } else {
            itemExportSelections.value[itemCode].push(dateStr)
        }
    }

    const hasSelectedDays = (itemCode) => {
        return (itemDaySelections.value[itemCode]?.length || 0) > 0
    }

    const getForecastValue = (itemCode, dateStr) => forecastData.value[itemCode]?.[dateStr] || ''
    const getSOValue = (itemCode, dateStr) => salesOrderData.value[itemCode]?.[dateStr] || ''
    const getFreshBCValue = (itemCode, dateStr) => freshBCData.value[itemCode]?.[dateStr] || ''
    const getExistingPlanValue = (itemCode, dateStr) => {
        const plan = plans.value.find((p) => p.itemid === itemCode && p.plandate === dateStr)
        return plan ? plan.estimate : ''
    }

    const addItemPlan = (item) => {
        const selectedDays = itemDaySelections.value[item.code] || []
        if (selectedDays.length === 0) return
        selectedDays.forEach((dateStr) => {
            plans.value.push({
                idligne: Date.now() + Math.random(),
                itemid: item.code,
                item_code: item.item_code || '',
                description: item.desc,
                plandate: dateStr,
                estimate: 0,
                actual: 0,
                sapexport: 0,
                percentchange: 0,
            })
        })
        alert(`Added "${item.desc}" to ${selectedDays.length} day(s)`)
        itemDaySelections.value[item.code] = []
    }

    const addItemToPlan = () => {
        if (!planDate.value) {
            alert('Please select a plan date')
            return
        }
        if (
            !qtyPlannedUnit.value &&
            !qtyPlannedBox.value &&
            !qtyPlannedMix.value &&
            !qtyPlannedBlock.value
        ) {
            alert('Please enter at least one quantity')
            return
        }
        plans.value.push({
            idligne: Date.now(),
            itemid: selectedItem.value?.code || '',
            description: selectedItem.value?.desc || '',
            item_code: selectedItem.value?.item_code || '',
            plandate: planDate.value,
            estimate: parseFloat(qtyPlannedUnit.value) || 0,
            actual: 0,
            sapexport: 0,
            percentchange: 0,
            plannedBy: plannedBy.value,
            mixerSize: mixerSize.value,
            printedComments: printedComments.value,
            qtyBox: qtyPlannedBox.value,
            qtyMix: qtyPlannedMix.value,
            qtyBlock: qtyPlannedBlock.value,
        })
        planDate.value = ''
        qtyPlannedUnit.value = ''
        qtyPlannedBox.value = '0.0'
        qtyPlannedMix.value = '0'
        qtyPlannedBlock.value = ''
        mixerSize.value = '171.2'
        printedComments.value = ''
        plannedBy.value = ''
        closeAddItemPopup()
    }

    const togglePorMtd = () => {
        if (porMtd.value === 'M') {
            porMtd.value = 'B'
            freshStatus.value = 'Buy'
        } else {
            porMtd.value = 'M'
            freshStatus.value = 'Fresh'
        }
    }

    const toggleFreshStatus = () => {
        if (porMtd.value === 'B') return
        freshStatus.value = freshStatus.value === 'Fresh' ? 'Stored' : 'Fresh'
    }

    const getDayPlans = (dateStr) => filteredPlans.value.filter((p) => p.plandate === dateStr)
    const getDayOpenOrders = (dateStr) =>
        filteredPlans.value.filter((p) => p.plandate === dateStr && p.sapexport !== 3).length

    const calculateProgress = (plan) => {
        if (!plan.estimate) return 0
        return Math.min((plan.actual / plan.estimate) * 100, 100)
    }

    const isAnomaly = (plan) => {
        const percentChange = plan.percentchange || 0
        const actualNum = parseFloat(plan.actual) || 0
        const estimateNum = parseFloat(plan.estimate) || 0
        return percentChange > 50 || (actualNum > estimateNum * 1.5 && estimateNum > 0)
    }

    const toggleAI = () => (showAI.value = !showAI.value)
    const togglePlanningPopup = () => (showPlanningPopup.value = !showPlanningPopup.value)

    const runAIAnalysis = () => {
        const analysisData = {
            totalOrders: plans.value.length,
            openOrders: plans.value.filter((p) => p.sapexport !== 3).length,
            itemsByDay: groupItemsByDay(plans.value),
        }
        alert('Gemma 3 Analysis Triggered with ' + analysisData.totalOrders + ' orders')
    }

    const groupItemsByDay = (data) => {
        const grouped = {}
        data.forEach((plan) => {
            if (!grouped[plan.plandate]) grouped[plan.plandate] = []
            grouped[plan.plandate].push({
                itemid: plan.itemid,
                actual: plan.actual,
                estimate: plan.estimate,
            })
        })
        return grouped
    }

    const switchToListView = (day) => {
        listDate.value = day.dateStr
        isListView.value = true
    }

    const navigateList = (dir) => {
        const d = new Date(listDate.value)
        d.setDate(d.getDate() + dir)
        listDate.value = d.toISOString().split('T')[0]
    }

    const exportData = () => {
        alert('Export Triggered')
    }

    const triggerTitle = (plan) => {
        console.log('Title triggered for:', plan.itemid, plan.description)
    }

    const onDragStart = (event, plan) => {
        if (plan.sapexport === 3) {
            event.preventDefault()
            return
        }
        draggedPlan.value = plan
        event.dataTransfer.effectAllowed = 'move'
        event.dataTransfer.dropEffect = 'move'
    }

    const onDrop = (event, day) => {
        if (!draggedPlan.value) return
        if (draggedPlan.value.plandate === day.dateStr) return
        const newDate = day.dateStr
        if (confirm(`Move "${draggedPlan.value.description}" to ${day.weekday} (${newDate})?`)) {
            draggedPlan.value.plandate = newDate
        }
        draggedPlan.value = null
    }

    return {
        searchText,
        filterMode,
        showAI,
        showPlanningPopup,
        isListView,
        listDate,
        draggedPlan,
        today,
        porMtd,
        freshStatus,
        showAddItemPopup,
        selectedItem,
        showQuickAddPopup,
        selectedDayForAdd,
        quickAddSearchText,
        selectedQuickAddItem,
        itemDaySelections,
        itemExportSelections,
        showPlanDetailPopup,
        selectedPlanForDetail,
        forecastData,
        salesOrderData,
        freshBCData,
        planDate,
        isFocusedDate,
        qtyPlannedUnit,
        qtyPlannedBox,
        qtyPlannedMix,
        qtyPlannedBlock,
        mixerSize,
        printedComments,
        plannedBy,
        flatpickrConfig,
        planningItems,
        plans,
        planningPopupRef,
        startPlanningDrag,
        onPlanningDrag,
        stopPlanningDrag,
        addItemPopupRef,
        startAddItemDrag,
        onAddItemDrag,
        stopAddItemDrag,
        quickAddPopupRef,
        startQuickAddDrag,
        onQuickAddDrag,
        stopQuickAddDrag,
        planDetailPopupRef,
        startPlanDetailDrag,
        onPlanDetailDrag,
        stopPlanDetailDrag,
        filteredPlans,
        weekDays,
        currentListPlans,
        listDateDisplay,
        filteredQuickAddItems,
        openAddItemPopup,
        closeAddItemPopup,
        openPlanDetailPopup,
        closePlanDetailPopup,
        openQuickAddPopup,
        closeQuickAddPopup,
        isItemDaySelected,
        toggleItemDay,
        isItemExportSelected,
        toggleItemExport,
        hasSelectedDays,
        getForecastValue,
        getSOValue,
        getFreshBCValue,
        getExistingPlanValue,
        addItemPlan,
        addItemToPlan,
        togglePorMtd,
        toggleFreshStatus,
        getDayPlans,
        getDayOpenOrders,
        calculateProgress,
        isAnomaly,
        toggleAI,
        togglePlanningPopup,
        runAIAnalysis,
        switchToListView,
        navigateList,
        exportData,
        triggerTitle,
        onDragStart,
        onDrop,
        selectedItemGroup,
        selectedUOM,
        fetchPlanningItems,
        itemGroups,
        uoms,
    }
}
