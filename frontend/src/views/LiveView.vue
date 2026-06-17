<template>
  <div class="page">
    <div class="wrap">
      <div class="section-header">
        <div>
          <h2 class="headline-small">Live results</h2>
          <div class="sub">Refreshes automatically every 20 seconds.</div>
        </div>
        <SourceBadge v-if="loaded" :source="source" />
      </div>

      <StateBlock v-if="error" title="Live scores didn't load">{{ error }}</StateBlock>
      <StateBlock v-else-if="!loaded" title="Checking the courts…" />
      <StateBlock v-else-if="matches.length === 0" title="No matches live right now">
        Check back during a tour stop, or browse
        <router-link to="/sweden">Swedish fixtures</router-link> or
        <router-link to="/rankings">world rankings</router-link> while you wait.
      </StateBlock>

      <div v-else class="live-grid">
        <div v-for="m in matches" :key="m.id" class="score-card">
          <div class="score-card-header">
            <h3>{{ m.competition }} · {{ m.round }}</h3>
            <span class="badge live"><span class="live-dot pulsing"></span> Live</span>
          </div>

          <div class="score-row">
            <span class="player">
              {{ m.home?.name || "TBD" }}<span class="country">{{ m.home?.country }}</span>
            </span>
            <div class="game-scores">
              <span
                v-for="g in m.game_scores"
                :key="'h' + g.game"
                class="game-score"
                :class="{ current: g.game === m.current_game }"
                >{{ g.home ?? "–" }}</span
              >
            </div>
          </div>
          <div class="score-row">
            <span class="player">
              {{ m.away?.name || "TBD" }}<span class="country">{{ m.away?.country }}</span>
            </span>
            <div class="game-scores">
              <span
                v-for="g in m.game_scores"
                :key="'a' + g.game"
                class="game-score"
                :class="{ current: g.game === m.current_game }"
                >{{ g.away ?? "–" }}</span
              >
            </div>
          </div>

          <div class="match-meta">{{ m.venue }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { getJSON } from "../services/api";
import { usePolling } from "../composables/usePolling";
import { useLiveStore } from "../stores/liveStore";
import SourceBadge from "../components/SourceBadge.vue";
import StateBlock from "../components/StateBlock.vue";

const POLL_MS = 20000;

const matches = ref([]);
const source = ref("mock");
const loaded = ref(false);
const error = ref(null);
const liveStore = useLiveStore();

async function refresh() {
  try {
    const data = await getJSON("/api/matches/live");
    matches.value = data.matches || [];
    source.value = data.source;
    liveStore.count = data.count ?? matches.value.length;
    error.value = null;
  } catch (e) {
    error.value = e.message;
  } finally {
    loaded.value = true;
  }
}

usePolling(refresh, POLL_MS);
</script>

<style scoped>
.live-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

@media (max-width: 820px) {
  .live-grid {
    grid-template-columns: 1fr;
  }
}

.score-card {
  background: var(--md-surface-container-low);
  border: 1px solid color-mix(in srgb, var(--md-primary) 24%, var(--md-outline-variant));
  border-radius: var(--shape-xl);
  padding: 20px;
  position: relative;
  overflow: hidden;
  box-shadow: var(--elev-1);
}

.score-card::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 2px;
  background: linear-gradient(90deg, var(--md-primary), transparent);
}

.score-card-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 14px;
  gap: 12px;
}

.score-card-header h3 {
  font-size: 14px;
  color: var(--md-on-surface-variant);
  text-transform: none;
  font-family: var(--font-body);
  font-weight: 600;
}

.badge.live {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  padding: 4px 9px;
  border-radius: var(--shape-full);
  border: 1px solid color-mix(in srgb, var(--md-error) 50%, transparent);
  color: var(--md-error);
  flex-shrink: 0;
}

.score-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 0;
}

.score-row .player {
  font-weight: 600;
  font-size: 16px;
}

.score-row .player .country {
  color: var(--md-on-surface-variant);
  font-family: var(--font-mono);
  font-size: 12px;
  margin-left: 6px;
}

.game-scores {
  display: flex;
  gap: 6px;
}

.game-score {
  font-family: var(--font-mono);
  font-size: 15px;
  width: 26px;
  text-align: center;
  color: var(--md-on-surface-variant);
}

.game-score.current {
  color: var(--md-primary);
  font-weight: 700;
}

.match-meta {
  font-size: 13px;
  color: var(--md-on-surface-variant);
  margin-top: 10px;
}
</style>
