# 1. Use an official Python runtime as a parent image
FROM python:3.9-slim

# 2. Set the working directory in the container
WORKDIR /app

# 3. Copy the requirements file into the container at /app
COPY requirements.txt .

# 4. Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the current directory contents into the container at /app
COPY . .

# 6. Make port 8000 available to the world outside this container
EXPOSE 8000

# 7. Define environment variable to ensure python finds local modules
ENV PYTHONPATH=/app

# 8. Run uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]