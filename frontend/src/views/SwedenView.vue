<template>
  <div class="page">
    <div class="wrap">
      <div class="section-header">
        <div>
          <h2 class="headline-small">Matches in Sweden</h2>
          <div class="sub">Fixtures at Swedish competitions, grouped by day.</div>
        </div>
        <SourceBadge v-if="loaded" :source="source" />
      </div>

      <StateBlock v-if="error" title="Fixtures didn't load">{{ error }}</StateBlock>
      <StateBlock v-else-if="!loaded" title="Loading fixtures…" />
      <StateBlock v-else-if="groups.length === 0" title="No Swedish fixtures on the board">
        Nothing scheduled in the current window. Check
        <router-link to="/live">live results</router-link> or
        <router-link to="/rankings">world rankings</router-link> instead.
      </StateBlock>

      <div v-else>
        <div v-for="group in groups" :key="group.label" class="match-group">
          <h3 class="day-label">{{ group.label }}</h3>
          <div v-for="m in group.matches" :key="m.id" class="match-row">
            <div class="match-time">{{ formatTime(m.scheduled) }}</div>
            <div class="match-main">
              <div class="match-players">
                {{ m.home?.name || "TBD" }}
                <span v-if="m.home?.country" class="flag-chip">{{ m.home.country }}</span>
                <span class="vs"> vs </span>
                {{ m.away?.name || "TBD" }}
                <span v-if="m.away?.country" class="flag-chip">{{ m.away.country }}</span>
              </div>
              <div class="match-meta">{{ m.competition }} · {{ m.round }} · {{ m.venue }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
import { getJSON } from "../services/api";
import { useDateFormat } from "../composables/useDateFormat";
import SourceBadge from "../components/SourceBadge.vue";
import StateBlock from "../components/StateBlock.vue";

const { formatTime, dayKey } = useDateFormat();

const matches = ref([]);
const source = ref("mock");
const loaded = ref(false);
const error = ref(null);

const groups = computed(() => {
  const byDay = new Map();
  for (const m of matches.value) {
    const label = dayKey(m.scheduled);
    if (!byDay.has(label)) byDay.set(label, []);
    byDay.get(label).push(m);
  }
  return Array.from(byDay.entries()).map(([label, dayMatches]) => ({ label, matches: dayMatches }));
});

onMounted(async () => {
  try {
    const data = await getJSON("/api/matches/sweden");
    matches.value = data.matches || [];
    source.value = data.source;
  } catch (e) {
    error.value = e.message;
  } finally {
    loaded.value = true;
  }
});
</script>

<style scoped>
.match-group {
  margin-bottom: 28px;
}

.day-label {
  font-family: var(--font-mono);
  text-transform: none;
  font-size: 13px;
  letter-spacing: 0.04em;
  color: var(--md-on-surface-variant);
  margin-bottom: 10px;
}

.match-row {
  display: flex;
  align-items: center;
  gap: 16px;
  background: var(--md-surface-container-low);
  border: 1px solid var(--md-outline-variant);
  border-radius: var(--shape-lg);
  padding: 14px 18px;
  margin-bottom: 8px;
  transition: background var(--motion-short) var(--motion-standard);
}

.match-row:hover {
  background: var(--md-surface-container-high);
}

.match-time {
  font-family: var(--font-mono);
  color: var(--md-primary);
  font-size: 14px;
  width: 76px;
  flex-shrink: 0;
  white-space: nowrap;
}

.match-main {
  flex: 1;
  min-width: 0;
}

.match-players {
  font-size: 15px;
  font-weight: 600;
}

.vs {
  color: var(--md-on-surface-variant);
  font-weight: 400;
}

.match-meta {
  font-size: 13px;
  color: var(--md-on-surface-variant);
  margin-top: 3px;
}

.flag-chip {
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--md-on-surface-variant);
  border: 1px solid var(--md-outline-variant);
  border-radius: var(--shape-xs);
  padding: 1px 5px;
  margin-left: 6px;
}
</style>
