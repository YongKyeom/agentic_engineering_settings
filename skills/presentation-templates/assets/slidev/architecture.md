---
theme: default
title: "문서 질의응답 아키텍처"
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
  <h1>문서 검색은 내부에서, 답변 생성은 외부에서 처리한다</h1>
  <p class="pt-lead">“반품 기한은 며칠인가요?”에 답하기 위해 사용자가 열 수 있는 반품 정책만 검색합니다.</p>
</header>

<figure class="pt-content">
  <svg viewBox="0 0 848 252" width="100%" role="img" aria-labelledby="architecture-title architecture-data">
    <title id="architecture-title">문서 질의응답의 내부와 외부 책임 경계</title>
    <desc id="architecture-data">반품 기한을 묻는 질문을 질의 API로 보냅니다. API가 사용자 권한을 확인하고 질문과 권한 범위를 검색 서비스에 전달합니다. 검색 서비스는 내부 정책 색인에서 허용된 문서만 검색해 반품 정책 4.2 조항의 발췌를 반환합니다. API는 질문과 이 발췌만 외부 생성 모델로 보내며 정책 원문은 내부에 둡니다.</desc>
    <defs>
      <marker id="architecture-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-muted)" />
      </marker>
      <marker id="architecture-model-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-accent)" />
      </marker>
    </defs>
    <g fill="var(--pt-heading)" style="font-size: 16px; font-weight: 700">
      <text x="151" y="20">내부 서비스 · 정책 원문 보관</text>
      <text x="670" y="20">외부 생성 모델</text>
    </g>
    <rect x="151" y="30" width="485" height="218" fill="none" stroke="var(--pt-border)" stroke-width="1.5" />
    <rect x="670" y="30" width="177" height="218" fill="none" stroke="var(--pt-border)" stroke-width="1.5" />
    <g fill="none" stroke="var(--pt-muted)" stroke-width="1.5" marker-end="url(#architecture-arrow)">
      <path d="M111 135H175" />
      <path d="M326 132H430" />
      <path d="M430 153H326" />
      <path d="M514 169V196" />
    </g>
    <path d="M250 111V64H759V111" fill="none" stroke="var(--pt-accent)" stroke-width="1.75" marker-end="url(#architecture-model-arrow)" />
    <g fill="var(--pt-surface)" stroke="var(--pt-border)">
      <rect x="1" y="111" width="110" height="58" />
      <rect x="175" y="111" width="151" height="58" />
      <rect x="430" y="111" width="168" height="58" />
      <rect x="430" y="196" width="168" height="42" />
      <rect x="688" y="111" width="142" height="58" />
    </g>
    <g fill="var(--pt-heading)" text-anchor="middle" style="font-size: 18px; font-weight: 700">
      <text x="56" y="146">질문 화면</text>
      <text x="250.5" y="135">질의 API</text>
      <text x="514" y="135">검색 서비스</text>
      <text x="514" y="214" style="font-size: 16px">정책 색인</text>
      <text x="759" y="135">생성 모델</text>
    </g>
    <g fill="var(--pt-muted)" text-anchor="middle" style="font-size: 14px">
      <text x="250.5" y="155">사용자 권한 확인</text>
      <text x="514" y="155">권한 범위로 검색</text>
      <text x="514" y="231">조항·문서 ID</text>
      <text x="759" y="155">발췌로 답변 생성</text>
      <text x="130" y="125">질문</text>
      <text x="378" y="121">질문·권한 범위</text>
      <text x="378" y="177">§4.2 발췌</text>
    </g>
    <text x="526" y="185" fill="var(--pt-muted)" style="font-size: 14px">권한 범위 조회</text>
    <text x="504" y="54" fill="var(--pt-accent)" text-anchor="middle" style="font-size: 16px; font-weight: 700">질문 + 허용된 §4.2 발췌</text>
  </svg>
</figure>

<footer class="pt-source">가상 반품 정책 §4.2 · 수령 후 14일 이내 반품할 수 있습니다. 정책 원문은 내부에 보관합니다.</footer>

---

<header class="pt-header">
  <h1>검색 근거가 없으면 모델 호출을 건너뛴다</h1>
  <p class="pt-lead">“반품 기한은 며칠인가요?”의 답변은 가상 반품 정책 §4.2의 발췌를 근거로 작성합니다.</p>
</header>

<figure class="pt-content">
  <svg viewBox="0 0 848 304" width="100%" role="img" aria-labelledby="sequence-title sequence-data">
    <title id="sequence-title">검색 근거에 따른 모델 호출 순서</title>
    <desc id="sequence-data">질문 화면에서 반품 기한을 묻습니다. API는 사용자 권한 범위에서 정책 색인을 검색하고 4.2 조항의 발췌 또는 빈 결과를 받습니다. 발췌가 있으면 API는 생성 모델에 질문과 발췌를 보내고 수령 후 14일이라는 답변을 받습니다. API는 답변과 반품 정책 4.2 조항을 반환합니다. 발췌가 없으면 모델 호출 없이 근거 없음을 반환합니다.</desc>
    <defs>
      <marker id="sequence-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-muted)" />
      </marker>
      <marker id="sequence-model-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-accent)" />
      </marker>
    </defs>
    <g fill="var(--pt-heading)" text-anchor="middle" style="font-size: 18px; font-weight: 700">
      <text x="90" y="24">질문 화면</text>
      <text x="310" y="24">질의 API</text>
      <text x="530" y="24">검색 서비스</text>
      <text x="755" y="24">생성 모델</text>
    </g>
    <path d="M90 38V295 M310 38V295 M530 38V295 M755 38V295" fill="none" stroke="var(--pt-border)" stroke-dasharray="4 4" />
    <rect x="59" y="134" width="768" height="162" fill="none" stroke="var(--pt-border)" />
    <path d="M59 237H827" fill="none" stroke="var(--pt-border)" />
    <text x="16" y="50" fill="var(--pt-muted)" text-anchor="middle" style="font-size: 14px">시간</text>
    <g fill="none" stroke="var(--pt-muted)" stroke-width="1.5" marker-end="url(#sequence-arrow)">
      <path d="M16 60V118" />
      <path d="M90 60H310" />
      <path d="M310 91H530" />
      <path d="M530 121H310" />
      <path d="M755 199H310" />
      <path d="M310 226H90" />
      <path d="M310 285H90" />
    </g>
    <path d="M310 171H755" fill="none" stroke="var(--pt-accent)" stroke-width="1.75" marker-end="url(#sequence-model-arrow)" />
    <g fill="var(--pt-text)" text-anchor="middle" style="font-size: 15px">
      <text x="200" y="53">질문</text>
      <text x="420" y="84">권한 적용 · 정책 색인 조회</text>
      <text x="420" y="114">§4.2 발췌 또는 빈 결과</text>
      <text x="642.5" y="164" fill="var(--pt-accent)">질문 + §4.2 발췌</text>
      <text x="642.5" y="192">수령 후 14일</text>
      <text x="200" y="219">수령 후 14일 · 반품 정책 §4.2</text>
      <text x="200" y="278">확인할 수 있는 근거 없음</text>
    </g>
    <g fill="var(--pt-heading)" style="font-size: 14px; font-weight: 700">
      <text x="101" y="153">발췌 있음</text>
      <text x="101" y="255">발췌 없음</text>
    </g>
  </svg>
</figure>

<footer class="pt-source">검색 결과가 비어 있거나 권한으로 열 수 있는 조항이 없으면 생성 모델을 호출하지 않습니다.</footer>

---

<header class="pt-header">
  <h1>기기에서 먼저 저장하고 연결되면 동기화한다</h1>
  <p class="pt-lead">현장에서 입력한 A 품목 20개를 초안으로 저장합니다. 연결이 끊겨도 대기 작업 JOB-204는 기기에 남습니다.</p>
</header>

<figure class="pt-content">
  <svg viewBox="0 0 848 284" width="100%" role="img" aria-labelledby="sync-title sync-data">
    <title id="sync-title">로컬 기록 저장과 선택적 서버 동기화</title>
    <desc id="sync-data">입력 화면이 A 품목 20개 초안과 JOB-204를 기기에 저장합니다. 저장 응답은 기기에 저장됐음을 뜻합니다. 연결과 로그인 후 동기화 API에 같은 JOB-204로 재시도합니다. 서버 원장은 작업 ID를 기준으로 한 번만 반영하고, 재시도에는 기존 영수증을 반환합니다. 로컬 저장소는 영수증을 보관하고 동기화를 완료합니다.</desc>
    <defs>
      <marker id="sync-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-muted)" />
      </marker>
      <marker id="sync-send-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-accent)" />
      </marker>
    </defs>
    <g fill="var(--pt-heading)" text-anchor="middle" style="font-size: 18px; font-weight: 700">
      <text x="90" y="24">입력 화면</text>
      <text x="310" y="24">로컬 저장소</text>
      <text x="530" y="24">동기화 API</text>
      <text x="755" y="24">서버 원장</text>
    </g>
    <path d="M90 38V276 M310 38V276 M530 38V276 M755 38V276" fill="none" stroke="var(--pt-border)" stroke-dasharray="4 4" />
    <rect x="59" y="111" width="768" height="166" fill="none" stroke="var(--pt-border)" />
    <text x="101" y="132" fill="var(--pt-heading)" style="font-size: 14px; font-weight: 700">연결 및 로그인 시</text>
    <text x="16" y="50" fill="var(--pt-muted)" text-anchor="middle" style="font-size: 14px">시간</text>
    <g fill="none" stroke="var(--pt-muted)" stroke-width="1.5" marker-end="url(#sync-arrow)">
      <path d="M16 60V118" />
      <path d="M90 63H310" />
      <path d="M310 95H90" />
      <path d="M530 190H755" />
      <path d="M755 222H530" />
      <path d="M530 254H310" />
    </g>
    <path d="M310 158H530" fill="none" stroke="var(--pt-accent)" stroke-width="1.75" marker-end="url(#sync-send-arrow)" />
    <g fill="var(--pt-text)" text-anchor="middle" style="font-size: 15px">
      <text x="200" y="56">초안 + JOB-204 저장</text>
      <text x="200" y="88">기기에 저장됨 · 서버 미반영</text>
      <text x="420" y="151" fill="var(--pt-accent)">JOB-204로 전송·재시도</text>
      <text x="642.5" y="183">작업 ID 기준 반영</text>
      <text x="642.5" y="215">처리 영수증 반환</text>
      <text x="420" y="247">영수증 저장 · 동기화 완료</text>
    </g>
  </svg>
</figure>

<footer class="pt-source">JOB-204가 이미 반영됐다면 서버 원장은 이전 처리 영수증을 반환합니다.</footer>

---

<header class="pt-header">
  <h1>업무별 에이전트는 권한 확인과 이력을 공유한다</h1>
  <p class="pt-lead">“A 품목 20개를 주문해 줘” 요청은 주문 에이전트가 맡고, 재고 시스템에서 가용 수량을 확인합니다.</p>
</header>

<figure class="pt-content">
  <svg viewBox="0 0 848 284" width="100%" role="img" aria-labelledby="peer-agents-title peer-agents-data">
    <title id="peer-agents-title">세 업무 에이전트와 담당 시스템의 연결</title>
    <desc id="peer-agents-data">세 에이전트가 권한 확인 API, 승인 상태 저장소, 작업 이력 원장을 공유합니다. A 품목 20개 주문에는 주문 에이전트만 실행됩니다. 주문 에이전트가 재고 시스템에서 가용 수량을 읽습니다. 모델이 주문 역할과 재고 확인을 제안하고, 코드는 권한과 승인을 확인한 뒤 주문 시스템에 반영합니다.</desc>
    <defs>
      <marker id="peer-agent-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-muted)" />
      </marker>
      <marker id="peer-agent-read-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-accent)" />
      </marker>
    </defs>
    <rect x="34" y="12" width="780" height="42" fill="var(--pt-surface)" stroke="var(--pt-border)" />
    <text x="424" y="39" fill="var(--pt-heading)" text-anchor="middle" style="font-size: 18px; font-weight: 700">공유 · 권한 확인 API / 승인 상태 저장소 / 작업 이력 원장</text>
    <path d="M143 54V77 M424 54V77 M705 54V77" fill="none" stroke="var(--pt-border)" stroke-width="1.5" />
    <g fill="none" stroke="var(--pt-border)">
      <rect x="34" y="77" width="218" height="46" />
      <rect x="596" y="77" width="218" height="46" />
    </g>
    <rect x="315" y="77" width="218" height="46" fill="var(--pt-surface)" stroke="var(--pt-accent)" stroke-width="1.5" />
    <g fill="none" stroke="var(--pt-border)">
      <rect x="34" y="174" width="218" height="42" />
      <rect x="315" y="174" width="218" height="42" />
      <rect x="596" y="174" width="218" height="42" />
    </g>
    <g fill="none" stroke="var(--pt-muted)" stroke-width="1.5" marker-end="url(#peer-agent-arrow)">
      <path d="M143 123V174" />
      <path d="M705 123V174" />
    </g>
    <g fill="none" stroke="var(--pt-accent)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#peer-agent-read-arrow)">
      <path d="M315 100H285V195H252" />
    </g>
    <path d="M424 123V174" fill="none" stroke="var(--pt-accent)" stroke-width="1.75" marker-end="url(#peer-agent-read-arrow)" />
    <g fill="var(--pt-heading)" text-anchor="middle" style="font-size: 18px; font-weight: 700">
      <text x="143" y="106">재고 에이전트</text>
      <text x="424" y="106" fill="var(--pt-accent)">주문 에이전트 · 담당</text>
      <text x="705" y="106">배송 에이전트</text>
      <text x="143" y="201">재고 시스템</text>
      <text x="424" y="201">주문 시스템</text>
      <text x="705" y="201">배송 시스템</text>
    </g>
    <text x="273" y="155" fill="var(--pt-accent)" text-anchor="end" style="font-size: 14px; font-weight: 700">가용 재고 조회</text>
    <text x="436" y="153" fill="var(--pt-accent)" style="font-size: 14px; font-weight: 700">승인 후 주문 반영</text>
    <path d="M34 236H814" fill="none" stroke="var(--pt-border)" />
    <g fill="var(--pt-heading)" style="font-size: 16px; font-weight: 700">
      <text x="34" y="261">모델 판단</text>
      <text x="433" y="261">코드 집행</text>
    </g>
    <g fill="var(--pt-text)" style="font-size: 15px">
      <text x="114" y="261">주문 역할과 가용 재고 확인을 제안</text>
      <text x="513" y="261">권한·승인 확인 후 주문을 기록</text>
    </g>
  </svg>
</figure>

<footer class="pt-source">실선 · 담당 시스템　|　점선 · 읽기 전용 재고 조회　|　강조 · 이번 주문을 맡은 역할과 연결</footer>

---

<header class="pt-header">
  <h1>조회는 바로 처리하고 변경은 승인 후 실행한다</h1>
  <p class="pt-lead">“주문 수량을 15개에서 20개로 바꿔 줘”를 REQ-218에 저장합니다. 승인 후 같은 요청을 재개합니다.</p>
</header>

<figure class="pt-content">
  <svg viewBox="0 0 848 274" width="100%" role="img" aria-labelledby="approval-flow-title approval-flow-data">
    <title id="approval-flow-title">조회와 승인 기반 변경의 실행 분기</title>
    <desc id="approval-flow-data">조회 요청은 결과를 바로 반환합니다. 주문 수량을 15개에서 20개로 바꾸려면 변경안 REQ-218을 저장하고 승인을 기다립니다. 승인되면 같은 요청을 재개해 권한을 확인합니다. 권한이 유효하면 수량을 반영하고 실행 영수증을 기록합니다. 승인이 거절되거나 재개 후 권한이 없으면 쓰기를 건너뜁니다.</desc>
    <defs>
      <marker id="approval-flow-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-muted)" />
      </marker>
      <marker id="approval-flow-resume-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-accent)" />
      </marker>
    </defs>
    <path d="M122 118H145" fill="none" stroke="var(--pt-muted)" stroke-width="1.5" />
    <g fill="none" stroke="var(--pt-muted)" stroke-width="1.5" marker-end="url(#approval-flow-arrow)">
      <path d="M145 118V63H178" />
      <path d="M145 118V176H178" />
      <path d="M304 176H334" />
      <path d="M450 176H480V239H514" />
      <path d="M584 162V217" />
    </g>
    <g fill="none" stroke="var(--pt-accent)" stroke-width="1.75" marker-end="url(#approval-flow-resume-arrow)">
      <path d="M450 176H480V138.5H514" />
      <path d="M654 138.5H716" />
    </g>
    <g fill="var(--pt-surface)" stroke="var(--pt-border)">
      <rect x="2" y="95" width="120" height="46" />
      <rect x="178" y="42" width="126" height="42" />
      <rect x="178" y="152" width="126" height="48" />
      <rect x="334" y="152" width="116" height="48" />
      <rect x="514" y="115" width="140" height="47" />
      <rect x="716" y="115" width="130" height="47" />
      <rect x="514" y="217" width="140" height="44" />
    </g>
    <g fill="var(--pt-heading)" text-anchor="middle" style="font-size: 17px; font-weight: 700">
      <text x="62" y="124">요청 분류</text>
      <text x="241" y="69">결과 반환</text>
      <text x="241" y="173">변경안 저장</text>
      <text x="392" y="182">승인 대기</text>
      <text x="584" y="135">REQ-218 재개</text>
      <text x="781" y="135">수량 20개 반영</text>
      <text x="584" y="245">미실행 종료</text>
    </g>
    <g fill="var(--pt-muted)" text-anchor="middle" style="font-size: 14px">
      <text x="241" y="191">REQ-218</text>
      <text x="584" y="153">권한 재확인</text>
      <text x="781" y="153">영수증 기록</text>
      <text x="160" y="55">조회</text>
      <text x="160" y="168">변경</text>
      <text x="496" y="232">거절</text>
    </g>
    <text x="485" y="130" fill="var(--pt-accent)" style="font-size: 14px">승인</text>
    <text x="685" y="128" fill="var(--pt-accent)" text-anchor="middle" style="font-size: 13px">권한 유효</text>
    <text x="596" y="195" fill="var(--pt-muted)" style="font-size: 14px">권한 없음</text>
  </svg>
</figure>

<footer class="pt-source">실행 영수증 예 · REQ-218 / 주문 수량 15개 → 20개 / 반영 완료</footer>

---

<header class="pt-header">
  <h1>승인 뒤에는 저장한 실행 지점에서 이어서 처리한다</h1>
  <p class="pt-lead">선택 입력은 바로 처리합니다. 텍스트 요청은 체크포인트에서 이어서 모델과 도구를 실행합니다.</p>
</header>

<figure class="pt-content">
  <svg viewBox="0 0 848 268" width="100%" role="img" aria-labelledby="runtime-title runtime-data">
    <title id="runtime-title">요청 런타임의 직접 처리, 도구 반복 호출, 승인 재개</title>
    <desc id="runtime-data">클라이언트가 POST /requests로 보낸 입력에서 선택과 텍스트를 구분합니다. 선택은 바로 처리해 최종 스트림으로 반환합니다. 텍스트는 체크포인트를 기준으로 분기하고 모델로 보냅니다. 도구 실행 결과를 모델에 돌려주며 조회 응답은 바로 스트리밍합니다. 변경 제안은 요청 ID와 승인 체크포인트를 저장합니다. 승인 뒤 같은 요청을 재개하고 권한을 재확인합니다. 도구가 변경을 실행하면 영수증을 기록하고 최종 스트림으로 보냅니다.</desc>
    <defs>
      <marker id="runtime-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-muted)" />
      </marker>
      <marker id="runtime-approval-arrow" viewBox="0 0 8 8" markerWidth="6" markerHeight="6" refX="7" refY="4" orient="auto">
        <path d="M0 0L8 4 0 8Z" fill="var(--pt-accent)" />
      </marker>
    </defs>
    <g fill="none" stroke="var(--pt-muted)" stroke-width="1.5" marker-end="url(#runtime-arrow)">
      <path d="M126 112H147" />
      <path d="M267 112H286V35H308" />
      <path d="M267 112H308" />
      <path d="M450 112H486" />
      <path d="M620 103H688" />
      <path d="M688 125H620" />
      <path d="M450 35H838V203" />
      <path d="M583 135V163H773V203" />
    </g>
    <g fill="none" stroke="var(--pt-accent)" stroke-width="1.75" marker-end="url(#runtime-approval-arrow)">
      <path d="M523 135V184H210V203" />
      <path d="M282 226H328" />
      <path d="M474 226H514" />
      <path d="M654 226H700" />
    </g>
    <g fill="var(--pt-surface)" stroke="var(--pt-border)">
      <rect x="1" y="89" width="125" height="46" />
      <rect x="147" y="89" width="120" height="46" />
      <rect x="308" y="13" width="142" height="44" />
      <rect x="308" y="89" width="142" height="46" />
      <rect x="486" y="89" width="134" height="46" />
      <rect x="688" y="89" width="144" height="46" />
      <rect x="138" y="203" width="144" height="46" />
      <rect x="328" y="203" width="146" height="46" />
      <rect x="514" y="203" width="140" height="46" />
      <rect x="700" y="203" width="146" height="46" />
    </g>
    <g fill="var(--pt-heading)" text-anchor="middle" style="font-size: 17px; font-weight: 700">
      <text x="63.5" y="116" style="font-size: 15px">POST /requests</text>
      <text x="207" y="116">입력 파싱</text>
      <text x="379" y="40">선택 직접 처리</text>
      <text x="379" y="116">체크포인트 분기</text>
      <text x="553" y="116">모델</text>
      <text x="760" y="116">도구</text>
      <text x="210" y="222">승인 체크포인트</text>
      <text x="401" y="222">REQ-218 재개</text>
      <text x="584" y="222">변경 실행</text>
      <text x="773" y="222">최종 스트림</text>
    </g>
    <g fill="var(--pt-muted)" text-anchor="middle" style="font-size: 13px">
      <text x="63.5" y="78">클라이언트</text>
      <text x="269" y="74">선택</text>
      <text x="289" y="134">텍스트</text>
      <text x="654" y="94">도구 요청</text>
      <text x="654" y="147">도구 결과</text>
      <text x="738" y="155">조회 응답</text>
      <text x="210" y="241">요청 ID·실행 위치 저장</text>
      <text x="401" y="241">권한 재확인</text>
      <text x="584" y="241">실행 영수증 기록</text>
      <text x="773" y="241">응답·영수증 반환</text>
    </g>
    <g fill="var(--pt-accent)" text-anchor="middle" style="font-size: 14px; font-weight: 700">
      <text x="365" y="175">변경 제안</text>
      <text x="305" y="217">승인</text>
    </g>
  </svg>
</figure>

<footer class="pt-source">도구 결과는 모델 판단에 다시 사용합니다. 거절되거나 재개 후 권한이 없으면 쓰기를 건너뜁니다.</footer>
