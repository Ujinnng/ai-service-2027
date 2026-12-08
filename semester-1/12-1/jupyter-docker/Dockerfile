FROM python:3.12

WORKDIR /workspace

RUN pip install numpy tiktoken jupyter

EXPOSE 3333

ENTRYPOINT ["jupyter", "notebook", "--ip=0.0.0.0", "--port=3333", "--allow-root"]
