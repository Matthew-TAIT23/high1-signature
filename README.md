# 하이원 시그니처 미디어 공연 — 설치·운영 안내

누구나 볼 수 있는 공개 아카이브 사이트입니다. 한 페이지에 5개 구역이 있습니다.

1. 작품 아카이브 (WORKS): 포스터 카드 4장(모바일은 옆으로 넘기는 캐러셀). 누르면 상세 창(줄거리, 공연 기간·시간, 장면 사진, 공연 영상·카드뉴스·현장 사진 버튼)
2. 공연 영상 (PERFORMANCE FILM): 큰 영상 1개 + '영상 목록'(최근 4편). '전체 / 공연 영상 / 홍보 영상' 탭과 '날짜 선택'으로 지난 영상을 찾음
3. 현장 사진 (PHOTO): 대표 사진 모자이크와 '전체 사진 보기' 갤러리 (시즌 공연, 포토타임, 작품별)
4. 카드뉴스 (CARD NEWS): 작품별 카드뉴스를 눌러 한 장씩 넘겨 봄
5. 오시는 길 · 문의 (LOCATION): 공연장 카드와 문의 카드 2장

오른쪽 위 버튼으로 라이트/다크 모드를 바꿀 수 있습니다 (처음에는 기기 설정을 따름).

데이터베이스가 필요 없습니다. **폴더에 파일을 넣고 스크립트를 실행하면** 사이트에 반영됩니다.

## 1. 폴더 구조

```
signature/
├─ index.html                사이트 화면
├─ site.txt                  ★ 타이틀, 시즌, 소개, 공연장, 주소, 공연 시간, 문의처
├─ keyvisual.jpg             ★ 2026 키비주얼 (가로형, 2400px 이상 권장)
├─ works/                    ★ 작품 4편
│   ├─ 1_세레나의 모험/
│   │    ├─ info.txt         제목, 시즌, 소개(한 줄), 영상(유튜브 주소)
│   │    ├─ thumb.jpg        (선택) 썸네일. 없으면 유튜브 썸네일을 자동으로 받음
│   │    ├─ video.mp4        (유튜브를 쓰지 않을 때만)
│   │    ├─ photos/          시즌 공연 현장 사진
│   │    └─ cardnews/        카드뉴스 (01.jpg, 02.jpg … 순서대로)
│   ├─ 2_FRIENDS/
│   ├─ 3_조선의 비트/
│   └─ 4_사이버 비트/
├─ photos/                   ★ 공연 현장 사진 (작품 구분 없이, 파일 이름 순서대로)
├─ phototime/                ★ 포토타임 사진
├─ videos/                   ★ 날짜별 공연 영상 (영상 1편 = 폴더 1개)
├─ promo/                    ★ 공연 홍보영상 (영상 1편 = 폴더 1개, 앞 숫자 = 표시 순서)
│   ├─ 1_대표 영상/            info.txt (제목, 영상), thumb.jpg, video.mp4
│   └─ 2_티저/
├─ assets/high1-logo.svg     하이원 로고 (상단·하단)
├─ fonts/                    Pretendard 서체 (사이트에 포함, 외부 연결 불필요)
├─ data/ thumbs/ web/        자동 생성 (손대지 않음)
└─ tools/build_archive.py    반영 스크립트
```

### works/…/info.txt
```
제목: 세레나의 모험
시즌: 2026 상반기
소개: 포털 문을 지나 펼쳐지는 소녀 세레나의 미디어 판타지
영상: https://youtu.be/XXXXXXXXXXX
장소: 그랜드호텔 카지노 로비
```
- `시즌`은 영상 카드 라벨에 쓰이고, 카드뉴스를 묶는 기준이 됩니다 (`2026 상반기`, `2026 하반기`).
- `영상:`을 비워 두면 폴더 안의 mp4 파일을 재생합니다.

### promo/…/info.txt (공연 홍보영상)
```
제목: 2026 시그니처 미디어 공연 하이라이트
영상: https://youtu.be/XXXXXXXXXXX
```
- '공연 영상' 구역에는 작품 폴더의 영상(공연 영상)과 promo 폴더의 영상(홍보영상)이 시즌 최신순으로 함께 나옵니다.
- 영상 파일이 없는 홍보영상은 표지만 보이고 '영상 준비 중'으로 표시됩니다.

### videos/…/info.txt (날짜별 공연 영상 — 영상이 많을 때)
```
제목: 조선의 비트
작품: 조선의 비트
구분: 공연          (홍보영상이면 '홍보')
시즌: 2026 하반기
날짜: 2026-12-18
시간: 20:00
길이: 05:12
영상: https://youtu.be/XXXXXXXXXXX   (비워 두면 폴더 안 video.mp4)
```
- 영상 1편 = 폴더 1개 (`videos/2026-12-18_2000/` 처럼 날짜로 이름 지으면 관리가 쉽습니다). `poster.jpg`를 넣으면 썸네일로 씁니다.
- '영상 목록'에는 날짜가 최신인 4편이 나오고, 지난 영상은 '날짜 선택'에서 고릅니다.
- `날짜:`를 비워 두면 영상 파일의 수정 날짜를, `길이:`를 비워 두면 mp4 파일에 담긴 길이를 자동으로 씁니다. 공연 날짜와 파일 날짜가 다를 수 있으니 날짜는 적어 두는 것을 권장합니다.
- works/·promo/ 의 info.txt 에도 `날짜:`, `길이:` 를 적을 수 있습니다.

### site.txt (현재 값)
```
사이트명: 하이원 시그니처 미디어 공연
시즌: 2026
소개: LED 월에서 펼쳐지는 화려한 미디어와 음악, 무용이 어우러진 융복합 퍼포먼스. 매일 저녁 그랜드호텔 카지노 입구에서 무료로 만나 보세요.
키비주얼: keyvisual.jpg
공연장: 하이원 그랜드호텔 컨벤션타워
상세위치: 4층 카지노 입구 LED 월
주소: 강원특별자치도 정선군 사북읍 하이원길 265
공연시간: 매일 오후 8시
운영기간: 2026. 2. 2 ~ 12. 31
관람료: 무료
문의부서: 관광콘텐츠홍보팀
전화: 1588-7789
이메일:
지도검색어: 하이원 그랜드호텔 컨벤션타워
원본받기: 허용
인스타그램: https://www.instagram.com/high1_resort
유튜브: https://www.youtube.com/user/highonestory
페이스북: https://www.facebook.com/high1forcs
블로그: https://blog.naver.com/high1blog
홈페이지: https://www.high1.com
```

## 2. 서버에 설치

### Synology NAS
1. 패키지 센터에서 **Web Station**과 **Python 3**를 설치합니다.
2. `web` 공유 폴더에 이 폴더를 통째로 복사합니다.
3. SSH로 한 번 실행합니다: `python3 -m pip install --user pillow`
4. 제어판 → 작업 스케줄러 → 예약된 작업 → 사용자 정의 스크립트 (10분 간격)
   `python3 /volume1/web/signature/tools/build_archive.py /volume1/web/signature`
5. 제어판 → 보안 → 인증서에서 Let's Encrypt 인증서를 발급하고 외부 주소를 연결합니다.

### 일반 서버(nginx)
```nginx
server {
    listen 443 ssl http2;
    server_name signature.회사도메인.com;
    root /srv/signature;
    index index.html;
    location ~ ^/(tools/|site\.txt) { deny all; }
    location ~ /info\.txt$ { deny all; }
    location ~ /\.  { deny all; }
    location ~* \.(jpg|jpeg|png|webp|mp4|woff2)$ { expires 30d; }
    location = /data/archive.json { expires -1; }
}
```
크론 등록: `*/10 * * * * python3 /srv/signature/tools/build_archive.py /srv/signature`

## 3. 공개 전 체크리스트
- [ ] HTTPS 적용, http는 https로 넘김
- [ ] 외부에는 80/443 포트만 개방 (NAS 관리 포트 5000/5001은 열지 않음)
- [ ] `tools/`, `site.txt`, `info.txt`는 웹에서 막기
- [ ] 초상권: 포토타임 사진 속 관객 얼굴 공개 동의 확인
- [ ] 영상은 유튜브 권장 (회사 회선 부담을 줄임)
- [ ] 발주처와 로고·키비주얼 사용 범위 확인

## 4. 처음 시작할 때
`works/`, `phototime/` 안의 샘플과 `keyvisual.jpg`를 실제 자료로 바꿉니다.
그다음 `thumbs/`, `web/`, `data/` 폴더를 비우고 스크립트를 실행하세요.
