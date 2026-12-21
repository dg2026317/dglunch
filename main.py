# -*- coding: utf-8 -*-
# 두근두근 급식실 - 스트림릿(stlite) 앱
# GitHub Pages에서 stlite로 실행할 수 있도록 표준 스트림릿 기능만 사용했어요.

import streamlit as st

# ------------------------------------------------------------
# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
# ------------------------------------------------------------
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# ------------------------------------------------------------
# 2. 제목과 날짜 보여 주기
# ------------------------------------------------------------
st.title("두근두근 급식실")
st.subheader("12월 21일(월) 점심 메뉴")

# ------------------------------------------------------------
# 3. 오늘의 메뉴 목록
# 딕셔너리는 "이름: 값" 짝으로 저장해요.
# 여기서는 "메뉴 이름: 그림 주소" 짝으로 적어 뒀어요.
# 적어 둔 순서대로 화면에 나와요.
# ------------------------------------------------------------
menu_images = {
    "추가밥": "https://greatsong.github.io/screens/meal/d/ffd61b1c73.webp",
    "영양닭죽": "https://greatsong.github.io/screens/meal/d/fd51d3a46a.webp",
    "돈육메추리알조림": "https://greatsong.github.io/screens/meal/d/a83c6acd75.webp",
    "오징어초무침": "https://greatsong.github.io/screens/meal/d/800f37310d.webp",
    "동치미": "https://greatsong.github.io/screens/meal/d/79163127dc.webp",
    "군고구마": "https://greatsong.github.io/screens/meal/d/2a390e876f.webp",
    "흰우유": "https://greatsong.github.io/screens/meal/d/d09169bac5.webp",
}

# 메뉴 이름만 따로 꺼내서 리스트로 만들어 둬요.
menus = list(menu_images.keys())

# ------------------------------------------------------------
# 4. 하트 수 저장하기
# st.session_state는 버튼을 눌러 화면이 다시 그려져도 값을 기억해 주는 상자예요.
# 처음 접속했을 때(hearts가 아직 없을 때)만 메뉴마다 0으로 시작해요.
# ------------------------------------------------------------
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# ------------------------------------------------------------
# 5. 버튼을 눌렀을 때 실행할 함수
# 해당 메뉴의 하트 수를 1 올려요.
# ------------------------------------------------------------
def add_heart(menu_name):
    st.session_state["hearts"][menu_name] += 1


# ------------------------------------------------------------
# 6. 메뉴를 한 줄씩 보여 주기
# 한 줄을 세 칸으로 나눠요: 그림 | 메뉴 이름 | 하트 버튼
# ------------------------------------------------------------
for menu in menus:
    image_col, name_col, button_col = st.columns([1, 3, 2])

    with image_col:
        # 메뉴 그림 (왼쪽). 칸 너비에 맞춰서 보여 줘요.
        st.image(menu_images[menu], use_container_width=True)

    with name_col:
        # 메뉴 이름 (가운데)
        st.markdown(f"### {menu}")

    with button_col:
        # 하트 버튼 (오른쪽). 버튼 글자에 현재 하트 수가 보여요.
        # key는 버튼마다 달라야 해서 메뉴 이름을 넣었어요.
        st.button(
            f"❤️ {st.session_state['hearts'][menu]}",
            key=f"heart_{menu}",
            on_click=add_heart,
            args=(menu,),
        )

# ------------------------------------------------------------
# 7. 아래쪽에 안내 문구 한 줄
# ------------------------------------------------------------
st.caption("마음에 드는 메뉴의 하트 버튼을 눌러 보세요!")
