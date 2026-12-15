# 하이원 시그니처 미디어 공연 — 설치·운영 안내

누구나 볼 수 있는 공개 아카이브 사이트입니다. 한 페이지에 6개 구역이 있습니다.

1. 작품 아카이브 (WORKS): 작품 카드를 누르면 아래에 줄거리, 공연 기간, 공연 시간, 카드뉴스·현장 사진 버튼이 열림
2. 현장 사진 (PHOTO): 대표 사진 모자이크와 '전체 사진 보기' 갤러리 (시즌 공연, 포토타임, 작품별)
3. 공연 홍보영상 (PROMOTION FILM): 검은 띠 위에서 옆으로 넘겨 보는 영상 슬라이드. 개수 제한 없음
4. 메이킹 필름 (BEHIND THE SCENES): 시즌별 메이킹 영상 (2편이면 나란히, 1편이면 넓게)
5. 카드뉴스 (CARD NEWS): 작품별 카드뉴스를 눌러 한 장씩 넘겨 봄
6. 오시는 길 · 문의 (LOCATION): 공연장, 주소, 지도 바로가기, 문의처, 하이원 공식 SNS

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
├─ promo/                    ★ 공연 홍보영상 (영상 1편 = 폴더 1개, 앞 숫자 = 표시 순서)
│   ├─ 1_대표 영상/            info.txt (제목, 영상), thumb.jpg, video.mp4
│   └─ 2_티저/
├─ making/                   ★ 메이킹 필름 (시즌 1개 = 폴더 1개)
│   ├─ 1_2026 하반기/          info.txt (제목, 시즌, 설명), poster.jpg, video.mp4
│   └─ 2_2026 상반기/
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
- 첫 번째 폴더가 '대표 영상'으로 맨 앞에 나옵니다.
- `promo/` 폴더가 없으면 작품별 영상을 대신 보여 줍니다.

### making/…/info.txt (메이킹 필름, 시즌별)
```
제목: Behind the Scenes
시즌: 2026 하반기
영상: https://youtu.be/XXXXXXXXXXX
```
- 카드에는 `시즌`이 제목으로, 그 시즌 작품 이름이 아랫줄로 나옵니다.
- `making/` 바로 아래에 info.txt·poster.jpg·video.mp4 를 두는 예전 방식도 그대로 읽습니다 (1편).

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
`works/`, `phototime/`, `making/` 안의 샘플과 `keyvisual.jpg`를 실제 자료로 바꿉니다.
그다음 `thumbs/`, `web/`, `data/` 폴더를 비우고 스크립트를 실행하세요.
