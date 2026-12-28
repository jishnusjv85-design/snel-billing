FROM python:3.11-slim
WORKDIR /app
COPY requirements-streamlit.txt .
RUN pip install --no-cache-dir -r requirements-streamlit.txt
RUN useradd -m -u 1000 appuser
COPY --chown=1000:1000 . /app
USER appuser
ENV HOME=/home/appuser
EXPOSE 7860
CMD ["streamlit", "run", "streamlit_ui.py", "--server.address=0.0.0.0", "--server.port=7860", "--server.headless=true"]
