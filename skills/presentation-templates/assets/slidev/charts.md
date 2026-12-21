---
theme: default
title: "기술 발표용 차트 예시"
aspectRatio: 16/9
canvasWidth: 960
colorSchema: light
htmlAttrs:
  lang: ko
fonts:
  provider: none
  sans: Pretendard
defaults:
  layout: default
  class: pt-page
---

<header class="pt-header">
  <h1>6월 p95 응답 시간은 1월보다 125ms 짧았다</h1>
  <p class="pt-lead">1–6월에 같은 문서 질의와 동시 요청 수로 월별 부하 테스트를 진행했습니다.</p>
</header>

<figure class="pt-content">
  <svg viewBox="0 0 848 264" width="100%" role="img" aria-labelledby="latency-title latency-data">
    <title id="latency-title">월별 p95 응답 시간</title>
    <desc id="latency-data">1월 390ms, 2월 350ms, 3월 410ms, 4월 320ms, 5월 300ms, 6월 265ms. 세로축 범위는 200에서 450ms입니다.</desc>
    <text x="44" y="22" fill="var(--pt-heading)" style="font-size: 18px; font-weight: 700">p95 응답 시간 (ms)</text>
    <path d="M76 40H824 M76 76H824 M76 112H824 M76 148H824 M76 184H824" fill="none" stroke="var(--pt-border)" />
    <path d="M76 40V220H824" fill="none" stroke="var(--pt-muted)" />
    <g fill="var(--pt-muted)" text-anchor="end" style="font-size: 16px">
      <text x="64" y="45">450</text>
      <text x="64" y="81">400</text>
      <text x="64" y="117">350</text>
      <text x="64" y="153">300</text>
      <text x="64" y="189">250</text>
      <text x="64" y="225">200</text>
    </g>
    <polyline points="112,83.2 246,112 380,68.8 514,133.6 648,148 782,173.2" fill="none" stroke="var(--pt-series)" stroke-width="3" stroke-linejoin="round" />
    <g fill="var(--pt-series)">
      <circle cx="112" cy="83.2" r="4" />
      <circle cx="246" cy="112" r="4" />
      <circle cx="380" cy="68.8" r="4" />
      <circle cx="514" cy="133.6" r="4" />
      <circle cx="648" cy="148" r="4" />
      <circle cx="782" cy="173.2" r="4" />
    </g>
    <g fill="var(--pt-text)" text-anchor="middle" style="font-size: 18px; font-weight: 700">
      <text x="112" y="70">390</text>
      <text x="246" y="99">350</text>
      <text x="380" y="56">410</text>
      <text x="514" y="121">320</text>
      <text x="648" y="135">300</text>
      <text x="782" y="160" fill="var(--pt-series)">265</text>
    </g>
    <g fill="var(--pt-muted)" text-anchor="middle" style="font-size: 16px">
      <text x="112" y="244">1월</text>
      <text x="246" y="244">2월</text>
      <text x="380" y="244">3월</text>
      <text x="514" y="244">4월</text>
      <text x="648" y="244">5월</text>
      <text x="782" y="244">6월</text>
    </g>
  </svg>
</figure>

<footer class="pt-source">출처 · 가상 부하 테스트, 월별 1,000건. 세로축은 200–450ms 범위를 표시합니다.</footer>

---

<header class="pt-header">
  <h1>정답률 차이는 예외 질의에서 16%p로 가장 컸다</h1>
  <p class="pt-lead">기존 검색과 범위를 보완한 검색에 유형별로 같은 질문 100개를 넣었습니다.</p>
</header>

<figure class="pt-content">
  <svg viewBox="0 0 848 264" width="100%" role="img" aria-labelledby="comparison-title comparison-data">
    <title id="comparison-title">질문 유형별 두 검색 방식의 정답률 비교</title>
    <desc id="comparison-data">단일 문서 질의의 정답률은 기존 84%, 보완 90%입니다. 복수 문서 질의는 기존 72%, 보완 85%입니다. 예외 질의는 기존 63%, 보완 79%입니다. 모든 막대는 0에서 100%까지 같은 축을 씁니다.</desc>
    <text x="152" y="23" fill="var(--pt-heading)" style="font-size: 18px; font-weight: 700">정답률 (%)</text>
    <rect x="564" y="10" width="13" height="13" fill="var(--pt-muted)" />
    <text x="585" y="23" fill="var(--pt-text)" style="font-size: 16px">기존 검색</text>
    <rect x="680" y="10" width="13" height="13" fill="var(--pt-series)" />
    <text x="701" y="23" fill="var(--pt-text)" style="font-size: 16px">범위 보완 검색</text>
    <path d="M312 40V224 M472 40V224 M632 40V224 M792 40V224" fill="none" stroke="var(--pt-border)" />
    <path d="M152 40V224H792" fill="none" stroke="var(--pt-muted)" />
    <g fill="var(--pt-text)" style="font-size: 18px; font-weight: 700">
      <text x="0" y="81">단일 문서 질의</text>
      <text x="0" y="141">복수 문서 질의</text>
      <text x="0" y="201">예외 질의</text>
    </g>
    <g fill="var(--pt-muted)">
      <rect x="152" y="55" width="537.6" height="16" />
      <rect x="152" y="115" width="460.8" height="16" />
      <rect x="152" y="175" width="403.2" height="16" />
    </g>
    <g fill="var(--pt-series)">
      <rect x="152" y="78" width="576" height="16" />
      <rect x="152" y="138" width="544" height="16" />
      <rect x="152" y="198" width="505.6" height="16" />
    </g>
    <g fill="var(--pt-text)" style="font-size: 16px; font-weight: 700">
      <text x="698" y="69">84%</text>
      <text x="621" y="129">72%</text>
      <text x="564" y="189">63%</text>
    </g>
    <g fill="var(--pt-series)" style="font-size: 16px; font-weight: 700">
      <text x="736" y="92">90%</text>
      <text x="704" y="152">85%</text>
      <text x="666" y="212">79%</text>
    </g>
    <g fill="var(--pt-muted)" text-anchor="middle" style="font-size: 16px">
      <text x="152" y="246">0</text>
      <text x="312" y="246">25</text>
      <text x="472" y="246">50</text>
      <text x="632" y="246">75</text>
      <text x="792" y="246">100</text>
    </g>
  </svg>
</figure>

<footer class="pt-source">출처 · 가상 검색 평가, 질문 유형별 100개에 같은 정답 판정 기준 적용</footer>

---

<header class="pt-header">
  <h1>근거가 충분한 정답의 비중이 12%p 높아졌다</h1>
  <p class="pt-lead">같은 가상 질의 100개에 대한 각 검색 방식의 응답을 세 범주로 나눴습니다.</p>
</header>

<figure class="pt-content">
  <svg viewBox="0 0 848 264" width="100%" role="img" aria-labelledby="composition-title composition-data">
    <title id="composition-title">검색 방식별 100% 응답 구성</title>
    <desc id="composition-data">기존 검색은 근거 충분한 정답 66%, 근거 부족한 정답 22%, 오답 12%입니다. 범위 보완 검색은 같은 순서로 78%, 15%, 7%입니다. 한 응답은 한 범주에만 속합니다.</desc>
    <rect x="152" y="10" width="14" height="14" fill="var(--pt-series)" />
    <text x="176" y="23" fill="var(--pt-text)" style="font-size: 16px">근거 충분한 정답</text>
    <rect x="378" y="10" width="14" height="14" fill="var(--pt-muted)" />
    <text x="402" y="23" fill="var(--pt-text)" style="font-size: 16px">근거 부족한 정답</text>
    <rect x="604" y="10" width="14" height="14" fill="var(--pt-border)" />
    <text x="628" y="23" fill="var(--pt-text)" style="font-size: 16px">오답</text>
    <path d="M472 50V224 M792 50V224" fill="none" stroke="var(--pt-border)" />
    <path d="M152 50V224H792" fill="none" stroke="var(--pt-muted)" />
    <g fill="var(--pt-text)" style="font-size: 18px; font-weight: 700">
      <text x="0" y="100">기존 검색</text>
      <text x="0" y="187">범위 보완 검색</text>
    </g>
    <rect x="152" y="72" width="422.4" height="44" fill="var(--pt-series)" />
    <rect x="574.4" y="72" width="140.8" height="44" fill="var(--pt-muted)" />
    <rect x="715.2" y="72" width="76.8" height="44" fill="var(--pt-border)" />
    <rect x="152" y="159" width="499.2" height="44" fill="var(--pt-series)" />
    <rect x="651.2" y="159" width="96" height="44" fill="var(--pt-muted)" />
    <rect x="747.2" y="159" width="44.8" height="44" fill="var(--pt-border)" />
    <g fill="var(--pt-background)" text-anchor="middle" style="font-size: 18px; font-weight: 700">
      <text x="363.2" y="100">66%</text>
      <text x="644.8" y="100">22%</text>
      <text x="401.6" y="187">78%</text>
      <text x="699.2" y="187">15%</text>
    </g>
    <g fill="var(--pt-text)" text-anchor="middle" style="font-size: 18px; font-weight: 700">
      <text x="753.6" y="100">12%</text>
      <text x="769.6" y="187">7%</text>
    </g>
    <g fill="var(--pt-muted)" text-anchor="middle" style="font-size: 16px">
      <text x="152" y="246">0%</text>
      <text x="472" y="246">50%</text>
      <text x="792" y="246">100%</text>
    </g>
  </svg>
</figure>

<footer class="pt-source">출처 · 가상 응답 분류, 방식별 100건. 각 응답은 한 범주에만 포함했습니다.</footer>

---

<header class="pt-header">
  <h1>검수 완료가 계획보다 2주 늦었다</h1>
  <p class="pt-lead">시스템 개선 프로젝트의 계획과 실제 일정을 주 단위로 비교했습니다.</p>
</header>

<figure class="pt-content">
  <svg viewBox="0 0 848 264" width="100%" role="img" aria-labelledby="timeline-title timeline-data">
    <title id="timeline-title">WBS 계획과 실제 일정 비교</title>
    <desc id="timeline-data">자료 정리는 계획대로 1–2주차에 끝났습니다. 구현은 3–6주차로 계획했으며 실제로 7주차까지 진행했습니다. 검수는 7–8주차로 계획했으며 실제로 8–10주차에 진행했습니다.</desc>
    <rect x="684" y="56" width="144" height="161" fill="var(--pt-series)" opacity="0.10" />
    <text x="756" y="22" fill="var(--pt-series)" text-anchor="middle" style="font-size: 18px; font-weight: 700">2주 지연</text>
    <path d="M108 56H828 M108 217H828 M108 56V217 M180 56V217 M252 56V217 M324 56V217 M396 56V217 M468 56V217 M540 56V217 M612 56V217 M756 56V217 M828 56V217" fill="none" stroke="var(--pt-border)" />
    <path d="M684 56V217" fill="none" stroke="var(--pt-muted)" />
    <g fill="var(--pt-heading)" style="font-size: 18px; font-weight: 700">
      <text x="0" y="105">계획</text>
      <text x="0" y="180">실제</text>
    </g>
    <g fill="var(--pt-table-header)">
      <rect x="110" y="79" width="140" height="40" />
      <rect x="254" y="79" width="284" height="40" />
      <rect x="542" y="79" width="140" height="40" />
    </g>
    <g fill="var(--pt-table-header-text)" text-anchor="middle" style="font-size: 18px; font-weight: 700">
      <text x="180" y="105">자료 정리</text>
      <text x="396" y="105">구현</text>
      <text x="612" y="105">검수</text>
    </g>
    <rect x="110" y="154" width="140" height="40" fill="var(--pt-muted)" />
    <rect x="254" y="154" width="356" height="40" fill="var(--pt-heading)" />
    <rect x="614" y="154" width="212" height="40" fill="var(--pt-series)" />
    <g fill="var(--pt-background)" text-anchor="middle" style="font-size: 18px; font-weight: 700">
      <text x="180" y="180">자료 정리</text>
      <text x="432" y="180">구현</text>
      <text x="720" y="180">검수</text>
    </g>
    <g fill="var(--pt-muted)" text-anchor="middle" style="font-size: 15px">
      <text x="144" y="45">1주차</text><text x="216" y="45">2주차</text>
      <text x="288" y="45">3주차</text><text x="360" y="45">4주차</text>
      <text x="432" y="45">5주차</text><text x="504" y="45">6주차</text>
      <text x="576" y="45">7주차</text><text x="648" y="45">8주차</text>
      <text x="720" y="45">9주차</text><text x="792" y="45">10주차</text>
    </g>
    <text x="108" y="250" fill="var(--pt-muted)" style="font-size: 17px">계획 8주 · 실제 10주. 구현과 검수가 각각 1주씩 길어졌습니다.</text>
  </svg>
</figure>

<footer class="pt-source">출처 · 가상 사례</footer>
