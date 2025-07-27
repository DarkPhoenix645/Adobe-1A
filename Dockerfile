FROM python:3.11-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH="/app"
ENV CUDA_VISIBLE_DEVICES=""

# Install build tools and Tesseract OCR
RUN apt-get update && apt-get install -y --no-install-recommends \
    ccache \
    tesseract-ocr \
    tesseract-ocr-eng \
    tesseract-ocr-chi-sim \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy all project files into the working directory
# This includes source code, models, and configuration files
# Copy project files including the PaddleOCR Models
COPY pyproject.toml uv.lock* ./
COPY src/ src/

# Install all Python dependencies using pip
# We use --no-cache-dir to reduce image size
# The dependencies are taken directly from your pyproject.toml
RUN pip install --no-cache-dir \
    pillow==10.1.0 \
    pymupdf==1.23.26 \
    pytesseract==0.3.10 \
    numpy>=1.26.4

# Run tests to warm up the PaddleOCR models.
# This downloads models to /app/ocr-model if they aren't already present.
# We use '|| true' to ensure the build doesn't fail if tests have issues,
# as the primary goal here is model caching.
# RUN python tests/runner.py || true

# --- METRICS: Report final content size ---
RUN echo "--- Final Content and Model Size ---" && \
    du -sh /app && \
    echo "------------------------------------"

RUN ls -la /

# Clean up to reduce final image size
RUN apt-get purge -y --auto-remove && \
    find . -type d -name '__pycache__' -exec rm -rf {} +

# Create a non-root user for security
RUN useradd -m -s /bin/bash appuser && \
    chown -R appuser:appuser /app

# Switch to the non-root user
USER appuser

CMD ["python", "src/main.py"]