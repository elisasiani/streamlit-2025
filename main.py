#link página icons streamlit = https://streamlit-emoji-shortcodes-streamlit-app-gwckff.streamlit.app

#documentação = https://docs.streamlit.io

import streamlit as st
import pandas as pd

st.set_page_config(page_title="Finanças", page_icon="💰") #muda o título da guia

#marcação, permite que editemos a página como a gente quiser.
st.markdown("""
    # Boas-Vindas!
            
    ## Nosso APP financeiro!
            
    
""") 

#cria um widget para solicitar o upload dos dados
file_upload = st.file_uploader(label="Faça o upload dos dados aqui", type=['csv'])

#verifica se foi feito o upload de algum arquivo
if file_upload:

    #pegas as informações e coloca em um dataframe pandas
    df = pd.read_csv(file_upload)
    df["Data"] = pd.to_datetime(df["Data"], format="%d/%m/%Y").dt.date

    #exibição dos dados do dataframe no app com o st
    exp1 = st.expander("Dados Brutos")
    columns_fmt = {"Valor": st.column_config.NumberColumn("Valor", format="R$ %f")} 
    exp1.dataframe(df, hide_index=True, column_config=columns_fmt)

    #Cria uma pivot table, considerando as linhas como data, as colunas sendo as instituições e os valores
    exp2 = st.expander("Instituições")
    df_instituicao = df.pivot_table(index="Data", columns="Instituição", values="Valor")

    #Abas para diferentes vizualizações
    tab_data, tab_history, tab_share = exp2.tabs(["Dados", "Histórico", "Distribuição"])

    #with permite que coloquemos mais coisas iterativas
    with tab_data:
        st.dataframe(df_instituicao)

    with tab_history:
        st.line_chart(df_instituicao)

    with tab_share:

        #Filtro de data
        date = st.selectbox("Filtro Data", options=df_instituicao.index)
        
        #Gráfico de distribuição
        st.bar_chart(df_instituicao.loc[date])

#Não tem arquivos...