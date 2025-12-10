
import streamlit as st
import pandas as pd
from datetime import datetime
import io
import json

# --- Configuração geral (mobile-friendly) ---
st.set_page_config(page_title="Acompanhamento Rodeiros", layout="centered")
st.markdown("""
<style>
/* Aumenta áreas clicáveis e texto em mobile */
button, .st-radio, .st-checkbox, .st-selectbox { font-size: 1rem; }
section[data-testid="stSidebar"] { display: none; } /* opcional: oculta sidebar */
</style>
""", unsafe_allow_html=True)

submitted=''
st.markdown("<h1 style='text-align: center; color: black;'>Manutenção de Rodeiros</h1>", unsafe_allow_html=True)
st.markdown("<h1 style='text-align: center; color: black;'>Reperfilamento</h1>", unsafe_allow_html=True)

st.divider()

# --- Inicialização segura do estado ---
if "modo" not in st.session_state:
    st.session_state.modo = None  # valores: None, "novo", "complementar"

colA, colB = st.columns(2)
with colA:
    if st.button("🆕 Iniciar formulário do zero"):
        st.session_state.modo = "novo"   # mostra form de novo produto
with colB:
    if st.button("➕ Complementar informações de um rodeiro"):
        st.session_state.modo = "complementar"  # mostra form de complementação

st.divider()

# --- Dicionários de opções ---
status_rd_opts = ["Insp.", "Novo", "Usinado", "Permuta"]
status_engate_opts = ["Insp.", "Trocado", "Revisado"]
status_mandibula_opts = ["Insp.", "Trocado", "Revisado"]
status_truque_opts = ["Insp.", "Trocado", "Revisado"]
status_valv_opts = ["Insp.", "Trocado"]
status_ddv_opts = ["Insp.", "Recuperado", "Instalado"]
uniao_opts = ["União soldável", "União WabCoseal"]
sim_nao_opts = ["Sim", "Não"]
local_reperfilamento = ['CRC','CRO', 'ZAR', 'TOM']
rodeiro = ['SD046539','SD046123','SD046329','SD046429','SD0421539','SD042539']
equipe_lista = ["Qualidade", "Preventiva", "Corretiva"]
eixo_lista= ['6 1/2x12"', '6 1/2x9"', '6x11"', '5 1/2 x 10"']
fabricante_eixo_lista=['CBFA']
tamanho_roda_lista=['36"','33"', '29"']
modelo_roda_lista=['MWL', 'MAX', 'LUCC', 'NC']
cor_rolamento_lista = ['Marrom', 'Preto', 'Creme Claro', 'Purpura', 'Amarelo', 'Verde']
insp_fornecedor_lista = ['PAL', 'PMA', 'FRANCO', 'Outro']
mr_fabricante_rolamento_lista = ['T-TIMKEM', 'B-BRENCO', 'F-FAG', 'S-SKF']
ensaio_ultra_torque_lista = ['570', '390', '215', 'N.m', 'Demarcação']
ensaio_rolamento_lista = ['Novo', 'Recondicionado', 'Em Garantia', 'Giro Livre']

# ---------------------------------------
# Formulário 1: criar do zero
# ---------------------------------------
if st.session_state.modo == "novo":
    st.subheader("🆕 Novo Cadastro de rodeiro")
    # --- Formulário principal ---
    with st.form("gaf_form", clear_on_submit=False):
        # 0. Identificação básica
        st.markdown("<h1 style='text-align: center; color: black;'>Forms Reperfilamento</h1>", unsafe_allow_html=True)

        rodeiro = st.text_input(label="Número da Fita")
        col_id1, col_id2 = st.columns(2)
        with col_id1:
            data_exec = st.date_input("Data de Chegada", value=datetime.today(),disabled=False, format='DD/MM/YYYY')
            vagao = st.text_input("Nº do vagão",key='vagao', placeholder="Ex.: HFE12345", help="Identificador do vagão")
            posicap = st.text_input("Posição", key='posicao')
            n_fabricacao = st.text_input("Nº de Fabricação do Eixo:",key='nfabricacao')
        
        with col_id2:
            #local = st.text_input("Local Reperfilamento", placeholder="Ex.: Oficina XYZ")
            local = st.selectbox(label="Local Reperfilamento", placeholder="Ex.: Oficina",options=local_reperfilamento)
            equipe = st.selectbox(label="Equipe responsável", placeholder="Ex.: Técnica/Qualidade",options=equipe_lista)
            n_ultra = st.text_input("Nº de ULTRASSOM:", key='nultra')
        # 1. DETALHAMENTO DO TRATAMENTO DA AVARIA PRINCIPAL (Folha GAF)
        with st.expander("DIMENSIONAL RECEBIMENTO", expanded=False):
            tipo_eixo = st.selectbox(
                label="Eixo:",
               options=eixo_lista,
               placeholder="Selecione o Tipo de Eixo"
            )
            data_fabri_eixo = st.date_input("Data de Fabricação do Eixo", value=datetime.today(),disabled=False,format='DD/MM/YYYY')
            fabricante_eixo = st.selectbox(
                label="Fabricante Do Eixo",
                options=fabricante_eixo_lista
            )
            colA, colB = st.columns(2)
            with colA:
                diametro_mangaA = st.text_input('⌀ Da Manga(A)', key='dmangaA')
                groove_mangaA = st.text_input('GROOVE Manga(A)',key='grooveA')
                manga_encabecadaA = st.text_input('Manga Encabeçada (A)', key='manga_enc_A')
                diametro_guardaA = st.text_input('⌀ do Guarda Pó (A)', key='guardaA')
                equidistanciaA = st.text_input('Equidistância (A)', key='equidistanciaA') 
            with colB:
                diametro_mangaB = st.text_input('⌀ Da Manga(B)', key='diametro_mangaB')
                groove_mangaB = st.text_input('GROOVE Manga(B)', key='groove_mangaB')
                manga_encabecadaB = st.text_input('Manga Encabeçada (B)', key='manga_enc_B')
                diametro_guardaB = st.text_input('⌀ do Guarda Pó (B)', key='diametro_guardaB')
                equidistanciaB = st.text_input('Equidistância (B)', key='equidistanciaB')
            st.divider()   
            colA, colB, colC = st.columns(3)
            with colA: 
                bitola = st.text_input('Bitola:', key='bitola')
                origem = st.text_input('Origem', key='origem')
            with colB:
                rrr = st.text_input('RRR:', key='rrr')
                modelo_roda = st.selectbox('Modelo', options=modelo_roda_lista)
            with colC:
                data_roda = st.date_input("Data Roda:", value=datetime.today(),disabled=False,format='DD/MM/YYYY')
                tamanho_roda = st.selectbox('Tamanho', options=tamanho_roda_lista)
                
            motivo_chegada = st.text_input('Motivo Chegada', key='motivo_chegada')
            st.divider()
            st.markdown("<h3 style='text-align: center; color: black;'>ENTRADA:</h3>", unsafe_allow_html=True)
            
            colA_1, colB_1 = st.columns(2)
            with colA_1:
                n_da_rodaA = st.text_input('N° da Roda(A)', key='n_da_rodaA')
                cov_rodaA = st.text_input('COV(A):', key='cov_rodaA')
                af_rodaA = st.text_input('AF(A):', key='af_rodaA')
                lf_rodaA = st.text_input('LF(A):', key='lf_rodaA')
                ban_rodaA = st.text_input('BAN (A):', key='ban_rodaA')
            with colB_1:
                n_da_rodaB = st.text_input('N° da Roda(B)', key='n_da_rodaB') 
                cov_rodaB = st.text_input('COV(B):', key='cov_rodaB') 
                af_rodaB = st.text_input('AF(B):', key='af_rodaB')
                lf_rodaB = st.text_input('LF(B):', key='lf_rodaB')   
                ban_rodaB = st.text_input('BAN (B):', key='ban_rodaB')

            responsavel_dimensional =st.text_input("Responsável:")

        # 2. MEDIDAS DO VAGÃO (Informações cadastradas no CENSO Z1771)
        with st.expander("ENSAIO DE ULTRASSOM EM EIXO", expanded=False):
            resp_ultrassom = st.text_input('Inspetor Responsável:', key='resp_ultrassom')
            ganho_calibracao = st.text_input('Ganho de Calibração:', key='ganho_calibracao')

        # 3. MEDIDAS DO VAGÃO (Informações cadastradas no CENSO Z1771)
        with st.expander("R1", expanded=False):
            colA, colB = st.columns(2)
            with colA:
                r1_excentricidadeA = st.text_input('Excentricidade Manga do Eixo(A):', key= 'r1_excentricidadeA')
                r1_perpenA = st.text_input('Perpendicularidade Manga Eixo (A):', key='r1_perpenA')
            with colB:
                r1_excentricidadeB = st.text_input('Excentricidade Manga do Eixo(B):', key='r1_excentricidadeB')
                r1_perpenB = st.text_input('Perpendicularidade Manga Eixo (B):', key='r1_perpenB')
            r1_cor_rolamento = st.selectbox(label='Cor do Rolamento em garantia', options=cor_rolamento_lista)
            r1_motivo1 = st.text_input('Motivo de Usinagem 1:', key='r1_motivo1')
            r1_motivo2 = st.text_input('Motivo de Usinagem 2:', key='r1_motivo2')
            r1_motivo3 = st.text_input('Motivo de Usinagem 3:', key='r1_motivo3')
            r1_responsavel = st.text_input('Responsável', key= 'r1_responsavel')

        # 4. TORNO REPERFILAMENTO
        with st.expander("TORNO REPERFILAMENTO", expanded=False):
            st.markdown("<h3 style='text-align: center; color: black;'>Saída:</h3>", unsafe_allow_html=True)
            st.divider()
            colA, colB = st.columns(2)
            with colA:
                tn_afA = st.text_input('AF(A):', key='tn_afA')
                tn_banA = st.text_input('BAN (A):', key='tn_banA')
                tn_exentricidadeA = st.text_input('Excentricidade da Roda (A):', key='tn_exentricidadeA')
                tn_lfA = st.text_input('LF (A):', key='tn_lfA')
                tn_tapA = st.text_input('TAP (A):', key='tn_tapA')
            with colB:
                tn_afB = st.text_input('AF(B):', key='tn_afB')
                tn_banB = st.text_input('BAN (B):', key='tn_banB')
                tn_exentricidadeB = st.text_input('Excentricidade da Roda (B):', key='tn_exentricidadeB')
                tn_lfB = st.text_input('LF (B):', key='tn_lfB')
                tn_tapB = st.text_input('TAP (B):', key='tn_tapB')
            
            tn_motivo= st.text_input('Motivo para retirada de excesso: ', key='tn_motivo')
            tn_responsavel = st.text_input('Responsável:', key='tn_responsavel')

        # 5. INSPEÇÃO FINAL
        with st.expander("INSPEÇÃO FINAL", expanded=False):
            st.markdown("<h3 style='text-align: center; color: black;'>Saída:</h3>", unsafe_allow_html=True)
            st.divider()
            colA, colB = st.columns(2)
            with colA:
                insp_afA = st.text_input('AF(A):', key='insp_afA')
                insp_banA = st.text_input('BAN (A):', key='insp_banA')
                insp_lfA = st.text_input('LF (A):', key='insp_lfA')
                insp_tapA = st.text_input('TAP (A):', key='insp_tapA')
                insp_usinagem = st.selectbox(label='Usinagem Externa', options={'SIM', 'NÃO'})
            with colB:
                insp_afB = st.text_input('AF(B):', key='insp_afB')
                insp_banB = st.text_input('BAN (B):', key='insp_banB')
                insp_lfB = st.text_input('LF (B):', key='insp_lfB')
                insp_tapB = st.text_input('TAP (B):', key='insp_tapB')
                insp_fornecedor = st.selectbox(label='Fornecedor:', options=insp_fornecedor_lista)
            
        # 6. MONTAGEM DO ROLAMENTO
        with st.expander("MONTAGEM DO ROLAMENTO", expanded=False):
            st.caption('Folga admíssivel após montagem 0,00-0,038 mm')
            colA, colB = st.columns(2)
            with colA:
                mr_n_rolamentoA = st.text_input('Nº de Rolamento (A):', key='mr_n_rolamentoA')
                mr_fabricanteA = st.selectbox('Fabricante (A):', options=mr_fabricante_rolamento_lista)
                mr_datarolamentoA = st.text_input('Data Rolamento (A):', key='mr_datarolamentoA')
                mr_folgaA = st.text_input('Folga Axial (A): ', key = 'mr_folgaA')
            with colB:
                mr_n_rolamentoB = st.text_input('Nº de Rolamento (B):', key='mr_n_rolamentoB')
                mr_fabricanteB = st.selectbox('Fabricante (B):', options=mr_fabricante_rolamento_lista)
                mr_datarolamentoB = st.text_input('Data Rolamento (B):', key='mr_datarolamentoB')
                mr_folgaB = st.text_input('Folga Axial (B): ', key = 'mr_folgaB')


        # 7. ENSAIO DE PARTÍCULA MAGNÉTICA
        with st.expander("ENSAIO DE PARTÍCULA MAGNÉTICA", expanded=False):
            pm_resp = st.text_input("Inspetor Responsável :", key='pm_resp')  

        # 8. ENSAIO DE ULTRASSOM EM RODAS TERCEIRA VIDA
        with st.expander("ENSAIO DE ULTRASSOM EM RODAS TERCEIRA VIDA", expanded=False):
            st.caption('Bandagem abaixo de 40 mm')
            colA, colB = st.columns(2)
            with colA:
                ensaio_ultra_resp = st.text_input("Inspetor Responsável :", key='ensaio_ultra_resp')
                ensaio_ultra_torque = st.selectbox(label='Torque dos Parafusos: ', options=ensaio_ultra_torque_lista )  
            with colB:
                ensaio_ultra_ganho  = st.text_input('Ganho de Calibração: ')
            
            
            ensaio_resp = st.text_input("Inspetor Responsável :", key='ensaio_resp')
            ensaio_resultado = st.selectbox('Opção:', options={'Troca de Rolamento', 'Reperfilamento'})
            ensaio_rolamento = st.multiselect(label='ROLAMENTO:', options=ensaio_rolamento_lista) 
            ensaio_cuidados_rolamento1 = st.selectbox(label='A TAMPA DO ROLAMENTO TEM O MESMO FABRICANTE', options={'SIM', 'NÃO'})
            ensaio_cuidados_rolamento2 = st.selectbox(label='A TAMPA DO ROLAMENTO TEM O MESMO MODELO DA MANGA DO EIXO', options={'SIM', 'NÃO'})
            
            
         # 9. Acabamento
        with st.expander("Acabamento", expanded=False):
            colaAA, colBB = st.columns(2)
            with colaAA:            
                ensaio_cuidados_etapa1 = st.selectbox(label='Sacou Rolamento', options={'SIM', 'NÃO'})
                ensaio_cuidados_etapa3 = st.selectbox(label='R1', options={'SIM', 'NÃO'})
                ensaio_cuidados_etapa5 = st.selectbox(label='PM', options={'SIM', 'NÃO'})
                ensaio_cuidados_etapa7 = st.selectbox(label='Acabamento', options={'SIM', 'NÃO'})

            with colBB:
                ensaio_cuidados_etapa2 = st.selectbox(label='Triagem', options={'SIM', 'NÃO'})
                ensaio_cuidados_etapa4 = st.selectbox(label='Ultrassom em Eixo', options={'SIM', 'NÃO'})
                ensaio_cuidados_etapa6 = st.selectbox(label='Ultrassom em roda 3ª Vida', options={'SIM', 'NÃO'})
                ensaio_cuidados_etapa8 = st.selectbox(label='Arraste', options={'SIM', 'NÃO'})
            
            st.caption('Em caso de reprovação abrir RNC, acionar gestor de area afetada')
            ensaio_cuidados_etapa9 = st.selectbox(label='Rodeiro Liberado', options={'SIM', 'NÃO'})

        # Observações gerais
        obs = st.text_area("Observações adicionais", placeholder="Observações complementares, nº de OS, medições específicas, etc.", height=120)

        # --- Validação essencial ---
        # erros = []
        # if not vagao.strip():
        #     erros.append("Informe o **Nº do vagão**.")
        # if not avaria_principal.strip():
        #     erros.append("Informe a **Avaria Principal**.")
        # if not tratamento_txt.strip() and not substituido_rodeiro and not subs_4_rodeiros_exceto_cbfa:
        #     erros.append("Descreva o **Tratamento** (ou marque uma das opções).")

        submitted = st.form_submit_button("Salvar formulário")


# ---------------------------------------
# Formulário 2: complementar por ID
# ---------------------------------------
elif st.session_state.modo == "complementar":
    st.subheader("➕ Complementar informações de produto já cadastrado")

        # --- Formulário principal ---
    with st.form("gaf_form", clear_on_submit=False):
        # 0. Identificação básica
        st.markdown("<h1 style='text-align: center; color: black;'>Forms Reperfilamento</h1>", unsafe_allow_html=True)

        rodeiro = st.selectbox(label="Local Reperfilamento",options=rodeiro)
        col_id1, col_id2 = st.columns(2)
        with col_id1:
            data_exec = st.date_input("Data", value=datetime.today(),disabled=False,format='DD/MM/YYYY')
            vagao = st.text_input("Nº do vagão", placeholder="Ex.: HFE12345", help="Identificador do vagão")
            posicap = st.text_input("Posição")
            n_fabricacao = st.text_input("Nº de Fabricação do Eixo:")
        
        with col_id2:
            #local = st.text_input("Local Reperfilamento", placeholder="Ex.: Oficina XYZ")
            local = st.selectbox(label="Local Reperfilamento", placeholder="Ex.: Oficina XYZ",options=local_reperfilamento)
            equipe = st.text_input("Equipe responsável", placeholder="Ex.: Técnica/Qualidade")
            n_ultra = st.text_input("Nº de ULTRASSOM:")
        # 1. DETALHAMENTO DO TRATAMENTO DA AVARIA PRINCIPAL (Folha GAF)
        with st.expander("DIMENSIONAL RECEBIMENTO", expanded=True):
            avaria_principal = st.text_input(
                "Avaria Principal",
                value="RODA 1D OU 4E DETECÇÃO ATLAS",
                help="Descreva a avaria principal identificada."
            )
            tratamento_txt = st.text_area(
                "Tratamento",
                value="SUBSTITUÍDO RODEIRO.",
                height=100,
                help="Descreva o tratamento aplicado."
            )
            # Itens específicos citados
            subs_4_rodeiros_exceto_cbfa = st.checkbox("SUBS 4 RODEIROS EXCETO ROD. COM FITA CBFA")
            substituido_rodeiro = st.checkbox("SUBSTITUÍDO RODEIRO")

            # Evidências (fotos/documentos)
            evidencias = st.file_uploader(
                "Evidências (fotos/documentos)",
                type=["jpg", "jpeg", "png", "pdf"],
                accept_multiple_files=True
            )

        # 2. MEDIDAS DO VAGÃO (Informações cadastradas no CENSO Z1771)
        with st.expander("ENSAIO DE ULTRASSOM EM EIXO", expanded=False):
            info_censo = st.text_area(
                "Informações do CENSO (consulta Z1771)",
                placeholder="Cole aqui dados relevantes do Z1771 (eixos, bitolas, medidas, etc.)",
                height=120
            )

        # 3. RESUMO (RD, Engates, Mandíbulas, Truques, etc.)
        with st.expander("TORNO REPERFILAMENTO", expanded=True):
            st.caption("Selecione o status correspondente a cada componente.")

            # RD1..RD4
            rd1 = st.radio("RD1", options=status_rd_opts, index=2, horizontal=True)   # default "Usinado"
            rd2 = st.radio("RD2", options=status_rd_opts, index=2, horizontal=True)
            rd3 = st.radio("RD3", options=status_rd_opts, index=2, horizontal=True)
            rd4 = st.radio("RD4", options=status_rd_opts, index=2, horizontal=True)

            # Engates
            engate_a = st.radio("Engate A", options=status_engate_opts, index=0, horizontal=True)
            engate_b = st.radio("Engate B", options=status_engate_opts, index=0, horizontal=True)

            # Mandíbula
            mandibula_a = st.radio("Mandíbula A", options=status_mandibula_opts, index=0, horizontal=True)
            mandibula_b = st.radio("Mandíbula B", options=status_mandibula_opts, index=0, horizontal=True)

            # Truques
            truque_a = st.radio("Truque A", options=status_truque_opts, index=0, horizontal=True)
            truque_b = st.radio("Truque B", options=status_truque_opts, index=0, horizontal=True)

            # Ampara balanço modificado
            ampara_balanco_modificado = st.radio("Ampara balanço modificado", options=sim_nao_opts, index=1, horizontal=True)  # default "Não"

            # Válvulas
            val_ser = st.radio("Vál. de Serviço", options=status_valv_opts, index=0, horizontal=True)
            val_emg = st.radio("Vál. de Emergência", options=status_valv_opts, index=0, horizontal=True)

            # Sistema DDV
            sistema_ddv = st.radio("Sistema DDV", options=status_ddv_opts, index=0, horizontal=True)

            # União
            uniao = st.radio("União", options=uniao_opts, index=1, horizontal=True)

        # 4. RESPONSÁVEIS
        with st.expander("INSPEÇÃO FINAL", expanded=False):
            supervisor_terceira = st.text_input("4.1 Supervisor (Terceira)", value="WELINGTON")
            empresa_terceira = st.text_input("Empresa Terceira", value="ANX")
            responsavel_interno = st.text_input("4.2 Responsável interno", placeholder="Ex.: Supervisor interno")

        # 4. RESPONSÁVEIS
            with st.expander("MONTAGEM DO ROLAMENTO", expanded=False):
                supervisor_terceira1 = st.text_input("4.1 Supervisor (Terceira)", value="WELINGTON1")
                empresa_terceira1 = st.text_input("Empresa Terceira", value="ANX1")

        # 4. RESPONSÁVEIS
            with st.expander("ENSAIO DE PARTÍCULA MAGNÉTICA", expanded=False):
                supervisor_terceira2 = st.text_input("4.1 Supervisor (Terceira)", value="WELINGTON2")
                empresa_terceira2 = st.text_input("Empresa Terceira", value="ANX2")     

        # 4. RESPONSÁVEIS
            with st.expander("ENSAIO DE ULTRASSOM EM RODAS TERCEIRA VIDA", expanded=False):
                supervisor_terceira3 = st.text_input("4.1 Supervisor (Terceira)", value="WELINGTON3")
                empresa_terceira3 = st.text_input("Empresa Terceira", value="ANX3")

        # Observações gerais
        obs = st.text_area("Observações adicionais", placeholder="Observações complementares, nº de OS, medições específicas, etc.", height=120)

        # --- Validação essencial ---
        erros = []
        if not vagao.strip():
            erros.append("Informe o **Nº do vagão**.")
        if not avaria_principal.strip():
            erros.append("Informe a **Avaria Principal**.")
        if not tratamento_txt.strip() and not substituido_rodeiro and not subs_4_rodeiros_exceto_cbfa:
            erros.append("Descreva o **Tratamento** (ou marque uma das opções).")

        submitted = st.form_submit_button("Salvar formulário")








# --- Pós-submissão: consolidar e oferecer download ---
if submitted:
    if erros:
        st.error("Corrija os itens abaixo antes de salvar:")
        for e in erros:
            st.markdown(f"- {e}")
        st.stop()

    # Consolida resultado
    result = {
        "data": str(data_exec),
        "vagao": vagao.strip(),
        "local": local.strip(),
        "equipe": equipe.strip(),
        "avaria_principal": avaria_principal.strip(),
        "tratamento_texto": tratamento_txt.strip(),
        "subs_4_rodeiros_exceto_cbfa": bool(subs_4_rodeiros_exceto_cbfa),
        "substituido_rodeiro": bool(substituido_rodeiro),
        "info_censo_z1771": info_censo.strip(),
        "rd": {"rd1": rd1, "rd2": rd2, "rd3": rd3, "rd4": rd4},
        "engates": {"A": engate_a, "B": engate_b},
        "mandibulas": {"A": mandibula_a, "B": mandibula_b},
        "truques": {"A": truque_a, "B": truque_b},
        "ampara_balanco_modificado": ampara_balanco_modificado,
        "valvulas": {"servico": val_ser, "emergencia": val_emg},
        "sistema_ddv": sistema_ddv,
        "uniao": uniao,
        "responsaveis": {
            "supervisor_terceira": supervisor_terceira.strip(),
            "empresa_terceira": empresa_terceira.strip(),
            "responsavel_interno": responsavel_interno.strip(),
        },
        "observacoes": obs.strip(),
        "anexos_nomes": [f.name for f in evidencias] if evidencias else [],
        "submitted_at": datetime.now().isoformat(timespec="seconds"),
    }

    # Mostra resumo
    st.success("Formulário salvo (local).")
    st.json(result)

    # Download JSON
    json_bytes = json.dumps(result, ensure_ascii=False, indent=2).encode("utf-8")
    st.download_button("Baixar JSON", data=json_bytes, file_name=f"folha_gaf_{vagao}.json", mime="application/json")

    # Download CSV (flatten básico)
    flat = {
        "data": result["data"],
        "vagao": result["vagao"],
        "local": result["local"],
        "equipe": result["equipe"],
        "avaria_principal": result["avaria_principal"],
        "tratamento_texto": result["tratamento_texto"],
        "subs_4_rodeiros_exceto_cbfa": result["subs_4_rodeiros_exceto_cbfa"],
        "substituido_rodeiro": result["substituido_rodeiro"],
        "info_censo_z1771": result["info_censo_z1771"],
        "rd1": result["rd"]["rd1"], "rd2": result["rd"]["rd2"], "rd3": result["rd"]["rd3"], "rd4": result["rd"]["rd4"],
        "engate_a": result["engates"]["A"], "engate_b": result["engates"]["B"],
        "mandibula_a": result["mandibulas"]["A"], "mandibula_b": result["mandibulas"]["B"],
        "truque_a": result["truques"]["A"], "truque_b": result["truques"]["B"],
        "ampara_balanco_modificado": result["ampara_balanco_modificado"],
        "val_servico": result["valvulas"]["servico"], "val_emergencia": result["valvulas"]["emergencia"],
        "sistema_ddv": result["sistema_ddv"],
        "uniao": result["uniao"],
        "supervisor_terceira": result["responsaveis"]["supervisor_terceira"],
        "empresa_terceira": result["responsaveis"]["empresa_terceira"],
        "responsavel_interno": result["responsaveis"]["responsavel_interno"],
        "observacoes": result["observacoes"],
        "submitted_at": result["submitted_at"],
    }
    df_out = pd.DataFrame([flat])
    csv_buf = io.StringIO()
    df_out.to_csv(csv_buf, index=False)
    st.download_button("Baixar CSV", data=csv_buf.getvalue(), file_name=f"folha_gaf_{vagao}.csv", mime="text/csv")

    # --- (Opcional) Persistência usando st.secrets ---
    # Exemplo de como você pode enviar para um endpoint interno:
    # if "api" in st.secrets and "endpoint_url" in st.secrets["api"]:
    #     import requests
    #     url = st.secrets["api"]["endpoint_url"]
    #     token = st.secrets["api"].get("token", "")
    #     headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    #     try:
    #         resp = requests.post(url, data=json.dumps(result, ensure_ascii=False), headers=headers, timeout=10)
    #         if resp.status_code == 200:
    #             st.success("Dados enviados para o endpoint com sucesso.")
    #         else:
    #             st.warning(f"Falha ao enviar para API ({resp.status_code}): {resp.text[:300]}")
    #     except Exception as e:
    #         st.error(f"Erro ao enviar para API: {e}")
