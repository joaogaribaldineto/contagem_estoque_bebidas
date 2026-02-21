import streamlit as st

st.set_page_config(page_title="Contagem Yê", layout="centered")

st.title("📦 Contagem Semanal - Bebidas")
st.write("Selecione o setor para iniciar a contagem:")

# Substitua pelos links reais
links = {
    "ADEGA 1": "https://docs.google.com/forms/d/e/1FAIpQLSepI-2y2jy_HzPP-QHveL-cLO-Z52N4KhpFw_08737O8kt9fw/viewform?usp=dialog",
    "ADEGA 2": "https://docs.google.com/forms/d/e/1FAIpQLSdH2OMt4jIPokMZLnUabX5e_CUvrn6mmHqofjmjb2eMgE4GYw/viewform?usp=dialog",
    "GELADEIRA COCA": "https://docs.google.com/forms/d/e/1FAIpQLSckgtA50T1l5ai8aFQJ51l-O0IJp8E2oQMxbJN1VFLmbfimqw/viewform?usp=dialog",
    "GELADEIRA HEINEKEN": "https://docs.google.com/forms/d/e/1FAIpQLSclNxI5XYzhhZCJXH7akUyvGX0GSuhuTlngMZqsdHDlo0sl5A/viewform?usp=dialog",
    "GELADEIRA BUDWEISER": "https://docs.google.com/forms/d/e/1FAIpQLSfWxPGzJv6BZDmaX7poG0_q44gnjU3wjTKryFL3G1x4xCHzdw/viewform?usp=dialog",
    "ESTOQUE BEBIDAS": "https://docs.google.com/forms/d/e/1FAIpQLSfaH8-TMcMcXjewXcxewle7jI-TAtGoB7NH0lq8fxrqkIC3oQ/viewform?usp=dialog",
    "COPA": "https://docs.google.com/forms/d/e/1FAIpQLSdVWXT6KdecTXvdyDXxbAhBB-NAkkihml19osD-7OJHruJQ7g/viewform?usp=dialog",
}

for nome, link in links.items():
    st.markdown(
        f"""
        <a href="{link}" target="_blank">
            <button style="
                width:100%;
                height:60px;
                font-size:18px;
                margin-bottom:10px;
                cursor:pointer;
            ">
                {nome}
            </button>
        </a>
        """,
        unsafe_allow_html=True
    )