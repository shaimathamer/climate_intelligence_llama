\# Climate Intelligence Assistant



\## Project Overview



A Python-based prototype that combines Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and data analysis to explore climate reports and greenhouse gas emissions.



\## Technologies



\- Python

\- Meta Llama 3.2

\- Ollama

\- Nomic Embeddings

\- FAISS

\- Pandas

\- Streamlit

\- Matplotlib



\## Main Features



\### 1. Climate Report Assistant

Uses RAG to retrieve relevant information from PDF climate reports and generate answers using Llama 3.2.



\### 2. Emissions Analysis

Uses Pandas to analyse emissions data by year and sector.



\### 3. Mitigation Scenarios

Calculates illustrative emissions reductions based on user-defined assumptions.



\### 4. Interactive Dashboard

Uses Streamlit to present the analysis, scenarios and report assistant through a web interface.



\## Architecture



1\. PDF documents are processed and divided into text chunks.

2\. Nomic Embeddings converts text into numerical vectors.

3\. FAISS retrieves relevant document passages.

4\. Llama 3.2 generates answers using the retrieved context.

5\. Pandas performs emissions calculations.

6\. Streamlit provides the interactive interface.



\## Installation



Install the required Python packages:



```bash

pip install -r requirements.txt

```



Install Ollama and download the required models:



```bash

ollama pull llama3.2:3b

ollama pull nomic-embed-text

```



\## Run the Application



```bash

streamlit run app.py

```



\## Data Note



The emissions dataset contains illustrative values created for demonstration. It does not represent official national emissions statistics. Mitigation results are scenario calculations, not validated climate forecasts.



\## Project Status



Educational and research prototype. Further development is needed for real-world climate modelling and validated emissions projections.

