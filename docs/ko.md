# SciFig Scientific Figure Skill

[English](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.md) · [中文](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.zh.md) · [Français](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.fr.md) · [Español](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.es.md) · [Italiano](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.it.md) · [Deutsch](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.de.md) · [日本語](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ja.md) · [한국어](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ko.md)

Codex, Claude Code 등 SKILL.md를 지원하는 에이전트를 위한 간단한 과학 그림 제작 흐름입니다. 연구 목표를 이해하고 그림을 구성한 뒤 프롬프트를 준비하여 사용 가능한 이미지 도구로 초안을 생성합니다.

에이전트에서 그림 구조와 프롬프트를 준비합니다. 생성에는 에이전트의 이미지 도구나 설정된 이미지 API를 사용하며 이 Skill은 SciFig API를 호출하지 않습니다.

## 에이전트에 설치

에이전트에 이 저장소 설치를 요청하거나 아래 명령을 사용하세요. 설치 후 에이전트를 다시 시작하세요. 명령을 사용할 수 없다면 에이전트가 지원하는 설치 방법을 확인하세요.

```bash
npx -y skills@latest add lilingm963/scifig-ai-scientific-figure-skill --skill scifig-scientific-figure --agent codex --global
```

## Skill 사용

scifig-scientific-figure를 명시적으로 요청하세요. 목적, 화면 비율, 라벨, 원본 자료 제약, 스타일을 제공하세요. 한 번에 그림 하나를 검토하고 원본 값과 단위를 유지하세요. 이미지 도구나 설정된 API가 없다면 프롬프트를 준비한 뒤 SciFig에서 이어가세요.

[세 가지 예제 따라 하기](https://github.com/lilingm963/SciFig-AI/blob/main/examples/https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/README.ko.md)

![SciFig](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/raw/main/assets/examples/sketch-to-figure-workflow.webp)

## 생성 및 내보내기 범위

이 Skill은 프롬프트와 래스터 이미지 초안을 준비합니다. 편집 가능한 SVG나 PPTX를 직접 만들거나 SciFig 계정을 인증하거나 SciFig API를 호출하지 않습니다. 플랫폼 편집과 내보내기는 별도 작업 흐름입니다. 과학적 내용은 직접 검토해야 합니다.

## 세 가지 작업 공간

### Illustration

설명과 참고 자료로 과학 그림를 만들고 제공되는 편집 도구로 결과를 다듬습니다.

### DataChart

표 데이터로 차트를 만들고 표현을 조정합니다. 값, 단위, 축, 범례를 원본 데이터와 대조하세요.

### FlowChart

연구 과정과 구조화된 흐름을 시각화하고 편집기에서 노드와 관계를 조정합니다.

```bash
python3 scripts/build_figure_prompt.py --topic "Synthetic teaching workflow" --flow "input -> check -> review" --ratio 16:9 --keep "Synthetic"
```

[SKILL.md](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/skills/scifig-scientific-figure/SKILL.md)

공유 전에 과학적 의미, 라벨, 출처를 검토하세요. 편집 및 내보내기 옵션은 작업 공간과 작업 흐름에 따라 다르며 튜토리얼에서 구체적인 예를 확인할 수 있습니다.

## 공개 리소스

- [SciFig](https://scifig.ai/ko/?ref=github-skill)
- [포스터 및 프레젠테이션 템플릿](https://github.com/scifig-ai/scientific-poster-and-presentation-templates)
- [공식 미디어 라이브러리](https://github.com/lilingm963/SciFig-AI/blob/main/docs/media-library.ko.md)
- [GitHub](https://github.com/lilingm963/SciFig-AI)

## 라이선스 및 사용

Skill 코드와 문서는 MIT 라이선스를 따릅니다. SciFig 자료와 템플릿에는 각각의 사용 약관이 유지되며 Skill의 MIT 라이선스는 해당 리소스에 적용되지 않습니다.

[MIT](https://github.com/lilingm963/scifig-ai-scientific-figure-skill/blob/main/LICENSE)

## 코드와 AI 어시스턴트로 SciFig 사용하기

공개 API와 원격 MCP 서버를 통해 과학 그림, 데이터 차트, 순서도 작업 공간을 연구 워크플로에 연결하세요. 동일한 SciFig 계정과 크레딧 잔액으로 생성, 편집, 내보내기를 할 수 있습니다. 공식 플러그인에서는 크레딧을 쓰지 않고 연결을 확인할 수 있습니다. 과학 그림 제작, 특정 버전 편집, 데이터 시각화, 순서도 작성, 파일 내보내기, 기존 결과 불러오기도 지원합니다. 스케치, 사진 또는 PDF로 그림을 만들거나 기존 그림을 개선하고, Excel에서 원하는 시트를 골라 그래프를 그릴 수도 있습니다. 연결별로 하루 크레딧 사용 한도를 설정할 수 있습니다. 그림에 편집기 링크가 있으면 링크를 열고 프로젝트에 추가할 버전을 확인하세요.

- [공식 플러그인 살펴보기](https://github.com/lilingm963/scifig-plugins)
- [API 및 MCP 개요](https://scifig.ai/ko/developers)
- [MCP 설치 가이드](https://scifig.ai/ko/developers/mcp/install.md)
- [API 참조 문서](https://scifig.ai/ko/docs/api)
