# Pose-Estimation

사진이나 영상 속 사람의 자세를 보고 골격을 추정하는 프로젝트입니다.

<img src="examples/demo.svg" alt="한 팔을 든 사람의 골격" width="260">

위 그림은 사진에서 찾은 결과가 아니라, 만들어 둔 정답 좌표로 전체 흐름을 확인한 예시입니다.

## 현재 상태

| 부분 | 상태 |
|---|---|
| 관절과 뼈대 정의, 관절 각도 | 있음 |
| 히트맵에서 관절 위치 읽기 | 있음 |
| 정확도 재기(OKS, PCK) | 있음 |
| 영상 떨림 줄이기 | 있음 |
| 골격 그림(SVG) | 있음 |
| **사진에서 히트맵을 만드는 모델** | **아직 없음** |

## 실행

Python 3.10 이상이면 되고, 따로 설치할 것은 없습니다.

```bash
python examples/demo.py                 # 예시 골격 그리기
python -m unittest discover -s tests    # 테스트
```

## 구조

```
Pose-Estimation/
├── docs/
│   ├── concept.md      # 무엇을 만들지, 어떤 방식으로 할지
│   ├── theory.md       # 히트맵, 정확도, 떨림 줄이기의 원리
│   └── roadmap.md      # 만드는 순서와 완료 기준
├── src/pose/
│   ├── skeleton.py     # 관절 17개, 뼈대, 각도
│   ├── heatmap.py      # 히트맵 만들기와 읽기
│   ├── metrics.py      # OKS, PCK
│   ├── smooth.py       # One Euro 필터
│   └── draw.py         # SVG 그리기
├── examples/demo.py
└── tests/
```
