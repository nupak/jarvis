# Готовый образ whisper.cpp только под amd64, поэтому собираем из исходников.
FROM debian:bookworm-slim AS build
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates git cmake g++ make
RUN git clone --depth 1 https://github.com/ggml-org/whisper.cpp /src
RUN cmake -S /src -B /src/build -DBUILD_SHARED_LIBS=OFF -DCMAKE_BUILD_TYPE=Release \
 && cmake --build /src/build -j4 --target whisper-server

FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1
COPY --from=build /src/build/bin/whisper-server /usr/local/bin/
ADD --chmod=644 https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin /models/ggml-base.bin
USER nobody
CMD ["whisper-server", "--host", "0.0.0.0", "--port", "8080", "-m", "/models/ggml-base.bin", "-l", "ru"]
