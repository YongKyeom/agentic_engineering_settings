# 디자인 참고 자료와 반영 기준

공개 디자인 레퍼런스와 각 자료에서 참고한 원칙을 기록한다. 덱별 구성은 [레이아웃 가이드](layouts.md)에서 고른다.

## 사용자 확인

새 디자인의 확인이 필요하면 해당 발표의 시안에서 색, 배치, 정보 밀도를 비교한다. 사용자가 선택한 방향을 그 발표의 작업 기록에 남긴다. 이 저장소의 예시는 가상 자료로 작성한다.

## 외부 디자인 참고 자료

| 참고 자료 | 채택한 원칙과 적용 범위 |
| --- | --- |
| [Mck-ppt-design-skill의 지침](https://github.com/likaku/Mck-ppt-design-skill/blob/main/SKILL.md)과 [차트 레이아웃](https://github.com/likaku/Mck-ppt-design-skill/blob/main/references/layout-catalog.md#category-h-data-charts) | 근거가 있는 경우 제목에 결론을 쓰고, 한 장의 주장과 증거를 짝짓는다. 비교 목적에 따라 차트를 고르는 기준과 내장 데이터가 있는 PPTX 가로 막대를 적용했다. |
| [PPTX Design Styles의 스타일 레퍼런스](https://github.com/corazzon/pptx-design-styles/blob/main/references/styles.md)와 [시각 예시](https://corazzon.github.io/pptx-design-styles/preview/modern-pptx-designs-30.html) | Swiss 스타일의 정렬 격자, 일관된 글자 위계와 여백을 참고한다. 카드 격자는 독립 지표나 기능을 훑는 데 선택적으로 쓴다. 색 띠, 장식, 폰트 조합은 해당 자료의 예시로 본다. |
| [Frontend Slides의 시안 비교 절차](https://github.com/zarazhangrui/frontend-slides/blob/main/SKILL.md#phase-2-style-discovery) | 스타일을 말로만 고르기 어려울 때 같은 내용의 실제 HTML 시안을 보여 준다. 이번 스킬에서는 미정인 선택만 비교하고, 확인된 안을 최종 PDF 또는 편집 가능한 PPTX에 재현한다. |
| Frontend Slides의 [Swiss Modern](https://github.com/zarazhangrui/frontend-slides/blob/main/STYLE_PRESETS.md#11-swiss-modern)과 [Cobalt Grid](https://github.com/zarazhangrui/frontend-slides/blob/main/bold-template-pack/templates/cobalt-grid/preview.md) | 실험 결과 장의 비대칭 열, 차분한 구분선, 제목·수치·해석의 정렬을 참고했다. 배경 격자와 장식은 생략하고 기존 팔레트를 사용한다. |
| Frontend Slides의 [Cartesian](https://github.com/zarazhangrui/frontend-slides/blob/main/bold-template-pack/templates/cartesian/preview.md)과 [Broadside](https://github.com/zarazhangrui/frontend-slides/blob/main/bold-template-pack/templates/broadside/preview.md) | 방법 장에는 채운 카드 없이 순서를 읽게 하는 여백과 구분선을, 가벼운 기술 토크 표지에는 짧고 큰 한글 제목을 적용한다. |
| [Damir Sokolovsky의 Unslop](https://heydamir.design/unslop) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | 여백부터 시작하는 수정 순서, 근거에 모으는 강조, 한글 편집 기준을 [발표자료 시각 편집](visual-edit.md)에 맞게 재구성했다. 실물 UI 대신 읽을 근거가 화면의 중심이 되도록 설계한다. |

제작은 프로젝트에서 사용하는 `presentation-slidev` 또는 `pptx`에 맡긴다. 이 스킬의 가이드와 자산으로 외부 템플릿 스킬을 설치하지 않고 작업할 수 있다.
