import streamlit as st
import requests

# Configuração da página web
st.set_page_config(page_title="Monitor P2P - ZAR/USDT", page_icon="📊", layout="wide")

# Título principal do site
st.title("📊 Monitor de Preços P2P: Binance (ZAR ➔ USDT)")
st.subheader("Acompanhe as melhores cotações de compradores e vendedores em tempo real.")

# Função para buscar dados da Binance
def obter_dados_p2p(tipo_operacao):
    url = "https://p2p.binance.com/bapi/c2c/v2/friendly/c2c/adv/search"
    payload = {
        "fiat": "ZAR",
        "page": 1,
        "rows": 20,         # Alterado de 5 para 20 anúncios!
        "tradeType": tipo_operacao,
        "asset": "USDT",
        "countries": [],
        "proMerchantAds": False,
        "shieldMerchantAds": False,
        "publisherType": None
    }
    try:
        resposta = requests.post(url, json=payload)
        return resposta.json().get('data', [])
    except Exception as e:
        st.error(f"Erro ao conectar com a Binance: {e}")
        return []

# Botão para atualizar
if st.button("🔄 Atualizar Preços Agora", type="primary"):
    st.rerun()

st.markdown("---")

# Layout de Colunas
col1, col2 = st.columns(2)

# Coluna 1: Compradores
with col1:
    st.header("🟢 Melhores Compradores (Top 20)")
    st.caption("Preços que os usuários estão pagando para obter USDT")
    
    dados_compra = obter_dados_p2p("BUY")
    if dados_compra:
        for i, anuncio in enumerate(dados_compra, 1):
            adv = anuncio['adv']
            user = anuncio['advertiser']
            with st.container(border=True):
                st.markdown(f"**#{i} Anunciante:** `{user['nickName']}`")
                st.markdown(f"### **{adv['price']} ZAR**")
                st.text(f"Limites: {adv['minSingleTransAmount']} - {adv['maxSingleTransAmount']} ZAR")
    else:
        st.warning("Nenhum dado encontrado.")

# Coluna 2: Vendedores
with col2:
    st.header("🔴 Melhores Vendedores (Top 20)")
    st.caption("Preços pelos quais os usuários estão vendendo seus USDT")
    
    dados_venda = obter_dados_p2p("SELL")
    if dados_venda:
        for i, anuncio in enumerate(dados_venda, 1):
            adv = anuncio['adv']
            user = anuncio['advertiser']
            with st.container(border=True):
                st.markdown(f"**#{i} Anunciante:** `{user['nickName']}`")
                st.markdown(f"### **{adv['price']} ZAR**")
                st.text(f"Limites: {adv['minSingleTransAmount']} - {adv['maxSingleTransAmount']} ZAR")
    else:
        st.warning("Nenhum dado encontrado.")

st.markdown("---")
st.caption("Dados obtidos diretamente da API pública da Binance.")