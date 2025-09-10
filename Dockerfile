FROM python:3.10-slim

# Set work directory
WORKDIR /app

# Copy application code
COPY ./app /app/app
COPY ./model /app/model

# Install dependencies
COPY ./app/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Expose port
EXPOSE 8000

# Start API
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
