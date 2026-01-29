# PortalWatcher 사용 설명서

Playwright 기반의 웹 변경 감지 프로그램인 PortalWatcher입니다.

## 실행 방법

1. **터미널에서 실행**:
   VSCode 터미널에서 다음 명령어를 입력하세요.
   ```powershell
   python main.py
   ```

2. **사용 순서**:
   1. **Open Browser (Login Manually)** 버튼을 클릭합니다.
      - 크롬 브라우저가 실행됩니다.
      - **주의**: 이 브라우저 창에서 모니터링하려는 내부망 사이트에 **직접 로그인**하고, **감시하려는 페이지로 이동**해주세요.
   2. **Settings 입력**:
      - **CSS Selector**: 감시하고 싶은 요소를 우클릭 -> 검사 -> Copy Selector 등을 통해 CSS 선택자를 알아내어 입력합니다.
        - 예: 게시판의 첫 번째 글 제목이 `td.title > a` 라면 이를 입력.
      - **Target Keyword**: 새 글이 올라왔을 때 포함될 것으로 예상되는 단어를 입력합니다.
      - **Search Scope**: 
         - **Self**: 선택한 요소의 텍스트만 확인.
         - **Child**: 선택한 요소 하위의 모든 텍스트 확인 (일반적으로 가장 안전).
         - **Sibling**: 선택한 요소의 다음 형제 요소 텍스트 확인.
   3. **Watch (Start)** 버튼 클릭:
      - 30초마다 페이지가 새로고침되며 검사가 진행됩니다.
      - 상태바(Status)에 현재 상황이 표시됩니다.
   4. **알림**:
      - 키워드가 발생하면 "ALERT" 팝업창이 뜹니다.

## 문제 해결
- **브라우저가 안 떠요**: `playwright install chromium` 명령어가 정상적으로 완료되었는지 확인해주세요.
- **Selector를 모르겠어요**: 크롬 개발자 도구(F12)를 열고 원하는 요소 위에서 `우클릭 > Copy > Copy selector`를 사용하세요.

## 파일 구성
- `main.py`: 실행 파일
- `gui_app.py`: GUI 및 메인 로직
- `browser_handler.py`: 브라우저 자동화 모듈
