# build dependencies
FROM python:3.12-slim AS build

WORKDIR /app

COPY app/requirements.txt .

RUN pip install --no-cache-dir \
    --prefix=/install \
    -r requirements.txt


# run tests
FROM python:3.12-slim AS test

WORKDIR /app

COPY --from=build /install /usr/local
COPY app/ .

RUN pytest -v


# final runtime image
FROM python:3.12-slim AS runtime

# install envsubst
RUN apt-get update \
    && apt-get install -y --no-install-recommends gettext-base \
    && rm -rf /var/lib/apt/lists/*

# create non-root user
RUN useradd -u 10001 appuser

WORKDIR /app

# copy dependencies and application files
COPY --from=build /install /usr/local
COPY app/app.py .
COPY app.conf.template /app/app.conf.template
COPY entrypoint.sh /entrypoint.sh

RUN chmod +x /entrypoint.sh

# run container as non-root
USER 10001

EXPOSE 8080

# container health check
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/healthz')" || exit 1

ENTRYPOINT ["/entrypoint.sh"]
