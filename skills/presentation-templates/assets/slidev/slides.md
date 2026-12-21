---
theme: default
title: "문서 질의응답 평가"
aspectRatio: 16/9
canvasWidth: 960
colorSchema: light
htmlAttrs:
  lang: ko
fonts:
  provider: none
  sans: Pretendard
layout: default
class: pt-page pt-cover
defaults:
  layout: default
  class: pt-page
---

<header class="pt-cover-title">
  <p class="pt-cover-context">기술 연구 발표 <span class="pt-cover-date">발표일</span></p>
  <h1>문서 질의응답<br>평가 설계</h1>
  <p class="pt-lead">검색 범위를 넓히면 더 많은 질문에 근거를 갖춰 답할 수 있는가?</p>
</header>

<div class="pt-cover-presenter">
  <p class="pt-cover-affiliation"><strong>소속</strong><span>소속 팀 또는 기관</span></p>
  <p class="pt-cover-identity"><strong>발표 정보</strong><span>발표자 이름</span></p>
</div>

---

<header class="pt-header">
  <h1>평가 조건을 고정하고 검색 범위만 바꿨다</h1>
  <p class="pt-lead">기존 검색과 범위를 넓힌 검색에 동일한 질문 60개를 사용했습니다.</p>
</header>

<div class="pt-content pt-method">
  <figure class="pt-flow">
    <ol class="pt-stages">
      <li>
        <strong>질문 입력</strong>
        <span>같은 질문 60개</span>
      </li>
      <li class="pt-changed-stage">
        <strong>근거 검색</strong>
        <span>기존 범위</span>
        <span>보완 범위</span>
      </li>
      <li>
        <strong>답변 채점</strong>
        <span>같은 기준 적용</span>
      </li>
    </ol>
    <figcaption>두 방식의 평가 흐름</figcaption>
  </figure>
  <dl class="pt-conditions">
    <dt>질문 구성</dt>
    <dd>문서 한 건에서 답하는 질문과 여러 문서를 읽어야 하는 질문</dd>
    <dt>정답 판정</dt>
    <dd>답변 내용과 인용 근거가 모두 맞는 경우</dd>
    <dt>측정 범위</dt>
    <dd>정답률만 비교했습니다. 지연 시간과 비용은 측정하지 않았습니다.</dd>
  </dl>
</div>

---

<header class="pt-header">
  <h1>검색 범위를 넓힌 뒤 정답이 6건 늘었다</h1>
  <p class="pt-lead">동일한 가상 질문 60개를 같은 기준으로 채점한 결과입니다.</p>
</header>

<div class="pt-content pt-evidence">
  <figure class="pt-result-chart">
    <figcaption>검색 방식별 정답률</figcaption>
    <div class="pt-chart-row" style="--pt-chart-rate: 76.7%">
      <div class="pt-chart-label">기존 검색<span>60개 중 46개 정답</span></div>
      <div class="pt-chart-track">
        <span class="pt-chart-bar" aria-hidden="true"></span>
        <strong class="pt-chart-value">76.7%</strong>
      </div>
    </div>
    <div class="pt-chart-row pt-chart-emphasis" style="--pt-chart-rate: 86.7%">
      <div class="pt-chart-label">범위를 보완한 검색<span>60개 중 52개 정답</span></div>
      <div class="pt-chart-track">
        <span class="pt-chart-bar" aria-hidden="true"></span>
        <strong class="pt-chart-value">86.7%</strong>
      </div>
    </div>
    <div class="pt-chart-scale" aria-hidden="true"><span>0%</span><span>50%</span><span>100%</span></div>
  </figure>
  <div class="pt-observation">
    <p class="pt-delta">+10.0<span>%p</span></p>
    <p class="pt-observation-label">같은 질문에서의 정답률 차이</p>
    <p class="pt-observation-note">다른 질문군에서도 같은 차이가 나는지는 확인이 필요합니다.</p>
  </div>
</div>

<footer class="pt-source">출처 · 가상 평가 집계, 정답률은 소수 첫째 자리까지 표시</footer>

---

<header class="pt-header">
  <h1>예외 조항을 찾자 승인 조건이 달라졌다</h1>
  <p class="pt-lead">공통 질문 “예외 요청을 승인할 수 있는 조건은 무엇인가요?”</p>
</header>

<div class="pt-content pt-case">
  <div class="pt-responses">
    <figure>
      <figcaption>기존 검색으로 답변</figcaption>
      <blockquote>“예외 사유를 기록하면 승인할 수 있습니다.”</blockquote>
      <p class="pt-omission">누락 · 팀 책임자 확인</p>
    </figure>
    <figure>
      <figcaption>범위를 넓혀 답변</figcaption>
      <blockquote>“예외 사유를 기록하고 <strong>팀 책임자가 확인한 경우에만</strong> 승인할 수 있습니다.”</blockquote>
      <p class="pt-context">근거 · 일반 절차와 예외 조항</p>
    </figure>
  </div>
  <p class="pt-case-note">기존 검색 결과에는 일반 절차만 있어 예외 조항의 확인 요건이 답변에서 빠졌습니다.</p>
</div>

<footer class="pt-source">자료 · 가상 규정의 예외 승인 사례</footer>

---

<header class="pt-header">
  <h1>운영 적용 전 예외 질문과 검색 비용을 확인한다</h1>
  <p class="pt-lead">이번에 평가한 질문은 60개입니다. 다른 질문에서도 같은 차이가 나는지 확인해야 합니다.</p>
</header>

<dl class="pt-content pt-actions">
  <dt>확인 결과</dt>
  <dd>검색 범위를 보완한 뒤 정답이 <strong>46건에서 52건</strong>으로 늘었습니다.</dd>
  <dt>남은 검증</dt>
  <dd>다른 질문군의 정확도, 응답 지연, 검색 비용을 확인합니다.</dd>
  <dt>다음 조치</dt>
  <dd>예외 조항이 있는 질문을 따로 평가하고, 운영 제약을 함께 고려해 적용 범위를 정합니다.</dd>
</dl>
