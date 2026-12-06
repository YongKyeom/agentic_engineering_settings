# Architecture

이 문서는 프로젝트의 실제 시스템 아키텍처를 기록하는 템플릿입니다. 현재 프로젝트에 대한 구현 사실은 아직 작성되지 않았습니다. 초기화할 때 실제 코드·설정·계약과 요구사항에 맞게 채웁니다. 미구현 설계나 확인하지 못한 내용은 실제 동작과 구분합니다.

## Overview

시스템의 목적, 범위 및 주요 진입점을 설명합니다.

## System Context and Interfaces

시스템 경계, 주요 API/CLI 또는 이벤트 진입점, 외부 연동과 계약을 설명합니다.

## Components

내부 주요 컴포넌트의 책임과 의존 관계를 설명합니다. ASCII 또는 Mermaid 등 필요한 표현 형식을 선택합니다.

## Runtime and Data Flow

대표 요청이나 작업의 전체 실행·데이터 흐름, 필요한 상태 소유권 및 예외 경계를 설명합니다.

## Related Documents

상세 설계는 복잡한 서브시스템에 독립적인 문서가 필요할 때만 `architecture/`에 작성하고 연결합니다. 문서가 존재하지 않는 링크는 추가하지 않습니다. 배포, 보안, 상태 등 별도 설명이 필요한 관점은 위 섹션을 확장하거나 추가합니다.

- [Agentic Engineering](agentic-engineering.md#architecture-and-design-rules): 개발·설계 원칙.
- [ADR](decisions/README.md): 장기 기술 결정과 근거.
