import streamlit as st


def popup(
    key,
    title,
    body,
    width=450,
):

    st.markdown(f"""
    <style>

    .popup-overlay {{
        position: fixed;
        inset: 0;
        background: rgba(0,0,0,.55);
        z-index: 999998;
    }}

    .popup-box-{key} {{
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%,-50%);
        width: {width}px;
        background: #1f1f1f;
        border-radius: 12px;
        padding: 20px;
        z-index: 999999;
        box-shadow: 0 10px 30px rgba(0,0,0,.5);
    }}

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="popup-overlay"></div>',
        unsafe_allow_html=True
    )

    container = st.container()

    with container:

        st.markdown(
            f'<div class="popup-box-{key}">',
            unsafe_allow_html=True
        )

        st.subheader(title)

        result = body()

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

    return result