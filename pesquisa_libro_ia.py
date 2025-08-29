# -*- coding: utf-8 -*-
"""
Pesquisa Libro IA — Hub Central (Streamlit)
Autor: Você
Descrição: Centraliza o acesso a três sistemas existentes por meio de botões com visual profissional.

Como configurar URLs:
- Preferência 1: st.secrets (arquivo .streamlit/secrets.toml)
    [urls]
    envio = "https://seu-dominio.com/envio"
    correcao = "https://seu-dominio.com/correcao"
    levenshtein = "https://seu-dominio.com/levenshtein"

- Preferência 2: Variáveis de ambiente (.env)
    PESQUISA_LIBRO_ENVIO_URL=...
    PESQUISA_LIBRO_CORRECAO_URL=...
    PESQUISA_LIBRO_LEVENSHTEIN_URL=...
"""

import os
from urllib.parse import urlparse

import streamlit as st

# Carrega .env automaticamente se disponível (opcional)
try:
    from dotenv import load_dotenv  # type: ignore
    load_dotenv()
except Exception:
    pass

# ============================ Utilidades ============================
def get_url_from_secrets_or_env(key: str, env_key: str) -> str:
    """
    Tenta buscar em st.secrets['urls'][key]. Se não existir, usa variável de ambiente env_key.
    Retorna string ("" se não configurado).
    """
    # 1) st.secrets
    try:
        if "urls" in st.secrets and key in st.secrets["urls"]:
            return str(st.secrets["urls"][key]).strip()
    except Exception:
        pass

    # 2) Variável de ambiente
    val = os.getenv(env_key, "").strip()
    return val


def is_valid_url(url: str) -> bool:
    if not url:
        return False
    try:
        parsed = urlparse(url)
        return parsed.scheme in ("http", "https") and bool(parsed.netloc)
    except Exception:
        return False


def status_badge(ok: bool) -> str:
    return f":green[**Pronto**]" if ok else f":orange[**Não configurado**]"


def link_button(label: str, url: str, key: str | None = None, disabled: bool = False):
    """
    Cria um botão que abre um link.
    - Em versões novas: usa st.link_button (sem key, pois algumas versões não suportam).
    - Fallback: link em Markdown ou st.button desabilitado.
    """
    if disabled:
        # Botão visual desabilitado (sem link)
        st.button(label, key=(f"{key}_disabled" if key else None), disabled=True)
        return

    # Preferir link_button quando existir
    if hasattr(st, "link_button"):
        try:
            # Não passar 'key' para evitar TypeError em versões que não aceitam
            st.link_button(label, url, disabled=False)
        except TypeError:
            # Fallback quando assinatura não aceita args adicionais
            st.markdown(f"[{label}]({url})", unsafe_allow_html=True)
    else:
        # Fallback para versões sem link_button
        st.markdown(f"[{label}]({url})", unsafe_allow_html=True)


# ============================ Estilo ============================
st.set_page_config(
    page_title="Pesquisa Libro IA — Hub",
    page_icon="📚",
    layout="wide"
)

CUSTOM_CSS = """
<style>
/* Fonte e suavização */
html, body, [class*="css"]  { font-family: 'Inter', system-ui, -apple-system, Segoe UI, Roboto, Ubuntu, Cantarell, 'Helvetica Neue', Arial, 'Noto Sans', 'Apple Color Emoji', 'Segoe UI Emoji'; }

/* Cabeçalho */
.header {
  background: linear-gradient(135deg, #4c6fff 0%, #8f9ff9 100%);
  color: white;
  padding: 28px 24px;
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(76,111,255,.25);
}
.header h1 { margin: 0; font-size: 34px; line-height: 1.15; }
.header p { margin: 6px 0 0; opacity: .95; font-size: 16px; }

/* Cards */
.card {
  border-radius: 16px;
  padding: 20px;
  background: white;
  border: 1px solid rgba(0,0,0,.06);
  box-shadow: 0 8px 24px rgba(0,0,0,.04);
}
.card h3 { margin-top: 0; }
.card small { color: #666; }

/* Rodapé suave */
.footer {
  color: #6b7280;
  font-size: 13px;
  padding-top: 8px;
  border-top: 1px solid rgba(0,0,0,.06);
}
.badge {
  display: inline-block;
  padding: 3px 10px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 600;
  background: #eef2ff;
  color: #3730a3;
  border: 1px solid #dbeafe;
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ============================ Cabeçalho ============================
st.markdown(
    """
<div class="header">
  <h1>📚 Pesquisa <b>Libro IA</b></h1>
  <p>Hub central para acessar, em poucos cliques, os sistemas de <b>Envio de Redações</b>, 
  <b>Submissão de Correções</b> e <b>Similaridade de Levenshtein</b>.</p>
</div>
""",
    unsafe_allow_html=True
)

#st.caption("Dica: configure as URLs via `st.secrets` ou `.env` para um fluxo pronto para uso em produção.")

# ============================ URLs (Config) ============================
url_envio        = get_url_from_secrets_or_env("envio",       "PESQUISA_LIBRO_ENVIO_URL")
url_correcao     = get_url_from_secrets_or_env("correcao",    "PESQUISA_LIBRO_CORRECAO_URL")
url_levenshtein  = get_url_from_secrets_or_env("levenshtein", "PESQUISA_LIBRO_LEVENSHTEIN_URL")

# Permite override apenas na sessão atual (útil em homologação)
#with st.expander("⚙️ Configurações rápidas (somente nesta sessão)"):
#    st.write("Defina/ajuste as URLs temporariamente para testes. Para produção, use `st.secrets` ou variáveis de ambiente.")
#    c1, c2 = st.columns([1,1])
#    with c1:
#        url_envio        = st.text_input("URL — Envio de Redações", value=url_envio, placeholder="https://.../envio")
#        url_correcao     = st.text_input("URL — Submissão de Correções", value=url_correcao, placeholder="https://.../correcao")
#        url_levenshtein  = st.text_input("URL — Similaridade Levenshtein", value=url_levenshtein, placeholder="https://.../similaridade")
#    with c2:
#        st.info("**Ordem de leitura**:\n1) `st.secrets['urls']`\n2) Variáveis de ambiente\n3) Valores informados acima (sessão atual).")
#        st.code(
#            """# .streamlit/secrets.toml
#[urls]
#envio = "https://seu-dominio.com/envio"
#correcao = "https://seu-dominio.com/correcao"
#levenshtein = "https://seu-dominio.com/levenshtein"
#""", language="toml"
#        )
#        st.code(
#            """# .env
#PESQUISA_LIBRO_ENVIO_URL="https://seu-dominio.com/envio"
#PESQUISA_LIBRO_CORRECAO_URL="https://seu-dominio.com/correcao"
#PESQUISA_LIBRO_LEVENSHTEIN_URL="https://seu-dominio.com/levenshtein"
#""", language="bash"
#        )

# ============================ Validações ============================
ok_envio = is_valid_url(url_envio)
ok_corr  = is_valid_url(url_correcao)
ok_lev   = is_valid_url(url_levenshtein)

# ============================ Cards/Fluxo ============================
st.markdown("### 🚀 Ações principais")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### 1) Importação de Redações ✍️")
    st.write(
        "- Envie redações para o banco de dados.\n"
        "- Deve ser uma planilha, conforme seu sistema existente.\n"
        "- Após o envio, volte aqui para acompanhar a correção."
    )
    st.write(f"**Status:** {status_badge(ok_envio)}")
    link_button("Abrir sistema de Envio", url_envio if ok_envio else "#", key="btn_envio", disabled=not ok_envio)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### 2) Submissão de Correções ✅")
    st.write(
        "- Submeta a correção das redações já registradas.\n"
        "- Use os critérios do ENEM e finalize o processo.\n"
        "- Registra as notas e feedback no banco de dados."
    )
    st.write(f"**Status:** {status_badge(ok_corr)}")
    link_button("Abrir sistema de Correção", url_correcao if ok_corr else "#", key="btn_correcao", disabled=not ok_corr)
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("#### 3) Similaridade Levenshtein 🔎")
    st.write(
        "- Compare redações automaticamente usando distância de Levenshtein.\n"
        "- Identifique possíveis duplicidades e semelhanças relevantes.\n"
        "- Direciona para o seu módulo de análise já existente."
    )
    st.write(f"**Status:** {status_badge(ok_lev)}")
    link_button("Abrir Similaridade", url_levenshtein if ok_lev else "#", key="btn_lev", disabled=not ok_lev)
    st.markdown('</div>', unsafe_allow_html=True)

# ============================ Ajuda rápida ============================
with st.expander("❓ Ajuda rápida e boas práticas"):
    st.markdown(
        """
**Como usar este hub:**
1. Configure as URLs (produção ou homologação).
2. Clique no botão da etapa desejada.
3. Retorne a este hub sempre que precisar navegar entre os módulos.

**Dicas de implantação:**
- Use `st.secrets` em produção (mais seguro que variáveis de ambiente expostas).
- Ative autenticação nos sistemas externos (JWT, SSO etc.).
- Publique no Streamlit Cloud, HuggingFace Spaces ou servidor próprio (Uvicorn/Nginx).

**Suporte:**
- Se algum botão estiver desabilitado, verifique a configuração das URLs acima.
"""
    )

# ============================ Rodapé ============================
st.markdown(
    """
<div class="footer">
  <span>© 2025 • Pesquisa Libro IA • Hub central de produtividade acadêmica</span>
</div>
""",
    unsafe_allow_html=True
)
