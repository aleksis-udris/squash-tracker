<template>
  <div class="page">
    <div class="wrap">
      <section class="hero">
        <div class="hero-eyebrow">
          <span class="live-dot" :class="{ pulsing: liveStore.count > 0 }"></span>
          {{
            liveStore.count > 0
              ? liveStore.count + " match" + (liveStore.count > 1 ? "es" : "") + " live right now"
              : "No matches live right now"
          }}
        </div>
        <h1 class="headline-large">Squash, tracked from <em>the T.</em></h1>
        <p class="lede">
          World rankings, Swedish tour fixtures, and live scores from the PSA
          circuit, pulled straight from the Sportradar Squash feed.
        </p>

        <div class="ticker">
          <div class="ticker-item">
            <div class="label-small">World No. 1</div>
            <div class="ticker-value">
              <template v-if="topPlayer">
                {{ topPlayer.name }}
                <small>{{ topPlayer.country }} · {{ topPlayer.points }} pts</small>
              </template>
              <template v-else>Loading…</template>
            </div>
          </div>
          <div class="ticker-item">
            <div class="label-small">Next in Sweden</div>
            <div class="ticker-value">
              <template v-if="nextSwedenMatch">
                {{ nextSwedenMatch.home?.name }} v {{ nextSwedenMatch.away?.name }}
                <small>{{ formatDateTime(nextSwedenMatch.scheduled) }} · {{ nextSwedenMatch.competition }}</small>
              </template>
              <template v-else-if="swedenLoaded">No fixtures scheduled</template>
              <template v-else>Loading…</template>
            </div>
          </div>
          <div class="ticker-item">
            <div class="label-small">Live now</div>
            <div class="ticker-value">
              {{ liveStore.count }} <small>match{{ liveStore.count === 1 ? "" : "es" }} in progress</small>
            </div>
          </div>
        </div>
      </section>

      <section class="feature-grid">
        <router-link to="/rankings" class="feature-card">
          <h3>Global rankings</h3>
          <p>Men's and women's PSA world rankings, points, and movement.</p>
        </router-link>
        <router-link to="/sweden" class="feature-card">
          <h3>Matches in Sweden</h3>
          <p>Upcoming fixtures at Swedish tour stops, by date and venue.</p>
        </router-link>
        <router-link to="/live" class="feature-card">
          <h3>Live results</h3>
          <p>Game-by-game scores for matches currently on court.</p>
        </router-link>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { getJSON } from "../services/api";
import { useDateFormat } from "../composables/useDateFormat";
import { useLiveStore } from "../stores/liveStore";

const { formatDateTime } = useDateFormat();
const liveStore = useLiveStore();

const topPlayer = ref(null);
const nextSwedenMatch = ref(null);
const swedenLoaded = ref(false);

onMounted(() => {
  getJSON("/api/rankings")
    .then((data) => {
      topPlayer.value = data.men?.[0] ?? data.women?.[0] ?? null;
    })
    .catch(() => {});

  getJSON("/api/matches/sweden")
    .then((data) => {
      nextSwedenMatch.value = data.matches?.[0] ?? null;
      swedenLoaded.value = true;
    })
    .catch(() => {
      swedenLoaded.value = true;
    });

  liveStore.refreshCount();
});
</script>

<style scoped>
.hero {
  padding: 56px 0 32px;
  position: relative;
}

.hero-eyebrow {
  font-family: var(--font-mono);
  color: var(--md-primary);
  font-size: 13px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  margin-bottom: 16px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.hero h1 {
  max-width: 16ch;
}

.hero h1 em {
  font-style: normal;
  color: var(--md-primary);
}

.lede {
  font-size: 17px;
  color: var(--md-on-surface-variant);
  max-width: 46ch;
  margin-top: 18px;
}

/* ---------- Ticker strip (signature element) ---------- */
.ticker {
  margin-top: 40px;
  border: 1px solid var(--md-outline-variant);
  border-radius: var(--shape-xl);
  background: var(--md-surface-container);
  box-shadow: var(--elev-1);
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  overflow: hidden;
}

.ticker-item {
  padding: 20px 22px;
  border-right: 1px solid var(--md-outline-variant);
}

.ticker-item:last-child {
  border-right: none;
}

.ticker-value {
  font-family: var(--font-display);
  font-size: 20px;
  letter-spacing: 0.01em;
  margin-top: 6px;
}

.ticker-value small {
  display: block;
  font-family: var(--font-body);
  font-size: 13px;
  text-transform: none;
  color: var(--md-on-surface-variant);
  letter-spacing: normal;
  margin-top: 2px;
}

@media (max-width: 720px) {
  .ticker {
    grid-template-columns: 1fr;
  }
  .ticker-item {
    border-right: none;
    border-bottom: 1px solid var(--md-outline-variant);
  }
  .ticker-item:last-child {
    border-bottom: none;
  }
}

/* ---------- Feature cards ---------- */
.feature-grid {
  margin-top: 56px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}

@media (max-width: 820px) {
  .feature-grid {
    grid-template-columns: 1fr;
  }
}

.feature-card {
  background: var(--md-surface-container-low);
  border: 1px solid var(--md-outline-variant);
  border-radius: var(--shape-xl);
  padding: 24px;
  display: block;
  transition: border-color var(--motion-short) var(--motion-standard),
    transform var(--motion-short) var(--motion-standard),
    box-shadow var(--motion-short) var(--motion-standard);
}

.feature-card:hover {
  border-color: var(--md-primary);
  transform: translateY(-2px);
  box-shadow: var(--elev-2);
}

.feature-card h3 {
  font-size: 16px;
  color: var(--md-primary);
  margin-bottom: 8px;
}

.feature-card p {
  color: var(--md-on-surface-variant);
  font-size: 14px;
  margin: 0;
}

@media (prefers-reduced-motion: reduce) {
  .feature-card {
    transition: none;
  }
}
</style>
