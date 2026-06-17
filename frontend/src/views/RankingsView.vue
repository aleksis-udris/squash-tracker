<template>
  <div class="page">
    <div class="wrap">
      <div class="section-header">
        <div>
          <h2 class="headline-small">Global rankings</h2>
          <div class="sub">PSA world rankings, updated as Sportradar publishes them.</div>
        </div>
        <SourceBadge v-if="loaded" :source="source" />
      </div>

      <SegmentedControl
        v-model="tab"
        :options="[
          { value: 'men', label: 'Men' },
          { value: 'women', label: 'Women' },
        ]"
        style="margin-bottom: 20px"
      />

      <StateBlock v-if="error" title="Rankings didn't load">{{ error }}</StateBlock>
      <StateBlock v-else-if="!loaded" title="Loading rankings…" />

      <table v-else class="rank-table">
        <thead>
          <tr>
            <th>Rank</th>
            <th>Player</th>
            <th>Country</th>
            <th>Points</th>
            <th>Trend</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="entry in currentList" :key="entry.rank + entry.name">
            <td class="rank-cell" :class="{ top: entry.rank === 1 }">{{ entry.rank }}</td>
            <td>{{ entry.name }}</td>
            <td class="country-cell">{{ entry.country || "—" }}</td>
            <td class="points-cell">{{ entry.points ?? "—" }}</td>
            <td>
              <span v-if="!entry.movement" class="move flat">–</span>
              <span v-else-if="entry.movement > 0" class="move up">▲ {{ entry.movement }}</span>
              <span v-else class="move down">▼ {{ Math.abs(entry.movement) }}</span>
            </td>
          </tr>
          <tr v-if="currentList.length === 0">
            <td colspan="5" class="empty-row">No {{ tab }}'s ranking data available.</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
import { getJSON } from "../services/api";
import SourceBadge from "../components/SourceBadge.vue";
import SegmentedControl from "../components/SegmentedControl.vue";
import StateBlock from "../components/StateBlock.vue";

const tab = ref("men");
const men = ref([]);
const women = ref([]);
const source = ref("mock");
const loaded = ref(false);
const error = ref(null);

const currentList = computed(() => (tab.value === "men" ? men.value : women.value));

onMounted(async () => {
  try {
    const data = await getJSON("/api/rankings");
    men.value = data.men || [];
    women.value = data.women || [];
    source.value = data.source;
  } catch (e) {
    error.value = e.message;
  } finally {
    loaded.value = true;
  }
});
</script>

<style scoped>
.rank-table {
  width: 100%;
  border-collapse: collapse;
  background: var(--md-surface-container-low);
  border: 1px solid var(--md-outline-variant);
  border-radius: var(--shape-lg);
  overflow: hidden;
}

.rank-table th {
  text-align: left;
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--md-on-surface-variant);
  padding: 14px 16px;
  border-bottom: 1px solid var(--md-outline-variant);
}

.rank-table td {
  padding: 13px 16px;
  border-bottom: 1px solid var(--md-outline-variant);
  font-size: 14px;
}

.rank-table tr:last-child td {
  border-bottom: none;
}

.rank-table tr:hover td {
  background: var(--md-surface-container-high);
}

.rank-cell {
  font-family: var(--font-mono);
  color: var(--md-on-surface-variant);
  width: 48px;
}

.rank-cell.top {
  color: var(--md-tertiary);
  font-weight: 700;
}

.points-cell,
.country-cell {
  font-family: var(--font-mono);
  color: var(--md-on-surface-variant);
}

.move {
  font-family: var(--font-mono);
  font-size: 12px;
}

.move.up {
  color: var(--md-primary);
}

.move.down {
  color: var(--md-error);
}

.move.flat {
  color: var(--md-on-surface-variant);
}

.empty-row {
  text-align: center;
  color: var(--md-on-surface-variant);
  padding: 28px;
}
</style>
