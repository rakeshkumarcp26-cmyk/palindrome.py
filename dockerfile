# Use official Python image
FROM python:3.10-slim

# Set working directory
WORKDIR /palindrome_checker

# Copy all files to container
COPY . .

# Install pytest
RUN pip install pytest

# Run pytest when container starts
CMD ["pytest", "palindrome.py"]
