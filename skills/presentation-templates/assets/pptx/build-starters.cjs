#!/usr/bin/env node
const fs = require('node:fs/promises');
const path = require('node:path');
const PptxGenJS = require('pptxgenjs');
const JSZip = require(require.resolve('jszip', { paths: [require.resolve('pptxgenjs')] }));
const palettes = require('../palettes.json');

const LEFT = 0.72;
const WIDTH = 11.89;
const TYPE = {
  cover: 36, title: 26, lead: 14, body: 14, caption: 16, label: 12, source: 10,
  tableHead: 12, tableBody: 14, figure: 22,
};
const SECTION = {
  cover: '시작', method: '방법과 근거', evidence: '방법과 근거', chart: '방법과 근거',
  case: '방법과 근거', close: '정리', trend: '별첨 · 차트 예시',
  grouped: '별첨 · 차트 예시', composition: '별첨 · 차트 예시',
};

function themeColors(palette) {
  const hex = (role) => {
    const value = palette[role];
    if (!/^#[a-f\d]{6}$/i.test(value)) throw new Error(`Invalid palette value for ${role}: ${value}`);
    return value.slice(1);
  };
  return {
    dk1: hex('text'), lt1: hex('background'), dk2: hex('muted'), lt2: hex('surface'),
    accent1: hex('accent'), accent2: hex('series'), accent3: hex('alert'),
    accent4: hex('border'), accent5: hex('muted'), accent6: hex('heading'),
    hlink: hex('series'), folHlink: hex('muted'),
  };
}

async function writeWithTheme(pptx, fileName, name, colors) {
  const zip = await JSZip.loadAsync(await pptx.write({ outputType: 'nodebuffer' }));
  const part = 'ppt/theme/theme1.xml';
  const source = await zip.file(part)?.async('string');
  const scheme = /<a:clrScheme\b[^>]*>[\s\S]*?<\/a:clrScheme>/;
  if (!source || !scheme.test(source)) throw new Error('PptxGenJS did not write the expected color scheme.');
  const slots = Object.entries(colors).map(([key, hex]) => `<a:${key}><a:srgbClr val="${hex}"/></a:${key}>`);
  // Give the notes master its own theme before restoring the schema's master order.
  const notesRels = 'ppt/notesMasters/_rels/notesMaster1.xml.rels';
  const notesXml = await zip.file(notesRels).async('string');
  const types = '[Content_Types].xml';
  const typesXml = await zip.file(types).async('string');
  const presentation = 'ppt/presentation.xml';
  const presentationXml = await zip.file(presentation).async('string');
  zip.file(notesRels, notesXml.replace('../theme/theme1.xml', '../theme/notes-theme.xml'));
  zip.file('ppt/theme/notes-theme.xml', source);
  // The exporter lists extra master overrides even though custom layouts share one master.
  const existingTypes = typesXml.replace(/<Override PartName="\/([^"]+)"[^>]*\/>/g,
    (override, target) => zip.file(target) ? override : '');
  zip.file(types, existingTypes.replace('</Types>',
    '<Override PartName="/ppt/theme/notes-theme.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/></Types>'));
  const order = /(<p:sldIdLst>[\s\S]*?<\/p:sldIdLst>)(\s*)(<p:notesMasterIdLst>[\s\S]*?<\/p:notesMasterIdLst>)/;
  zip.file(presentation, presentationXml.replace(order, '$3$2$1'));

  // PptxGenJS sets font names but writes stock Office colors.
  zip.file(part, source.replace('name="Office Theme"', `name="Presentation ${name}"`)
    .replace(scheme, `<a:clrScheme name="Presentation ${name}">${slots.join('')}</a:clrScheme>`));
  // No Style, No Grid. The table owns its colors and borders and stays editable.
  const plainTable = '<a:tblPr><a:tableStyleId>{2D5ABB26-0587-4C30-8999-92F81FD0307C}</a:tableStyleId></a:tblPr>';
  for (const slide of zip.file(/^ppt\/slides\/slide\d+\.xml$/)) {
    const xml = await slide.async('string');
    // The starter has no object-ID references. Table, chart, and slide-number IDs can collide.
    let id = 0;
    zip.file(slide.name, xml.replace(/(<p:cNvPr\s+id=")\d+(")/g,
      (_, start, end) => `${start}${++id}${end}`).replaceAll('<a:tblPr/>', plainTable));
  }
  // PptxGenJS 4.0.1 writes a series-axis reference even for 2D bars. PowerPoint
  // requires each plot axis reference to point to an axis declared in that chart.
  for (const chart of zip.file(/^ppt\/charts\/chart\d+\.xml$/)) {
    const xml = await chart.async('string');
    const axes = new Set(Array.from(xml.matchAll(/<c:(?:catAx|valAx|serAx|dateAx)>\s*<c:axId val="(\d+)"\s*\/>/g), match => match[1]));
    const definedAxes = xml.replace(/<c:axId val="(\d+)"\s*\/>/g, (tag, id) => axes.has(id) ? tag : '');
    // Bar series schema orders per-point fills before the series data labels.
    const seriesOrder = /(<c:dLbls>[\s\S]*?<\/c:dLbls>)\s*((?:<c:dPt>[\s\S]*?<\/c:dPt>\s*)+)/g;
    // Line series use a marker before labels and have no invert-if-negative setting.
    const ordered = definedAxes.replace(seriesOrder, '$2$1').replace(/<c:lineChart>[\s\S]*?<\/c:lineChart>/g,
      line => line.replace(/<c:lineChart>(?!\s*<c:grouping\b)/, '<c:lineChart><c:grouping val="standard"/>')
        .replace(/<c:invertIfNegative\b[^>]*\/>/g, '')
        .replace(/(<c:dLbls>[\s\S]*?<\/c:dLbls>)\s*(<c:marker>[\s\S]*?<\/c:marker>)/g, '$2$1'));
    zip.file(chart.name, ordered);
  }
  // Office packages need parts, not explicit folder entries.
  for (const [entry, contents] of Object.entries(zip.files)) if (contents.dir) delete zip.files[entry];
  await fs.writeFile(fileName, await zip.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' }));
}

async function buildStarter(name, palette) {
  const pptx = new PptxGenJS();
  pptx.layout = 'LAYOUT_WIDE';
  pptx.author = 'Presentation Templates';
  pptx.subject = '편집 가능한 한국어 발표자료 스타터';
  pptx.title = `발표자료 스타터 | ${palette.label}`;
  pptx.lang = 'ko-KR';
  pptx.theme = { headFontFace: palette.font, bodyFontFace: palette.font };

  // Explicit RGB on the visible objects keeps their palette independent of Office theme variants.
  const ink = Object.fromEntries(Object.entries(palette)
    .filter(([, value]) => /^#[a-f\d]{6}$/i.test(value))
    .map(([role, value]) => [role, value.slice(1)]));
  const text = (slide, objectName, value, x, y, w, h, options = {}) => slide.addText(value, {
    x, y, w, h, objectName, margin: 0, valign: 'mid',
    fontFace: palette.font, fontSize: TYPE.body, lang: 'ko-KR', color: ink.text, ...options,
  });
  const rect = (slide, objectName, x, y, w, h, color) => slide.addShape(pptx.ShapeType.rect, {
    objectName, x, y, w, h, fill: { color }, line: { color, transparency: 100 },
  });
  const segment = (slide, x, y, w, h, color, endArrowType = 'none') => slide.addShape(pptx.ShapeType.line, {
    x, y, w, h, line: { color, width: 0.9, endArrowType },
  });
  const rule = (slide, x, y, w) => segment(slide, x, y, w, 0, ink.border);
  const label = (slide, objectName, value, x, y, w, color = ink.accent) =>
    text(slide, objectName, value, x, y, w, 0.29, { fontSize: TYPE.label, bold: true, color });
  const caption = (slide, objectName, value, x, y, w) =>
    text(slide, objectName, value, x, y, w, 0.32, { fontSize: TYPE.caption, bold: true, color: ink.heading });

  for (const frame of Object.keys(SECTION)) {
    const cover = frame === 'cover';
    pptx.defineSlideMaster({
      title: frame,
      background: { color: ink.background },
      objects: [{
        rect: {
          x: 0.72, y: 0.24, w: 11.89, h: 0.012,
          fill: { color: ink.border }, line: { color: ink.border, transparency: 100 },
        },
      }],
      ...(cover ? {} : { slideNumber: {
        x: 11.8, y: 7.05, w: 0.8, h: 0.26, fontSize: TYPE.source, align: 'right', color: ink.muted,
      } }),
    });
  }

  const sections = new Set();
  function addSlide(frame, heading, title, lead, footnote, notes) {
    const sectionTitle = SECTION[frame];
    if (!sections.has(sectionTitle)) {
      pptx.addSection({ title: sectionTitle });
      sections.add(sectionTitle);
    }
    const slide = pptx.addSlide({ masterName: frame, sectionTitle });
    if (frame === 'cover') {
      segment(slide, 0.86, 1.56, 0, 2.96, ink.accent);
      text(slide, '섹션', heading, 1.28, 1.56, 2.18, 0.30,
        { fontSize: TYPE.label, bold: true, color: ink.accent });
      text(slide, '발표일', '발표일', 2.77, 1.56, 3.35, 0.30, { fontSize: TYPE.label, color: ink.muted });
      text(slide, '제목', title, 1.28, 2.02, 10.60, 1.34,
        { fontSize: TYPE.cover, bold: true, color: ink.heading });
      text(slide, '핵심 설명', lead, 1.28, 3.53, 10.60, 0.73,
        { fontSize: TYPE.caption, color: ink.muted });
      rule(slide, 1.28, 5.19, 11.32);
      label(slide, '소속 표제', '소속', 1.28, 5.47, 5.4);
      text(slide, '소속', '소속 팀 또는 기관', 1.28, 5.91, 5.6, 0.34, { fontSize: TYPE.body });
      label(slide, '발표 정보 표제', '발표 정보', 9.43, 5.47, 3.17);
      text(slide, '발표 정보', '발표자 이름', 9.43, 5.91, 3.17, 0.34, { fontSize: TYPE.body });
    } else {
      label(slide, '섹션', heading, LEFT, 0.50, 5, ink.muted);
      text(slide, '제목', title, LEFT, 0.87, WIDTH, 0.57,
        { fontSize: TYPE.title, bold: true, color: ink.heading });
      rect(slide, '설명 강조선', LEFT, 1.57, 0.028, 0.36, ink.series);
      text(slide, '핵심 설명', lead, LEFT + 0.17, 1.57, WIDTH - 0.17, 0.36,
        { fontSize: TYPE.lead, color: ink.muted });
    }
    if (footnote) {
      rule(slide, LEFT, 6.91, WIDTH);
      text(slide, '바닥글', footnote, LEFT, 7.04, 10.95, 0.27, { fontSize: TYPE.source, color: ink.muted });
    }
    slide.addNotes(notes);
    return slide;
  }

  addSlide('cover', '연구 발표',
    '검색 범위가 달라지면\n답변도 달라질까',
    '같은 질문에 두 검색 방식을 적용해\n정답과 근거가 어떻게 달라지는지 비교했습니다.',
    '', '가상 사례입니다. 표지와 발표자 정보를 실제 발표 정보로 교체합니다.');

  const method = addSlide('method', '구조·방법', '질문과 채점은 고정하고 검색 범위만 바꿨다',
    '같은 질문 60개에 동일한 답변 생성기와 채점 기준을 적용했습니다.',
    '가상 평가 설계  /  질문과 근거가 모두 맞을 때 정답',
    '왼쪽은 비교한 처리 경로, 오른쪽은 결과를 해석할 때 필요한 통제 조건입니다.');
  caption(method, '그림 제목', '그림 1  ·  비교 흐름', LEFT, 2.62, 7.42);
  const lineColor = ink.muted;
  segment(method, 2.17, 4.27, 0.35, 0, lineColor);
  segment(method, 2.52, 3.62, 0, 1.3, lineColor);
  segment(method, 2.52, 3.62, 0.43, 0, lineColor, 'triangle');
  segment(method, 2.52, 4.92, 0.43, 0, ink.series, 'triangle');
  segment(method, 5.25, 3.62, 0.42, 0, lineColor);
  segment(method, 5.25, 4.92, 0.42, 0, ink.series);
  segment(method, 5.67, 3.62, 0, 1.3, lineColor);
  segment(method, 5.67, 4.27, 0.47, 0, lineColor, 'triangle');
  const node = (heading, detail, x, centerY, w, focus = false) => {
    text(method, heading, heading, x + 0.12, centerY - 0.29, w - 0.24, 0.30,
      { fontSize: TYPE.body, bold: true, color: focus ? ink.series : ink.heading });
    text(method, `${heading} 설명`, detail, x + 0.12, centerY + 0.09, w - 0.24, 0.22,
      { fontSize: TYPE.label, color: ink.muted });
  };
  node('질문 60개', '동일 입력', LEFT, 4.27, 1.45);
  node('기준 검색', '기존 문서 범위', 2.95, 3.62, 2.30);
  node('확장 검색', '문서 범위 보완', 2.95, 4.92, 2.30, true);
  node('답변과 채점', '동일한 판정 기준', 6.18, 4.27, 1.96);
  caption(method, '조건 목록 제목', '비교 조건', 8.72, 2.62, 3.89);
  const controls = [
    ['고정', '질문 집합, 답변 생성기, 채점 기준'],
    ['변경', '검색 대상 문서의 범위'],
    ['미측정', '응답 시간, 검색 비용'],
  ];
  controls.forEach(([status, detail], i) => {
    const y = 3.02 + i * 0.96;
    rule(method, 8.72, y, 3.89);
    text(method, `조건 ${status}`, status, 8.72, y + 0.10, 3.89, 0.27, { bold: true });
    text(method, `조건 ${status} 세부`, detail, 8.72, y + 0.41, 3.89, 0.27,
      { fontSize: TYPE.label, color: ink.muted });
  });

  const evidence = addSlide('evidence', '결과·근거', '검색 범위를 넓히자 정답이 6건 늘었다',
    '같은 가상 질문 60개를 비교한 결과입니다. 응답 시간과 검색 비용은 측정하지 않았습니다.',
    '출처  /  가상 평가 집계 · 동일 표본 · 정답률은 소수 첫째 자리 반올림',
    '표와 다음 장 차트는 같은 결과를 보여 주는 대안입니다. 정답 수까지 비교해야 하면 이 표를 씁니다.');
  const totalQuestions = 60;
  const resultCounts = [['기준 범위', 46], ['확장 범위', 52]];
  caption(evidence, '표 제목', '표 1  ·  방식별 정답 수와 정답률', LEFT, 2.58, 8.02);
  const columns = ['검색 방식', '질문 수', '정답 수', '정답률'];
  const dataRows = resultCounts.map(([kind, count]) => [
    kind, String(totalQuestions), String(count), `${(count * 100 / totalQuestions).toFixed(1)}%`,
  ]);
  const rows = [columns, ...dataRows].map((row, i) => row.map((value, j) => {
    const isHeader = i === 0;
    const isFocus = i === 2 && j > 1;
    return {
      text: value,
      options: {
        align: isHeader ? 'center' : j === 0 ? 'left' : 'right',
        valign: 'middle',
        fontSize: isHeader ? TYPE.tableHead : TYPE.tableBody,
        bold: isHeader || isFocus,
        color: isHeader ? ink.tableHeaderText : isFocus ? ink.series : ink.text,
        fill: { color: isHeader ? ink.tableHeader : ink.background },
        border: [
          { type: 'none' },
          j < columns.length - 1 ? { type: 'solid', pt: 0.5, color: ink.border } : { type: 'none' },
          { type: 'solid', pt: isHeader ? 0.9 : 0.55, color: ink.border },
          { type: 'none' },
        ],
      },
    };
  }));
  evidence.addTable(rows, {
    x: LEFT, y: 3.04, w: 8.02, colW: [2.65, 1.64, 1.66, 2.07], rowH: 0.51, autoPage: false,
    margin: [6, 12, 6, 12], fontFace: palette.font, fontSize: TYPE.tableBody,
    valign: 'middle', objectName: '방식별 결과 표',
  });
  segment(evidence, 9.03, 3.04, 0, 1.53, ink.border);
  label(evidence, '지표 이름', '정답률 차이', 9.32, 3.15, 2.98, ink.muted);
  text(evidence, '정답률 차이', '+10.0%p', 9.32, 3.50, 3.02, 0.46,
      { fontSize: TYPE.figure, bold: true, color: ink.heading });
  text(evidence, '비교 범위', '같은 질문 60개를 비교', 9.32, 4.01, 2.98, 0.35,
    { fontSize: TYPE.body, color: ink.muted });
  rule(evidence, LEFT, 5.07, WIDTH);
  label(evidence, '해석 범위 라벨', '해석 범위', LEFT, 5.28, 1.3);
  text(evidence, '해석 범위', '다른 질문에서도 같은 차이가 나는지는 아직 확인하지 못했습니다.',
    LEFT + 1.42, 5.25, WIDTH - 1.42, 0.34);

  const chart = addSlide('chart', '결과·근거', '검색 범위를 넓히자 정답률이 10.0%p 높아졌다',
    '가상 질문 60개에서 기준 범위 46건, 확장 범위 52건이 정답이었습니다.',
    '출처  /  가상 평가 집계 · 동일 표본 · 정답률은 소수 첫째 자리 반올림',
    '앞 장 표의 대안입니다. 데이터 편집에서 두 방식의 값을 바꾸고 제목, 비교 조건, 출처를 함께 갱신합니다.');
  caption(chart, '그림 제목', '그림 2  ·  방식별 정답률', LEFT, 2.55, 8.02);
  chart.addChart(pptx.ChartType.bar, [{
    name: '정답률',
    labels: resultCounts.map(([kind]) => kind),
    values: resultCounts.map(([, count]) => count / totalQuestions),
  }], {
    x: LEFT, y: 2.93, w: 8.75, h: 3.24,
    objectName: '방식별 정답률 차트',
    barDir: 'bar', barGrouping: 'clustered', barGapWidthPct: 90,
    chartColors: [ink.muted, ink.series],
    chartArea: { fill: { color: ink.background } },
    plotArea: { fill: { color: ink.background } },
    showLegend: false, showValue: true, showTitle: false,
    dataLabelFontFace: palette.font, dataLabelFontSize: TYPE.body, dataLabelColor: ink.text,
    dataLabelPosition: 'outEnd', dataLabelFormatCode: '0.0%',
    catAxisLabelFontFace: palette.font, catAxisLabelFontSize: TYPE.label, catAxisLabelColor: ink.text,
    catAxisOrientation: 'maxMin', catAxisLineShow: false, catAxisMajorTickMark: 'none',
    valAxisMinVal: 0, valAxisMaxVal: 1, valAxisMajorUnit: 0.25,
    valAxisLabelFontFace: palette.font, valAxisLabelFontSize: TYPE.source, valAxisLabelColor: ink.muted,
    valAxisLabelFormatCode: '0%', valAxisLineShow: false, valAxisMajorTickMark: 'none',
    valGridLine: { color: ink.border, size: 0.6, style: 'solid' },
  });
  segment(chart, 9.72, 3.21, 0, 2.28, ink.border);
  label(chart, '해석 제목', '정답 수 차이', 9.98, 3.28, 2.54, ink.muted);
  text(chart, '해석', '60개 중 정답은 기존 검색이 46건, 확장 검색이 52건입니다.',
    9.98, 3.75, 2.54, 1.61, { valign: 'top' });

  const example = addSlide('case', '사례 대조', '답변이 달라진 지점은 보존 기간의 예외였다',
    '질문: 기록 보존 기간은 얼마인가요?',
    '가상 규정 §3  /  사례는 차이가 생긴 경로를 설명',
    '두 열은 같은 입력의 응답을 비교합니다. 수치나 근거를 바꿀 때 두 열의 비교 조건도 맞춥니다.');
  const responses = [
    ['기준 범위', '모든 기록은 90일간\n보존됩니다.', '일반 조항만 검색했습니다.', '빠진 조건', '감사 대상 기록의 추가 보존', ink.alert],
    ['확장 범위', '일반 기록은 90일, 감사\n대상 기록은 1년입니다.', '일반 조항과 예외 조항을 검색했습니다.', '확인한 조건', '감사 대상 기록은 1년 보존', ink.series],
  ];
  responses.forEach(([title, answer, explanation, finding, detail, color], i) => {
    const x = LEFT + i * 6.07;
    const w = 5.82;
    rule(example, x, 2.73, w);
    label(example, `${title} 라벨`, title, x, 2.99, w, ink.muted);
    text(example, `${title} 답변`, answer, x, 3.38, w, 0.76,
      { fontSize: TYPE.caption, bold: true, color: ink.heading });
    text(example, `${title} 해석`, explanation, x, 4.44, w, 0.27,
      { fontSize: TYPE.label, color: ink.muted });
    rule(example, x, 5.02, w);
    label(example, `${title} 관찰`, finding, x, 5.21, w, color);
    text(example, `${title} 관찰 세부`, detail, x, 5.59, w, 0.34, { fontSize: TYPE.body });
  });

  const close = addSlide('close', '다음 평가', '예외 조항이 있는 질문을 따로 평가한다',
    '검색 범위를 넓혔을 때 응답 시간과 비용이 얼마나 달라지는지도 측정합니다.',
    '가상 평가  /  같은 질문 60개에 두 검색 방식을 적용',
    '후속 과제는 실제 책임자와 검증 조건을 정했을 때 회의 자료에 추가합니다.');
  caption(close, '검토 요약 제목', '이번 평가', LEFT, 2.67, 5.63);
  const outcomes = [
    ['관측', '같은 60개 질문에서 정답이 6건 늘었습니다.'],
    ['한계', '응답 시간과 검색 비용은 측정하지 않았습니다.'],
  ];
  outcomes.forEach(([status, detail], i) => {
    const y = 3.10 + i * 1.27;
    rule(close, LEFT, y, 5.63);
    label(close, `정리 ${status}`, status, LEFT, y + 0.16, 1.12);
    text(close, `정리 ${status} 세부`, detail, LEFT, y + 0.52, 5.63, 0.4, { fontSize: TYPE.body });
  });
  segment(close, 6.84, 2.67, 0, 3.21, ink.border);
  caption(close, '후속 계획 제목', '다음 평가', 7.12, 2.67, 5.2);
  ['예외 유형별로 질문을 나눠 정답률을 다시 비교합니다.',
    '응답 지연과 검색 비용을 같은 설정에서 측정합니다.'].forEach((action, i) => {
    const y = 3.10 + i * 1.27;
    rule(close, 7.12, y, 5.16);
    label(close, `조치 번호 ${i + 1}`, String(i + 1).padStart(2, '0'), 7.12, y + 0.23, 0.48, ink.series);
    text(close, `조치 ${i + 1}`, action, 7.68, y + 0.12, 4.58, 0.64, { fontSize: TYPE.body });
  });

  const galleryChart = {
    x: LEFT, y: 2.94, w: 8.64, h: 3.46,
    chartArea: { fill: { color: ink.background } },
    plotArea: { fill: { color: ink.background } },
    showTitle: false,
    catAxisLabelFontFace: palette.font, catAxisLabelFontSize: TYPE.label, catAxisLabelColor: ink.text,
    catAxisLineShow: false, catAxisMajorTickMark: 'none',
    valAxisLabelFontFace: palette.font, valAxisLabelFontSize: TYPE.source, valAxisLabelColor: ink.muted,
    valAxisLineShow: false, valAxisMajorTickMark: 'none',
    valGridLine: { color: ink.border, size: 0.6, style: 'solid' },
    dataLabelFontFace: palette.font, dataLabelColor: ink.text, dataLabelFontSize: TYPE.body,
    legendFontFace: palette.font, legendColor: ink.text, legendFontSize: TYPE.label, legendPos: 'b',
  };
  const chartNote = (slide, kind, statement) => {
    segment(slide, 9.64, 3.20, 0, 2.60, ink.border);
    label(slide, '차트 해석', kind, 9.92, 3.33, 2.54, ink.muted);
    text(slide, '차트 해석 세부', statement, 9.92, 3.78, 2.54, 1.65,
      { fontSize: TYPE.body, color: ink.text, valign: 'top' });
  };

  const trend = addSlide('trend', '별첨 · 월별 추세', '6월 p95 응답 시간이 265 ms로 낮아졌다',
    '같은 부하를 적용한 월별 평가입니다. 3월에는 410 ms까지 올랐습니다.',
    '출처  /  가상 월별 부하 평가 · 조건 고정 · 단위 ms',
    '시계열 예시입니다. 시점 간 간격은 같고, 전체 기간과 중간의 반등을 함께 보여 줍니다.');
  caption(trend, '그림 제목', '월별 p95 응답 시간 (ms)', LEFT, 2.59, 8.02);
  trend.addChart(pptx.ChartType.line, [{
    name: 'p95 응답 시간',
    labels: ['1월', '2월', '3월', '4월', '5월', '6월'],
    values: [390, 350, 410, 320, 300, 265],
  }], {
    ...galleryChart, objectName: '월별 p95 응답 시간', chartColors: [ink.series],
    lineSize: 2.3, lineDataSymbol: 'circle', lineDataSymbolSize: 5,
    showLegend: false, showValue: true, dataLabelPosition: 't', dataLabelFormatCode: '0',
    valAxisMinVal: 0, valAxisMaxVal: 500, valAxisMajorUnit: 100, valAxisLabelFormatCode: '0',
  });
  chartNote(trend, '해석', '1월 390 ms에서 6월 265 ms로 줄었습니다. 월별 변동의 원인은 이 측정에서 확인하지 않았습니다.');

  const categories = ['단일 문서', '복수 문서', '예외 조건'];
  const grouped = addSlide('grouped', '별첨 · 유형별 비교', '정답률 차이는 예외 조건에서 가장 컸다',
    '질문 유형마다 같은 가상 질문 100개를 두 검색 방식에 적용했습니다.',
    '출처  /  가상 검증 집계 · 유형별 질문 100개 · 같은 채점 기준',
    '묶은 막대 예시입니다. 모든 유형의 축과 분모가 같고 순서와 색으로 두 방식을 구분합니다.');
  caption(grouped, '그림 제목', '질문 유형별 정답률 (%)', LEFT, 2.59, 8.02);
  grouped.addChart(pptx.ChartType.bar, [
    { name: '기준 범위', labels: categories, values: [.84, .72, .63] },
    { name: '확장 범위', labels: categories, values: [.90, .85, .79] },
  ], {
    ...galleryChart, objectName: '질문 유형별 정답률', chartColors: [ink.muted, ink.series],
    barDir: 'col', barGrouping: 'clustered', barGapWidthPct: 70,
    showLegend: true, showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0%',
    valAxisMinVal: 0, valAxisMaxVal: 1, valAxisMajorUnit: 0.25, valAxisLabelFormatCode: '0%',
  });
  chartNote(grouped, '예외 조건', '63%에서 79%로 16%p 차이가 났습니다. 단일 문서의 차이는 6%p였습니다.');

  const batches = ['기준 범위', '확장 범위'];
  const composition = addSlide('composition', '별첨 · 결과 구성비', '근거까지 맞힌 응답의 비중이 78%로 늘었다',
    '두 방식에 같은 가상 질문 100개를 적용하고 결과를 세 유형으로 나눴습니다.',
    '출처  /  가상 응답 검토 · 방식별 질문 100개 · 각 막대의 합계 100%',
    '100% 누적 막대 예시입니다. 비교별 분모와 구성요소의 정의가 같을 때 사용합니다.');
  caption(composition, '그림 제목', '방식별 응답 결과 구성비 (%)', LEFT, 2.59, 8.02);
  composition.addChart(pptx.ChartType.bar, [
    { name: '답변·근거 일치', labels: batches, values: [.66, .78] },
    { name: '답변만 일치', labels: batches, values: [.22, .15] },
    { name: '답변 불일치', labels: batches, values: [.12, .07] },
  ], {
    ...galleryChart, objectName: '방식별 응답 결과 구성비', chartColors: [ink.series, ink.muted, ink.border],
    barDir: 'bar', barGrouping: 'percentStacked', barOverlapPct: 100, barGapWidthPct: 95,
    showLegend: true, showValue: false, catAxisOrientation: 'maxMin',
    valAxisMinVal: 0, valAxisMaxVal: 1, valAxisMajorUnit: 0.25, valAxisLabelFormatCode: '0%',
  });
  chartNote(composition, '확장 범위의 구성', '답변과 근거 일치 78%\n답변만 일치 15%\n답변 불일치 7%');

  const fileName = path.join(__dirname, `${name}-draft.pptx`);
  await writeWithTheme(pptx, fileName, name, themeColors(palette));
  return fileName;
}

async function main() {
  for (const name of ['light', 'dark', 'warm']) console.log(await buildStarter(name, palettes[name]));
}

main().catch((error) => { console.error(error); process.exitCode = 1; });
